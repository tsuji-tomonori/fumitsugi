"""読込・表示・単一変更・保存・再読込の計時を混ぜずに記録する。"""

import json
import platform
import resource
import sys
from datetime import UTC, datetime
from math import ceil
from multiprocessing import get_context
from pathlib import Path
from time import monotonic

from packages.model.src.office_document import Document
from packages.model.src.office_package import digest
from packages.model.src.office_workspace import book_change, document_change, opened, status
from tests.office_fixtures import ledger, pages


def p95(values):
    return sorted(values)[ceil(len(values) * 0.95) - 1]


def elapsed(start):
    return round((monotonic() - start) * 1000, 3)


def measure(path, count=30):
    fmt = path.suffix[1:]
    raw = path.read_bytes()
    info = dict(format=fmt, source=digest(raw), bytes=len(raw), samples=[])
    start = monotonic()
    model = opened(raw, fmt)
    info["initial_ms"] = elapsed(start)
    view = status(model, None, None)["view"]
    info["shown_ms"] = elapsed(start)
    info["parts"] = len(model.pkg.files)
    info["expanded"] = sum(map(len, model.pkg.files.values()))
    if fmt == "xlsx":
        info.update(
            rows=len(model.rows),
            cells=view["cells"],
            sheets=len(view["sheets"]),
            formulas=view["formulas"],
            charts=view["charts"],
        )
    else:
        info.update(
            paragraphs=len(model.lines),
            pages=view["pages"],
            images=len(model.pkg.targets(model.pkg.main, "image")),
            tables=view["tables"],
        )
    for n in range(count + 2):
        start = monotonic()
        model.pkg.start = start
        if fmt == "xlsx":
            model.calc.start = start
            model = book_change(
                model, "明細", dict(kind="cell", target="A1", value=str(n + 2), options={"type": "number"})
            )
            rows = model.projection("提出用", "B1")
            total = info["formulas"] - 2
            if rows != [[total * (total + 3) // 2 + n + 1]]:
                raise ValueError("明細の再集計が不一致です。")
        else:
            text = f"先頭の更新 {n}"
            document_change(model, dict(kind="paragraph", target="2", value=text, options={}))
            model = Document(model.pkg)
            plans = model.paper("-")["pages"]
            if len(plans) != info["pages"] or text not in [line[-1] for line in plans[0]["lines"]]:
                raise ValueError("先頭の変更とページ数が不一致です。")
            info["composed_pages"] = len(plans)
        if n >= 2:
            info["samples"].append(elapsed(start))
    info["p95_ms"] = p95(info["samples"])
    info["calculation_target_met"] = count >= 30 and info["p95_ms"] <= 1000
    start = monotonic()
    model.pkg.start = start
    payload = model.pkg.save()
    info.update(save_ms=elapsed(start), stored_bytes=len(payload), result=digest(payload))
    start = monotonic()
    again = opened(payload, fmt)
    info["reload_ms"] = elapsed(start)
    if fmt == "xlsx":
        if again.projection("提出用", "B1") != rows:
            raise ValueError("再読込後の集計結果が不一致です。")
        info["total"] = int(rows[0][0])
    elif again.lines[2] != text or again.paper("-")["pages"] != plans:
        raise ValueError("再読込後の先頭段落が不一致です。")
    info["peak_kib_process"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return info


def run(folder):
    folder.mkdir(parents=True, exist_ok=True)
    result = {
        "platform": platform.system(),
        "machine": platform.machine(),
        "cpu": next(
            line.partition(":")[2].strip()
            for line in Path("/proc/cpuinfo").read_text().splitlines()
            if line.startswith("model name")
        ),
        "python": platform.python_version(),
        "utc": datetime.now(UTC).isoformat(),
        "warmup": 2,
    }
    for filename, make in (
        ("dense.xlsx", ledger),
        ("sparse.xlsx", lambda: ledger(sparse=True)),
        ("pages.docx", pages),
    ):
        fixture = folder / filename
        fixture.write_bytes(make())
        try:
            with get_context("spawn").Pool(1) as pool:
                record = pool.apply(measure, (fixture,))
        except ValueError as error:
            record = {"failed": str(error)}
        result[filename] = record
        print(filename, {key: val for key, val in record.items() if key != "samples"}, flush=True)
        (folder / "measurements.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")


FILES = ("dense.xlsx", "sparse.xlsx", "pages.docx")
PRICES = {
    "region": "ap-northeast-1",
    "list": "https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/{service}/{version}/ap-northeast-1/index.json",
    "AWSLambda": "20261210235912",
    "AmazonS3": "20261214230727",
    "lambda_gb_second_usd": 0.0000166667,
    "lambda_request_usd": 0.0000002,
    "standard_gb_month_usd": 0.025,
    "put_usd": 0.0000047,
    "get_usd": 0.00000037,
}


def estimate(record, browser):
    # 確認・取込・更新・再読込を1回ずつ、原本と下書きを1か月保管する。
    seconds = (browser["open_ms"] + browser["save_ms"] + browser["reload_ms"]) / 1000
    envelope = len(json.dumps(dict(document="0" * 32, data="")))
    storage = sum(envelope + 4 * ceil(length / 3) for length in (record["bytes"], browser["saved_bytes"]))
    compute = seconds * PRICES["lambda_gb_second_usd"] + 4 * PRICES["lambda_request_usd"]
    objects = storage * PRICES["standard_gb_month_usd"] / 2**30
    requests = 2 * (PRICES["put_usd"] + PRICES["get_usd"])
    return {
        "objects_bytes": storage,
        "lambda_gb_seconds": seconds,
        "lambda_usd": round(compute, 10),
        "s3_month_usd": round(objects, 10),
        "s3_requests_usd": round(requests, 10),
        "total_usd": round(compute + objects + requests, 10),
    }


def measured(data):
    results = {}
    for name in FILES:
        backend, browser = data["engine"][name], data["client"][name]
        if "failed" in backend or "failed" in browser:
            results[name] = {"status": "失敗"}
            continue
        if backend["source"] != browser["source"] or not all(
            len(sample["samples"]) == 30
            and p95(sample["samples"]) == sample["p95_ms"]
            and min(sample["samples"]) > 0
            for sample in (backend, browser)
        ):
            raise ValueError("計測の対象、回数またはp95が一致しません。")
        within = backend["p95_ms"] <= 1000 and browser["p95_ms"] <= 100
        results[name] = {"status": "達成" if within else "未達", **estimate(backend, browser)}
    return results


def record(folder, output):
    data = {
        "engine": json.loads((folder / "measurements.json").read_text()),
        "client": json.loads((folder / "browser.json").read_text()),
        "prices": PRICES,
        "scenario": "東京での検査・取込・編集・再読込の4回分。ローカルブラウザーの経過時間を1 GBのLambda実行秒に仮置き。S3 Standardは最初の50 TBの単価で2 PUT・2 GETと2版を1か月保存。割引・無料枠、税、通信、認証、DB、監視、同期は含めない。",
    }
    data["summary"] = measured(data)
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        record(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        run(Path(sys.argv[1]))
