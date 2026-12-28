"""合成構成と一時ディレクトリで文書の復元経路を演習する。"""

import json
import os
import re
import shutil
import subprocess
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic_ns, time_ns
from unittest.mock import patch

from packages.backend.src import worker
from packages.backend.src.wiki import Problem, Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.testing.synthetic_lifecycle import plan


def configuration(template):
    """同じ実合成のロール・本文・キュー・DB・入口を模擬公開と同じ厳密判定で確認する。"""
    explicit = os.environ.get("VERIFIED_COMMIT") or os.environ.get("GITHUB_SHA")
    [api] = [
        row["Properties"]
        for row in template["Resources"].values()
        if row["Type"] == "AWS::Lambda::Function"
        and row["Properties"]["Handler"] == "packages.backend.src.api.handler"
    ]
    sha = explicit or api["Environment"]["Variables"].get("FUMITSUGI_SOURCE_SHA")
    return plan(template, sha, local_unbound=sha is None)


def fingerprint(value):
    return sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    ).hexdigest()


def source_identity():
    # GitHubの公開証跡では必須の同版照合を省略しない。ローカル試験だけ別の実行IDで表示する。
    if os.getenv("GITHUB_RUN_ID"):
        from packages.tools.ci.provenance import identity

        return identity()
    return {
        "sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "event": "local",
        "run": "local",
    }


def group(w, kind="プロジェクト", **changes):
    return w.group(
        {
            "kind": kind,
            "name": kind,
            "leaders": [w.me],
            "members": [],
            "parent": None,
            "viewers": [],
            "steps": [],
            "expected": 0,
            **changes,
        }
    )


def doc(w, project, **changes):
    return w.document({"project": project["id"], "steps": [], "viewers": [], "expected": 0, **changes})


def update(w, document, text="復旧手順を実行します。"):
    return w.revise(
        document["id"],
        {
            "title": "復旧手順",
            "expected": document["sequence"],
            "sections": [{"heading": "復旧", "text": text}],
            "attachments": [{"name": "手順.txt", "data": "YWJj"}],
        },
    )


LOCAL_ACCOUNT = "111111111111"
LOCAL_TARGET = "isolated-local"
LOCAL_POINT = "synthetic-checkpoint"


UNAVAILABLE = ["AWS IAM実行", "DSQL実機", "S3実機", "SQS実機", "実災害時の独立した失効台帳・RPO/RTO"]
RPO_SCOPE = "合成DBの確定した未復元操作と復元点の時点差"
RTO_SCOPE = "合成復元の開始から本文・認可・索引・通知確認まで（中断・破損の再試行を含む）"
REVOCATION_SCOPE = "合成の復元点外で確認した取消世代。実災害時に独立した台帳がなければ再開不可。"
MEASUREMENTS = {
    "decision_records": 2,
    "retained_revocations": 1,
    "lost_revisions": 1,
    "attachment_bytes": 3,
    "failed_restore_attempts": 2,
    "published_index_and_notice": 1,
    "checkpoint_unchanged": True,
    "isolated_deleted": True,
}

OBSERVATIONS = [
    "復元先既存・異時点・本文欠落・異なるDBを拒否",
    "DBと本文のハッシュ一致",
    "承認票・監査・添付一致",
    "取消後に古い復元点を拒否",
    "取消済みの閲覧・添付を実HTTPで拒否",
    "索引・通知再構築と二重配送",
    "復元点後の新規申請1件は未復元",
    "隔離先の削除確認",
    "同じ業務復元点から中断・破損を片付けて再試行",
    "公開判断と閲覧判断の理由・監査行との対応を維持",
    "復旧後の公開版・消失版・作業版・公開履歴・旧版直URL・添付を個別HTTPで照合",
    "失効後の全拒否で物理DB・本文原本を変更しない",
]


