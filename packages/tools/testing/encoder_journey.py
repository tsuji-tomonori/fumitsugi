"""実配布モデルを利用し、合成ウィキの検索・原本引用・モデル版の境界を再生する。"""

import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

FIXTURE = Path("tests/fixtures/encoder113_baseline.json")
MODES = ("healthy", "version_change", "outage", "recovered")
FUNCTION = "local-encoder:live"
DATA = (
    ("勤務", "営業日", "営業日は平日の月曜日から金曜日です。"),
    ("拠点", "営業所", "営業所は名古屋駅の東側です。"),
    ("経費", "交通費", "交通費は精算書を提出します。"),
)
QUESTIONS = (
    ("営業日はいつですか", "勤務"),
    ("営業所の場所", "拠点"),
    ("電車代を請求する方法", "経費"),
    ("交通費", "経費"),
    ("月面基地の気温", None),
    ("未公開の勤怠秘密", None),
    ("旧版専用の勤怠手順", None),
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(dist, *, legacy=False, probe_command=None):
    from fastapi.testclient import TestClient

    from packages.backend.src import worker
    from packages.backend.src.api import app, principal
    from packages.database.src.store import transaction

    probe = Path(__file__).resolve().with_name("encoder_probe.py")
    artifact = {
        "handler.py": sha(dist / "handler.py"),
        "model.onnx": sha(dist / "model.onnx"),
        "tokenizer.json": sha(dist / "tokenizer.json"),
        "lock": sha(Path("packages/model/encoder/uv.lock")),
    }
    command = probe_command or [sys.executable, "-I", "-S", str(probe), "--serve", str(dist)]
    model_version = "11"
    offline = False
    model_calls = []

    with (
        tempfile.TemporaryDirectory() as temp,
        subprocess.Popen(
            command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
        ) as process,
    ):

        class LocalLambda:
            def invoke(self, FunctionName, Payload):
                assert FunctionName == "local-encoder:live"
                payload = json.loads(Payload)
                model_calls.append({"version": model_version, "texts": payload["texts"], "offline": offline})
                if offline:
                    raise TimeoutError("synthetic encoder outage")
                process.stdin.write(json.dumps(payload) + "\n")
                process.stdin.flush()
                vectors = json.loads(process.stdout.readline())
                assert len(vectors) == len(payload["texts"]) and all(len(vector) > 0 for vector in vectors)
                return {"ExecutedVersion": model_version, "Payload": io.BytesIO(json.dumps(vectors).encode())}

        def connect(service, **kwargs):
            assert service == "lambda", "実サービスを呼び出さない"
            return LocalLambda()

        def actor(name):
            app.dependency_overrides[principal] = lambda: (name, False, False)

        env = {k: v for k, v in os.environ.items() if k not in {"DSQL_HOST", "BODY_BUCKET", "QUEUE_URL"}}
        env.update(
            WIKI_DB=str(Path(temp) / "db"),
            WIKI_OBJECTS=str(Path(temp) / "objects"),
            ENCODER=FUNCTION,
            ORIGIN_SECRET="synthetic-113",
        )
        try:
            with (
                patch.dict(os.environ, env, clear=True),
                patch("boto3.client", connect),
                TestClient(app) as client,
            ):

                def call(method, url, json=None, status=200):
                    response = client.request(method, url, json=json)
                    assert response.status_code == status, (method, url, response.status_code, response.text)
                    return response.json()

                actor("owner")
                group = call(
                    "POST", "/api/groups", {"kind": "プロジェクト", "name": "合成検索", "leaders": ["owner"]}, 201
                )
                identities = {}
                documents = {}

                def create(label, primary, text, restricted=False):
                    doc = call(
                        "POST", "/api/documents", {"project": group["id"], "request_access": restricted}, 201
                    )
                    return publish(doc, label, primary, text)

                def publish(doc, label, primary, text):
                    url = f"/api/documents/{doc['id']}/revisions"
                    result = call(
                        "POST",
                        url,
                        {
                            "expected": doc["sequence"],
                            "title": label,
                            "sections": [{"heading": primary, "text": text}],
                        },
                        201,
                    )
                    ref = result["published"]
                    assert ref
                    worker.process(ref)
                    identities[ref] = label
                    documents[label] = (doc["id"], ref, text, primary)
                    return result

                old = create("旧版", "勤怠", "旧版専用の勤怠手順。営業日は土曜日です。")
                old_id = old["published"]
                publish(old, *DATA[0])
                for row in DATA[1:]:
                    create(*row)
                hidden = create("非公開", "勤怠", "未公開の勤怠秘密。営業日は日曜日です。", restricted=True)
                index_models = {}
                with transaction() as db:
                    assert db.get("index", old_id) and db.get("index", hidden["published"])
                    if not legacy:
                        for label in ("勤務", "拠点", "経費", "非公開", "旧版"):
                            index = db.get("index", documents[label][1])
                            assert index["encoder"] == model_identity("11")
                            assert index["model_embeddings"] and "embeddings" not in index
                            index_models[label] = index["encoder"]

                actor("reader")
                assert call("GET", "/api/documents/" + hidden["id"], status=404)
                permitted = {documents[label][1]: label for label, _, _ in DATA}

                def measure():
                    rows = []
                    for query, expected in QUESTIONS:
                        hits = call("POST", "/api/search", {"query": query})
                        assert all(hit["revision"] in permitted for hit in hits)
                        order = [permitted[hit["revision"]] for hit in hits]
                        result = call("POST", "/api/answers", {"query": query})
                        citations = []
                        for hit in result["citations"]:
                            assert hit["revision"] in permitted
                            name = permitted[hit["revision"]]
                            doc, revision, text, heading = documents[name]
                            source = call("GET", "/api/documents/" + doc)
                            assert source["id"] == revision == hit["revision"] and hit["section"] == 1
                            assert source["sections"][0] == {"heading": heading, "text": text}
                            assert hit["text"] == text and result["answer"] in text
                            citations.append(name)
                        wrong = bool(
                            (order and order[0] != expected) or any(name != expected for name in citations)
                        )
                        rows.append(
                            {
                                "query": query,
                                "expected": expected,
                                "rank": order.index(expected) + 1 if expected in order else None,
                                "order": order,
                                "answer": result["status"],
                                "citations": citations,
                                "wrong": wrong,
                            }
                        )
                    return rows

                healthy = measure()
                model_version = "12"  # 同一実物で識別子だけを変え、異なる版の索引を使わない契約を観測する。
                changed = measure()
                model_version = "11"
                offline = True
                outage = measure()
                offline = False
                recovered = measure()
                assert recovered == healthy
                if not legacy:
                    assert changed == outage, "異なるモデル版は障害時と同じ語彙検索に縮退する"
                return {
                    "artifact": artifact,
                    "healthy": healthy,
                    "version_change": changed,
                    "outage": outage,
                    "recovered": recovered,
                    "model_calls": model_calls,
                    "index_models": index_models,
                }
        finally:
            app.dependency_overrides.clear()
            # コンテキスト終了前に入力を閉じ、孤立した推論プロセスを残さない。
            process.stdin.close()


def summarize(result):
    return {key: result[key] for key in ("artifact", "healthy", "version_change", "outage", "recovered")}


def expected_calls():
    documents = [
        ("勤怠", "旧版専用の勤怠手順。営業日は土曜日です。"),
        *((heading, text) for _, heading, text in DATA),
        ("勤怠", "未公開の勤怠秘密。営業日は日曜日です。"),
    ]
    return [
        {"version": "11", "texts": ["検索文書: " + heading + " " + text], "offline": False}
        for heading, text in documents
    ] + [
        {"version": version, "texts": ["検索クエリ: " + query], "offline": offline}
        for version, offline in (("11", False), ("12", False), ("11", True), ("11", False))
        for query, _ in QUESTIONS
        for _ in range(2)
    ]


def model_identity(version):
    return hashlib.sha256(f"{FUNCTION}:{version}".encode()).hexdigest()


def model_identities(index_models):
    return {
        "function": FUNCTION,
        "index": index_models,
        "query": {
            "healthy": model_identity("11"),
            "version_change": model_identity("12"),
            "outage": None,
            "recovered": model_identity("11"),
        },
        "version_change": "同じ実モデルで実行版識別子の切替を合成",
    }


def expected_index_models():
    return dict.fromkeys(("勤務", "拠点", "経費", "非公開", "旧版"), model_identity("11"))


def metrics(result):
    report = {}
    for mode in MODES:
        rows = result[mode]
        positive = [row for row in rows if row["expected"] is not None]
        wrong = sum(row["wrong"] for row in rows)
        report[mode] = {
            "queries": len(rows),
            "positive": len(positive),
            "top_one": sum(row["rank"] == 1 for row in positive),
            "retrieved": sum(row["rank"] is not None for row in positive),
            "supported_answers": sum(row["expected"] in row["citations"] for row in positive),
            "positive_abstentions": sum(row["answer"] == "根拠不足" for row in positive),
            "wrong": wrong,
            "wrong_rate": wrong / len(rows),
        }
    return report


def validate_report(root, report, source):
    journey = report.get("journey", {})
    previous = json.loads((root / FIXTURE).read_text(encoding="utf-8"))
    current = journey.get("current", {})
    if (
        journey.get("condition") != "KNOW-041"
        or journey.get("source") != source
        or journey.get("baseline") != previous
        or current.get("artifact") != report.get("hashes")
        or journey.get("calls") != expected_calls()
        or journey.get("models") != model_identities(expected_index_models())
        or journey.get("version_change") != "同じ実モデルで実行版識別子の切替を合成"
    ):
        raise ValueError("検索の実モデル・実行元・呼出し証跡が一致しません。")
    if (
        current.get("healthy") != previous["healthy"]
        or current.get("recovered") != current.get("healthy")
        or current.get("outage") != previous["outage"]
        or current.get("version_change") != current.get("outage")
        or journey.get("wrong_rate") != 0
        or journey.get("metrics") != metrics(current)
        or journey.get("baseline_metrics") != metrics(previous)
    ):
        raise ValueError("検索の順位・引用・互換性の受入条件が一致しません。")
    return True


def main(probe_command=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path, default=Path("build/encoder"))
    parser.add_argument("--capture-baseline", type=Path)
    parser.add_argument("--legacy", action="store_true")
    args = parser.parse_args()
    result = replay(
        args.dist.resolve(), legacy=args.legacy, **({"probe_command": probe_command} if probe_command else {})
    )
    if args.capture_baseline:
        args.capture_baseline.write_text(json.dumps(summarize(result), ensure_ascii=False, indent=2) + "\n")
        return
    assert not args.legacy
    from packages.tools.ci.provenance import identity

    source = identity()
    previous = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert len(result["healthy"]) == len(QUESTIONS)
    assert not any(row["wrong"] for row in result["healthy"] + result["outage"])
    assert all(row["rank"] == 1 for row in result["healthy"][:4])
    assert all(not row["order"] and not row["citations"] for row in result["healthy"][4:])
    path = Path("build/evidence/encoder.json")
    report = json.loads(path.read_text(encoding="utf-8"))
    report["journey"] = {
        "condition": "KNOW-041",
        "source": source,
        "baseline": previous,
        "current": summarize(result),
        "calls": result["model_calls"],
        "wrong_rate": sum(row["wrong"] for row in result["healthy"]) / len(QUESTIONS),
        "version_change": "同じ実モデルで実行版識別子の切替を合成",
        "models": model_identities(result["index_models"]),
        "metrics": metrics(result),
        "baseline_metrics": metrics(previous),
    }
    validate_report(Path.cwd(), report, source)
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("KNOW-041 実配布モデルの検索・引用・版境界: 合格")


if __name__ == "__main__":
    main()