def validate_plan(account, budget, target, point):
    if (
        account != LOCAL_ACCOUNT
        or type(budget) is not int
        or budget != 0
        or target != LOCAL_TARGET
        or point != LOCAL_POINT
        or any(os.getenv(k) for k in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"))
    ):
        raise ValueError("隔離した合成環境だけを指定してください。")


def inventory(path):
    if not path.is_dir() or path.is_symlink() or any(parent.is_symlink() for parent in path.parents):
        raise ValueError("隔離復元点の実体を確認できません。")
    entries = sorted(path.rglob("*"))
    if any(item.is_symlink() or not (item.is_dir() or item.is_file()) for item in entries):
        raise ValueError("隔離復元点の実体を確認できません。")
    return {
        item.relative_to(path).as_posix(): sha256(item.read_bytes()).hexdigest()
        for item in entries
        if item.is_file()
    }


def restore_point(source, destination, expected):
    # 既存のディレクトリ（空でも）や異なる復元点を上書きしない。
    if destination.exists() or destination.is_symlink():
        raise ValueError("復元先が既にあります。")
    if any(parent.is_symlink() for parent in destination.parents):
        raise ValueError("隔離復元先の親にリンクがあります。")
    if not expected or inventory(source) != expected:
        raise ValueError("DBまたは本文の復元点が一致しません。")
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError("復元点の内部には復元できません。")
    # 新規作成の排他を取ってから転送する。中断時だけ自分が確保した隔離先を片付け、再試行を可能にする。
    destination.mkdir()
    try:
        shutil.copytree(source, destination, symlinks=True, dirs_exist_ok=True)
        if inventory(destination) != expected or inventory(source) != expected:
            raise ValueError("復元後のDBまたは本文のハッシュが一致しません。")
    except BaseException:
        shutil.rmtree(destination)
        raise


def check_revocation(db, doc_id, grant_id, generation):
    # 時点以降に失効した権限が復元先で有効なままなら業務を再開しない。
    grant = db.get("access", grant_id)
    if (
        not grant
        or grant["document"] != doc_id
        or grant["generation"] != generation
        or grant["status"] != "取消済み"
    ):
        raise ValueError("復元先に確定済みの閲覧承認取消が反映されていません。")
    reader = Wiki(db, Objects(), grant["author"])
    for attachment in (None, "手順.txt"):
        try:
            reader.read(doc_id, attachment=attachment)
        except Problem as exc:
            if exc.code != 404:
                raise ValueError("失効した閲覧権の拒否を確認できません。") from exc
        else:
            raise ValueError("失効した閲覧権が復活しました。")
    return True


def verify_reopened_http(key, version, sections, lost):
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal

    actor = ["owner"]
    path = "/api/documents/" + key
    with (
        patch.dict(app.dependency_overrides, {principal: lambda: (actor[0], False, False)}),
        TestClient(app) as client,
    ):
        current = client.get(path)
        assert (
            current.status_code == 200
            and current.json()["id"] == version
            and current.json()["sections"] == sections
        )
        explicit = client.get(path, params={"revision": version})
        assert (
            explicit.status_code == 200
            and explicit.json()["id"] == version
            and explicit.json()["sections"] == sections
        )
        assert client.get(path, params={"revision": lost}).status_code == 404
        assert client.get(path + "/attachments/手順.txt", params={"revision": lost}).status_code == 404
        file = client.get(path + "/attachments/手順.txt", params={"revision": version})
        assert file.status_code == 200 and file.content == b"abc"
        assert file.headers["Cache-Control"] == "private, no-store"
        # 拒否時の物理DB・原本不変を、正常閲覧の監査行を保存した後に確認する。
        db_path = Path(os.environ["WIKI_DB"])
        objects_path = Path(os.environ["WIKI_OBJECTS"])
        before = sha256(db_path.read_bytes()).hexdigest(), inventory(objects_path)
        actor[0] = "reader"
        denied_requests = (
            (path, {}, 404),
            (path, {"revision": version}, 404),
            (path, {"revision": lost}, 404),
            (path, {"workspace": "true", "revision": version}, 403),
            (path + "/versions", {}, 403),
            (path + "/versions/" + version, {}, 403),
            (path + "/attachments/手順.txt", {"revision": version}, 404),
            (path + "/attachments/手順.txt", {"revision": version, "workspace": "true"}, 403),
        )
        for denied_path, params, status in denied_requests:
            denied = client.get(denied_path, params=params)
            assert denied.status_code == status and b"abc" not in denied.content
            assert "sections" not in denied.json() and "settings" not in denied.json()
        assert before == (sha256(db_path.read_bytes()).hexdigest(), inventory(objects_path))


def drill(template, account=LOCAL_ACCOUNT, budget=0, target=LOCAL_TARGET, restore=LOCAL_POINT):
    validate_plan(account, budget, target, restore)
    config = configuration(template)
    queue, bucket, batch = (config[name] for name in ("queue", "body", "batch"))
    with (
        TemporaryDirectory(prefix="fumitsugi-drill-") as tmp,
        patch(
            "botocore.httpsession.URLLib3Session.send",
            side_effect=AssertionError("隔離演習から実サービスへの通信は禁止"),
        ),
    ):
        root = Path(tmp)
        live = root / "synthetic"
        live.mkdir()
        restored = root / "restored"
        old = root / "before-revocation"
        checkpoint = root / "snapshot"

        def local(path):
            return patch.dict(os.environ, WIKI_DB=str(path / "db"), WIKI_OBJECTS=str(path / bucket))

        begin = time_ns()
        begin_tick = monotonic_ns()
        with local(live), transaction(True) as db:
            w = Wiki(db, Objects(), "owner")
            readers = group(w, "部署", members=["reader", "lead"])
            project = group(w, leaders=["owner", "lead"], viewers=[readers["id"]])
            item = update(
                w, doc(w, project, steps=[project["id"]], request_access=True, access_steps=[project["id"]])
            )
            key = item["id"]
            version = item["draft"]
            w.me = "lead"
            w.vote(key, version, True, reason="合成公開判断")
            w.me = "reader"
            requested = w.request_access(key)
            w.me = "lead"
            granted = w.access_vote(requested["id"], requested["generation"], True, reason="合成閲覧判断")
            assert granted["status"] == "承認済み"
            w.me = "reader"
            assert w.read(key)["id"] == version
            assert w.read(key, attachment="手順.txt")["data"] == "YWJj"
        # 古い復元点は、その後に確定した取消を含まない。
        old_manifest = inventory(live)
        restore_point(live, old, old_manifest)
        with local(live), transaction(True) as db:
            w = Wiki(db, Objects(), "owner")
            revoked = w.revoke_access(granted["id"], granted["generation"])
            assert revoked["status"] == "取消済み"
            audit = db.rows("audit")
            assert audit
            document = db.get("doc", key)
            revision = db.get("rev", version)
            decisions = db.rows("decision")
            assert len(decisions) == 2
            assert {(row["result"], row["reason"]) for row in decisions} == {
                ("承認", "合成公開判断"),
                ("閲覧承認", "合成閲覧判断"),
            }
            by_event = {row["id"]: row for row in audit}
            for decision in decisions:
                event = by_event[decision["event"]]
                assert decision["document"] == key and decision["revision"] == version
                assert (decision["actor"], decision["result"], decision["id"]) == (
                    event["actor"],
                    event["kind"],
                    event["decision_key"],
                )
                assert decision["reason_recorded"] is True
            original = Objects().read(version)
            assert revision["votes"] == ["lead"]
            assert db.get("index", version) is None
        old_probe = root / "old-isolated-probe"
        restore_point(old, old_probe, old_manifest)
        with local(old_probe), transaction(True) as db:
            old_reader = Wiki(db, Objects(), "reader")
            assert old_reader.read(key)["id"] == version
            assert old_reader.read(key, attachment="手順.txt")["data"] == "YWJj"
        assert inventory(old) == old_manifest
        # 復旧時に必要な取消の世代。実災害で独立の台帳・証跡から取得できなければ再開不可。
        revoked_reference = {"document": key, "grant": revoked["id"], "generation": revoked["generation"]}
        with local(old), transaction() as db:
            try:
                check_revocation(db, key, revoked["id"], revoked["generation"])
            except ValueError as exc:
                if "取消" not in str(exc):
                    raise
            else:
                raise ValueError("古い復元点から閲覧承認が復活する誤りを検出できません。")
        point = time_ns()
        point_tick = monotonic_ns()
        manifest = inventory(live)
        restore_point(live, checkpoint, manifest)
        missing_body = root / "missing-body"
        wrong_db = root / "wrong-db"
        restore_point(checkpoint, missing_body, manifest)
        restore_point(checkpoint, wrong_db, manifest)
        (missing_body / bucket / version).unlink()
        shutil.copyfile(old / "db", wrong_db / "db")
        # 復元先の誤指定・既存ファイル保護と本文欠落／異なるDBの検出を負例で確認。
        for bad_source, bad_destination, bad_manifest in (
            (checkpoint, live, manifest),
            (old, root / "wrong-checkpoint", manifest),
            (missing_body, root / "missing-body-destination", manifest),
            (wrong_db, root / "wrong-db-destination", manifest),
        ):
            try:
                restore_point(bad_source, bad_destination, bad_manifest)
            except ValueError:
                pass
            else:
                raise ValueError("誤った復元先または時点を拒否できません。")
        assert inventory(live) == manifest

        # 復元点後の確定した新しい申請を意図的に失う。RPOを失われる書込みの時点差として計測する。
        with local(live), transaction(True) as db:
            w = Wiki(db, Objects(), "owner")
            later = update(w, db.get("doc", key), "復元点後の新しい申請")
            lost = later["draft"]
            assert lost and lost != version
        latest_acknowledged = time_ns()
        latest_tick = monotonic_ns()
        incident = time_ns()
        incident_tick = monotonic_ns()
        # 中断・破損時も同じ業務checkpointからの完全再試行を行う。RTOはこの失敗時間を除外しない。
        copytree = shutil.copytree
        failures = 0

        def interrupted(src, dst, **_):
            shutil.copyfile(src / "db", dst / "db")
            raise OSError("合成の転送中断")

        def corrupted(src, dst, *args, **kwargs):
            result = copytree(src, dst, *args, **kwargs)
            if dst == restored:
                (dst / bucket / version).write_bytes(b"synthetic-corrupted-body")
            return result

        for transfer, error in ((interrupted, OSError), (corrupted, ValueError)):
            with patch.object(shutil, "copytree", transfer):
                try:
                    restore_point(checkpoint, restored, manifest)
                except error:
                    failures += 1
                else:
                    raise ValueError("不完全な復元を拒否できません。")
            assert not restored.exists() and inventory(checkpoint) == manifest
        restore_point(checkpoint, restored, manifest)
        checkpoint_unchanged = inventory(checkpoint) == inventory(restored) == manifest
        assert checkpoint_unchanged
        with local(restored):
            with transaction() as db:
                assert db.rows("audit") == audit
                assert db.get("doc", key) == document
                assert db.get("rev", version) == revision and db.rows("decision") == decisions
                assert db.get("access", revoked["id"]) == revoked
                lost_count = int(db.get("rev", lost) is None and not (restored / bucket / lost).exists())
                assert lost_count == 1
                assert db.get("index", version) is None and not db.rows("notice")
                assert Objects().read(version) == original
                check_revocation(
                    db,
                    **{
                        "doc_id": revoked_reference["document"],
                        "grant_id": revoked_reference["grant"],
                        "generation": revoked_reference["generation"],
                    },
                )
                w = Wiki(db, Objects(), "owner")
                assert w.read(key, attachment="手順.txt")["data"] == "YWJj"
                messages = [dict(body=j["id"], messageId=j["id"], eventSourceARN=queue) for j in db.rows("outbox")]
            assert messages and len(messages) <= batch
            for _ in range(2):
                assert worker.consume({"Records": messages}, None) == {"batchItemFailures": []}
            with transaction() as db:
                assert not db.rows("outbox")
                assert [r["id"] for r in db.rows("notice")] == [version]
                assert db.get("index", version)["sections"] == original["sections"]
                w = Wiki(db, Objects(), "owner")
                assert w.read(key)["sections"] == original["sections"]
                revocation_count = int(check_revocation(db, key, revoked["id"], revoked["generation"]))
                assert revocation_count == 1 and db.rows("decision") == decisions
                assert db.get("rev", version) == revision
                assert db.get("access", revoked["id"]) == revoked
                assert set(r["id"] for r in audit) <= set(r["id"] for r in db.rows("audit"))
                notice_index_count = len(db.rows("notice"))
                assert notice_index_count == len(db.rows("index")) == 1
                decision_count = len(db.rows("decision"))
            verify_reopened_http(key, version, original["sections"], lost)
        checkpoint_unchanged = checkpoint_unchanged and inventory(checkpoint) == manifest
        assert checkpoint_unchanged
        resumed = time_ns()
        resumed_tick = monotonic_ns()
    from base64 import b64decode

    deleted = time_ns()
    deleted_tick = monotonic_ns()
    assert not root.exists()
    measurements = {
        "decision_records": decision_count,
        "retained_revocations": revocation_count,
        "lost_revisions": lost_count,
        "attachment_bytes": len(b64decode(original["attachments"][0]["data"])),
        "failed_restore_attempts": failures,
        "published_index_and_notice": notice_index_count,
        "checkpoint_unchanged": checkpoint_unchanged,
        "isolated_deleted": not root.exists(),
    }
    assert measurements == MEASUREMENTS
    return dict(
        mode="合成・ローカル",
        account=account,
        target=target,
        restore_point=restore,
        budget_yen=budget,
        production=False,
        unavailable=UNAVAILABLE.copy(),
        measurements=measurements,
        observations=OBSERVATIONS.copy(),
        checkpoint_fingerprint=fingerprint(manifest),
        checkpoint_manifest=manifest,
        template_fingerprint=fingerprint(template),
        configuration_fingerprint=fingerprint(config),
        monotonic_ticks={
            "begin": begin_tick,
            "point": point_tick,
            "latest": latest_tick,
            "start": incident_tick,
            "resumed": resumed_tick,
            "deleted": deleted_tick,
        },
        begin=begin,
        point=point,
        latest_acknowledged=latest_acknowledged,
        start=incident,
        resumed=resumed,
        deleted=deleted,
        rpo_ns=latest_tick - point_tick,
        rto_ns=resumed_tick - incident_tick,
        cleanup_ns=deleted_tick - resumed_tick,
        rpo_scope=RPO_SCOPE,
        rto_scope=RTO_SCOPE,
        real_rpo_ns=None,
        real_rto_ns=None,
        revocation_guard_scope=REVOCATION_SCOPE,
    )


def validate_receipt(report, source, template=None):
    times = [report.get(key) for key in ("begin", "point", "latest_acknowledged", "start", "resumed", "deleted")]
    ticks = report.get("monotonic_ticks", {})
    if not isinstance(ticks, dict):
        raise ValueError("復旧の単調時計とRPO/RTOが不一致です。")
    ordered_ticks = [ticks.get(name) for name in ("begin", "point", "latest", "start", "resumed", "deleted")]
    if (
        set(ticks) != {"begin", "point", "latest", "start", "resumed", "deleted"}
        or any(type(t) is not int or t <= 0 for t in ordered_ticks)
        or ordered_ticks != sorted(ordered_ticks)
        or report.get("rpo_ns") != ticks["latest"] - ticks["point"]
        or report.get("rto_ns") != ticks["resumed"] - ticks["start"]
        or report.get("cleanup_ns") != ticks["deleted"] - ticks["resumed"]
    ):
        raise ValueError("復旧の単調時計とRPO/RTOが不一致です。")
    config = configuration(template) if template is not None else None
    if template is not None and (
        report.get("template_fingerprint") != fingerprint(template)
        or report.get("configuration_fingerprint") != fingerprint(config)
    ):
        raise ValueError("合成復旧構成の証跡が不一致です。")
    manifest = report.get("checkpoint_manifest")
    if (
        not isinstance(manifest, dict)
        or len(manifest) != 2
        or "db" not in manifest
        or any(
            not isinstance(name, str)
            or Path(name).is_absolute()
            or ".." in Path(name).parts
            or not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            for name, digest in manifest.items()
        )
        or fingerprint(manifest) != report.get("checkpoint_fingerprint")
    ):
        raise ValueError("隔離復旧の復元点明細と指紋が不一致です。")
    [original] = [name for name in manifest if name != "db"]
    if not re.fullmatch((re.escape(config["body"]) if config else r"[A-Za-z0-9]+") + r"/[0-9a-f]{32}", original):
        raise ValueError("隔離復旧の本文復元点と合成構成が不一致です。")
    if (
        report.get("source") != source
        or report.get("mode") != "合成・ローカル"
        or report.get("production") is not False
        or report.get("account") != LOCAL_ACCOUNT
        or report.get("target") != LOCAL_TARGET
        or report.get("restore_point") != LOCAL_POINT
        or type(report.get("budget_yen")) is not int
        or report["budget_yen"] != 0
        or report.get("observations") != OBSERVATIONS
        or any(
            not isinstance(report.get(key), str) or not re.fullmatch(r"[0-9a-f]{64}", report[key])
            for key in ("checkpoint_fingerprint", "template_fingerprint", "configuration_fingerprint")
        )
        or any(type(item) is not int or item <= 0 for item in times)
        or times != sorted(times)
        or any(type(report.get(key)) is not int or report[key] <= 0 for key in ("rpo_ns", "rto_ns", "cleanup_ns"))
        or report.get("unavailable") != UNAVAILABLE
        or report.get("rpo_scope") != RPO_SCOPE
        or report.get("rto_scope") != RTO_SCOPE
        or report.get("revocation_guard_scope") != REVOCATION_SCOPE
        or json.dumps(report.get("measurements"), sort_keys=True) != json.dumps(MEASUREMENTS, sort_keys=True)
        or "real_rpo_ns" not in report
        or report["real_rpo_ns"] is not None
        or "real_rto_ns" not in report
        or report["real_rto_ns"] is not None
    ):
        raise ValueError("隔離復旧の検証元・観測・実値が不一致です。")


def main():
    import argparse

    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser()
    parser.add_argument("template", type=Path)
    parser.add_argument("account")
    parser.add_argument("budget", type=int)
    parser.add_argument("--target", default=LOCAL_TARGET)
    parser.add_argument("--restore-point", default=LOCAL_POINT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    source = identity()
    template = json.loads(args.template.read_text())
    result = drill(template, args.account, args.budget, args.target, args.restore_point)
    report = {"source": source, **result}
    validate_receipt(report, source, template)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
