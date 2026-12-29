"""通常ブラウザー生成元を封印し、同じ原本の画像検査と配布計測を別runnerで完結する。"""

import argparse
import hashlib
import json
import os
import re
import shutil
from pathlib import Path

from packages.tools.build_frontend import DIST, inventory
from packages.tools.ci.native_distribution import attempt, producer, product_files
from packages.tools.ci.provenance import digest, files, identity
from packages.tools.ci.screen_privacy import verify as verify_privacy

CAPTURE = Path("distribution-capture.json")
PROOF = Path("distribution-capture-proof.json")
IMPORTED = Path("build/core-capture-import.json")
GUIDES = Path("distribution-guides.json")
HTTP_LOG = Path("build/evidence/browser.jsonl")
CONTROL = "build/privacy-control.png"
SITE = Path("build/verified-site")
IMAGE_DIRS = ("build/evidence/screenshots", "build/evidence/demo-review", "build/evidence/demo-intake")
FINAL_ONLY = {
    PROOF.as_posix(),
    "build/evidence/browser-coverage.json",
    "build/evidence/encoder.json",
    "build/evidence/capacity.json",
    "build/evidence/encoder-unit-coverage.json",
    "build/evidence/encoder-tools-coverage.json",
    "build/evidence/lambda-build-coverage.json",
    "cdk.out/Fumitsugi.template.json",
}


def write_new(path, data):
    with path.open("x", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write("\n")


def capture_files(root, checkout, *, control=True):
    names = set(files(root, "distribution-core", checkout=checkout)) - FINAL_ONLY
    if control:
        names.add(CONTROL)
    return names


def file_hashes(root, names):
    result = {}
    for name in sorted(names):
        path = root / name
        if not path.is_file() or any((root / p).is_symlink() for p in (Path(name), *Path(name).parents)):
            raise ValueError(f"通常撮影の実原本がありません: {name}")
        result[name] = digest(path)
    return result


def validate_browser(root, checkout, source, current):
    from packages.tools.ci.browser_runs import CAPTURE_STAGES, PORTS, RUN_RECEIPT, check_receipt
    from packages.tools.ci.browser_trace import REPORT as TRACE_REPORT
    from packages.tools.ci.browser_trace import check_report
    from packages.tools.ci.guide_stage_ranges import REPORT as RANGE_REPORT
    from packages.tools.ci.guide_stage_ranges import check_part
    from packages.tools.testing.frontend_build_coverage import REPORT, verify_receipt

    frontend = (root / "build/frontend.json").read_bytes()
    if json.loads(frontend)["sha"] != source["sha"]:
        raise ValueError("通常撮影の配布版が異なります。")
    recovery = json.loads((root / "build/evidence/recovery.json").read_text())
    if recovery != {
        "source": source,
        "environment": "ローカル配布E2E",
        "observations": ["配布版一致", "版不一致を拒否", "切り戻し後の版一致"],
        "browser_job": "distribution-capture",
    }:
        raise ValueError("通常撮影の復旧実測生成元が異なります。")
    record = json.loads((root / REPORT).read_text())
    if record["attempt"] != current:
        raise ValueError("通常撮影の配布再生成の試行が異なります。")
    verify_receipt(record, checkout, source, frontend)
    check_receipt(json.loads((root / RUN_RECEIPT).read_text()), source, CAPTURE_STAGES)
    check_report(
        json.loads((root / TRACE_REPORT).read_text()),
        source,
        checkout,
        json.loads(frontend)["files"],
        {stage: PORTS[stage] for stage in CAPTURE_STAGES},
    )
    check_part(
        json.loads((root / RANGE_REPORT).read_text()),
        source,
        checkout,
        current,
        (root / RUN_RECEIPT).read_bytes(),
        "capture",
    )


def captured(root, checkout, source, current):
    if root.is_symlink():
        raise ValueError("通常撮影の原本をリンクから取得しません。")
    validate_browser(root, checkout, source, current)
    return {
        "source": source,
        "attempt": current,
        "files": file_hashes(root, capture_files(root, checkout)),
    }


def seal(root, checkout, source, current):
    write_new(root / CAPTURE, captured(root, checkout, source, current))


def check_capture(root, checkout, source, current, *, extracted):
    if (root / CAPTURE).is_symlink():
        raise ValueError("通常撮影の原本をリンクから取得しません。")
    record = json.loads((root / CAPTURE).read_text())
    if record != captured(root, checkout, source, current):
        raise ValueError("通常撮影の原本・SHA・試行が異なります。")
    if extracted:
        entries = list(root.rglob("*"))
        actual = {p.relative_to(root).as_posix() for p in entries if p.is_file()}
        if any(p.is_symlink() or not (p.is_file() or p.is_dir()) for p in entries) or actual != {
            CAPTURE.as_posix(),
            *record["files"],
        }:
            raise ValueError("通常撮影の中間成果物に欠落・余剰があります。")
    return record


def copy_verified(root, checkout, names):
    for name in names:
        target = checkout / name
        if target.exists() or any((checkout / p).is_symlink() for p in (Path(name), *Path(name).parents)):
            raise ValueError(f"通常撮影の原本を上書きしません: {name}")
    for name in sorted(names):
        target = checkout / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with (root / name).open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)


def encoded(data, *, sort=True, ascii=False):
    return (json.dumps(data, ensure_ascii=ascii, sort_keys=sort, indent=2) + "\n").encode()


def import_record(record, origin):
    return {
        "source": record["source"],
        "attempt": record["attempt"],
        "producer": origin,
        "capture_sha256": hashlib.sha256(encoded(record)).hexdigest(),
    }


def import_capture(root, checkout, source, origin, current):
    origin = producer(origin, current)
    if root.resolve().is_relative_to(checkout.resolve()) or checkout.resolve().is_relative_to(root.resolve()):
        raise ValueError("通常撮影の展開元とcheckoutを分離してください。")
    record = check_capture(root, checkout, source, current, extracted=True)
    copy_verified(root, checkout, {CAPTURE.as_posix(), *record["files"]})
    if check_capture(checkout, checkout, source, current, extracted=False) != record:
        raise ValueError("通常撮影の取得後の原本が異なります。")
    # CDKの合成は従来どおり派生ガイド画像・release markerをまだ含まない製品資材で実行。
    base = product_files(json.loads((checkout / "build/frontend.json").read_text())["files"])
    if (checkout / DIST).exists():
        raise ValueError("通常製品の合成入力を上書きしません。")
    for name in sorted(base):
        target = checkout / DIST / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with (checkout / SITE / name).open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)
    if inventory(checkout / DIST) != base:
        raise ValueError("通常製品の合成入力が撮影元と異なります。")

    imported = import_record(record, origin)
    if imported["capture_sha256"] != digest(checkout / CAPTURE):
        raise ValueError("通常撮影の原本manifestのバイトが異なります。")
    write_new(checkout / IMPORTED, imported)


def verify_import(root, record, origin):
    imported = import_record(record, origin)
    path = root / IMPORTED
    if (
        path.is_symlink()
        or not path.is_file()
        or json.loads(path.read_text()) != imported
        or imported["capture_sha256"] != digest(root / CAPTURE)
    ):
        raise ValueError("通常撮影の取得時と検査時の生成元・原本が異なります。")
    return imported


def guide_input(root, checkout, source, origin, current):
    """同一の撮影・配布原本だけでガイド検査を起動する。"""
    import_capture(root, checkout, source, origin, current)
    shutil.copyfile(checkout / SITE / "release.json", checkout / DIST / "release.json")
    shutil.copytree(checkout / SITE / "guide-pages", checkout / DIST / "guide-pages")


def guide_reports(root, receipt, trace, source, checkout, *, stages):
    from packages.tools.ci.browser_runs import PORTS, check_receipt
    from packages.tools.ci.browser_trace import check_report

    check_receipt(receipt, source, stages)
    check_report(
        trace,
        source,
        checkout,
        json.loads((root / "build/frontend.json").read_text())["files"],
        {stage: PORTS[stage] for stage in stages},
    )


def seal_guides(root, checkout, source, origin, current, directory):
    from packages.tools.ci.browser_runs import GUIDE_STAGES, RUN_RECEIPT
    from packages.tools.ci.browser_trace import REPORT as TRACE_REPORT
    from packages.tools.ci.guide_stage_ranges import REPORT as RANGE_REPORT
    from packages.tools.ci.guide_stage_ranges import check_part

    origin = producer(origin, current)
    record = check_capture(root, checkout, source, current, extracted=False)
    imported = verify_import(root, record, origin)
    if inventory(root / DIST) != json.loads((root / "build/frontend.json").read_text())["files"]:
        raise ValueError("案内検査で配布原本が変化しました。")
    receipt = json.loads((directory / RUN_RECEIPT.name).read_text())
    trace = json.loads((directory / TRACE_REPORT.name).read_text())
    guide_reports(root, receipt, trace, source, checkout, stages=GUIDE_STAGES)
    http = (directory / HTTP_LOG.name).read_text()
    validate_http(http)
    ranges = json.loads((directory / RANGE_REPORT.name).read_text())
    check_part(ranges, source, checkout, current, (directory / RUN_RECEIPT.name).read_bytes(), "guides")
    write_new(
        root / GUIDES, {"imported": imported, "receipt": receipt, "trace": trace, "http": http, "ranges": ranges}
    )


def validate_http(rows):
    if (
        not rows.endswith("\n")
        or not rows.splitlines()
        or any(not isinstance(row, list) or len(row) not in (5, 7) for row in map(json.loads, rows.splitlines()))
    ):
        raise ValueError("案内の実HTTP観測が不足または不正です。")


def read_guides(directory, record, origin, guide_origin, source, current):
    guide_origin = producer(guide_origin, current)
    if origin["artifact"] == guide_origin["artifact"] or origin["digest"].removeprefix("sha256:") == guide_origin[
        "digest"
    ].removeprefix("sha256:"):
        raise ValueError("案内と通常撮影の成果物が重複しています。")
    if directory.is_symlink() or {p.name for p in directory.iterdir()} != {GUIDES.name}:
        raise ValueError("案内の成果物に欠落・余剰があります。")
    path = directory / GUIDES
    if path.is_symlink() or not path.is_file():
        raise ValueError("案内の成果物は実ファイルが必要です。")
    data = json.loads(path.read_text())
    if (
        set(data) != {"imported", "receipt", "trace", "http", "ranges"}
        or data["imported"] != import_record(record, origin)
        or data["imported"]["source"] != source
        or hashlib.sha256(encoded(data)).hexdigest() != digest(path)
    ):
        raise ValueError("案内と通常撮影の版・生成元・原本が異なります。")
    return {"producer": guide_origin, "data": data, "sha256": digest(path)}


def combine_reports(root, checkout, source, record, guide, *, check):
    from packages.tools.ci.browser_runs import CAPTURE_STAGES, COMMANDS, GUIDE_STAGES, RUN_RECEIPT
    from packages.tools.ci.browser_trace import REPORT as TRACE_REPORT
    from packages.tools.ci.guide_stage_ranges import REPORT as RANGE_REPORT
    from packages.tools.ci.guide_stage_ranges import join_parts, part_report, plan

    receipt = json.loads((root / RUN_RECEIPT).read_text())
    trace = json.loads((root / TRACE_REPORT).read_text())
    data = guide["data"]
    validate_http(data["http"])
    http = (root / HTTP_LOG).read_bytes()
    suffix = data["http"].encode()
    if check and not http.endswith(suffix):
        raise ValueError("案内のHTTP観測が結合版と異なります。")
    primary_http = http[: -len(suffix)] if check else http
    extra, extra_trace = data["receipt"], data["trace"]
    guide_reports(root, extra, extra_trace, source, checkout, stages=GUIDE_STAGES)
    if check:
        # 最終結合版から元の四工程を復元し、最初のproducerが封印したbyte hashで照合。
        primary = receipt | {"stages": [row for row in receipt["stages"] if row["id"] in CAPTURE_STAGES]}
        primary_trace = trace | {"stages": {stage: trace["stages"][stage] for stage in CAPTURE_STAGES}}
    else:
        primary, primary_trace = receipt, trace
    guide_reports(root, primary, primary_trace, source, checkout, stages=CAPTURE_STAGES)
    if (
        record["files"][RUN_RECEIPT.as_posix()] != hashlib.sha256(encoded(primary, sort=False)).hexdigest()
        or record["files"][TRACE_REPORT.as_posix()]
        != hashlib.sha256(encoded(primary_trace, ascii=True)).hexdigest()
        or record["files"][HTTP_LOG.as_posix()] != hashlib.sha256(primary_http).hexdigest()
        or primary_trace["inventory"] != extra_trace["inventory"]
    ):
        raise ValueError("通常撮影の実行・遷移記録が原本と異なります。")
    combined = primary | {"stages": primary["stages"] + extra["stages"]}
    combined_trace = primary_trace | {"stages": primary_trace["stages"] | extra_trace["stages"]}
    guide_reports(root, combined, combined_trace, source, checkout, stages=tuple(COMMANDS))
    ranges_path = root / RANGE_REPORT
    actual_ranges = json.loads(ranges_path.read_text())
    if check:
        primary_ranges = part_report(
            source,
            record["attempt"],
            plan(checkout),
            {stage: actual_ranges["stage_samples"][stage] for stage in CAPTURE_STAGES},
            "capture",
            encoded(primary, sort=False),
        )
    else:
        primary_ranges = actual_ranges
    if record["files"][RANGE_REPORT.as_posix()] != hashlib.sha256(encoded(primary_ranges)).hexdigest():
        raise ValueError("通常撮影の案内観測点記録が原本と異なります。")
    full_ranges = join_parts(
        primary_ranges,
        data["ranges"],
        source,
        checkout,
        record["attempt"],
        encoded(primary, sort=False),
        encoded(extra, sort=False),
        encoded(combined, sort=False),
    )
    if check:
        if receipt != combined or trace != combined_trace or actual_ranges != full_ranges:
            raise ValueError("全ブラウザー工程の結合が異なります。")
    else:
        (root / RUN_RECEIPT).write_bytes(encoded(combined, sort=False))
        (root / TRACE_REPORT).write_bytes(encoded(combined_trace, ascii=True))
        (root / HTTP_LOG).write_bytes(primary_http + suffix)
        ranges_path.write_bytes(encoded(full_ranges))
    return {RUN_RECEIPT.as_posix(), TRACE_REPORT.as_posix(), HTTP_LOG.as_posix(), RANGE_REPORT.as_posix()}


def privacy_inventory(record):
    return {
        "positive_control": record["files"][CONTROL],
        "images": {
            name: value
            for name, value in record["files"].items()
            if name.endswith(".png") and any(name.startswith(folder + "/") for folder in IMAGE_DIRS)
        },
    }


def verify(root, checkout, source, origin, current, guides, guide_origin):
    origin = producer(origin, current)
    record = check_capture(root, checkout, source, current, extracted=False)
    imported = verify_import(root, record, origin)
    guide = read_guides(guides, record, origin, guide_origin, source, current)
    expected = json.loads((root / "build/frontend.json").read_text())["files"]
    base = product_files(expected)
    if inventory(root / DIST) != base:
        raise ValueError("通常製品の合成後の資材が撮影元と異なります。")
    # 全掲載画像を実OCR。陽性対照も各既存範囲で同じく検査する。
    for folder in IMAGE_DIRS:
        verify_privacy(root / folder, root / CONTROL)
    if check_capture(root, checkout, source, current, extracted=False) != record:
        raise ValueError("通常撮影のOCR後の原本が異なります。")
    # 独立ブラウザー計測は従来どおり派生を含む実配布で実施する。
    for name in sorted(expected.keys() - base.keys()):
        target = root / DIST / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with (root / SITE / name).open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)
    if inventory(root / DIST) != expected:
        raise ValueError("独立ブラウザー計測の配布資材が撮影元と異なります。")
    combine_reports(root, checkout, source, record, guide, check=False)
    write_new(
        root / PROOF,
        {
            "capture": record,
            "producer": origin,
            "privacy": privacy_inventory(record),
            "imported": imported,
            "guides": guide,
        },
    )


def check_proof(root, checkout, source, current):
    if (root / PROOF).is_symlink():
        raise ValueError("通常撮影の結合証跡をリンクから取得しません。")
    proof = json.loads((root / PROOF).read_text())
    record = proof["capture"]
    origin = producer(proof["producer"], current)
    guide = proof["guides"]
    guide_origin = producer(guide["producer"], current)
    if (
        set(guide) != {"producer", "data", "sha256"}
        or guide["producer"] != guide_origin
        or guide_origin["artifact"] == origin["artifact"]
        or guide_origin["digest"].removeprefix("sha256:") == origin["digest"].removeprefix("sha256:")
        or set(guide["data"]) != {"imported", "receipt", "trace", "http", "ranges"}
        or guide["data"]["imported"] != import_record(record, origin)
        or guide["sha256"] != hashlib.sha256(encoded(guide["data"])).hexdigest()
    ):
        raise ValueError("案内の結合証跡が異なります。")
    replaced = combine_reports(root, checkout, source, record, guide, check=True)
    observed = dict(record["files"])
    sample_hash = observed.pop(CONTROL)
    if (
        set(proof) != {"capture", "producer", "privacy", "imported", "guides"}
        or proof["imported"] != import_record(record, origin)
        or proof["producer"] != origin
        or set(record) != {"source", "attempt", "files"}
        or record["source"] != source
        or record["attempt"] != current
        or not re.fullmatch(r"[a-f0-9]{64}", sample_hash)
        or observed.keys() != capture_files(root, checkout, control=False)
        or {name: value for name, value in observed.items() if name not in replaced}
        != file_hashes(root, observed.keys() - replaced)
        or proof["privacy"] != privacy_inventory(record)
        or not proof["privacy"]["images"]
    ):
        raise ValueError("通常撮影と全画像OCRの結合証跡が異なります。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", choices=("seal", "import", "verify", "guide-input", "seal-guides", "native-input")
    )
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    checkout, source, current = Path.cwd(), identity(), attempt()
    if args.action in {"seal", "import", "guide-input", "native-input"}:
        from packages.tools.ci.portal_shards import check_capture as check_shards

        check_shards(args.root, checkout, source, current)
    if args.action == "seal":
        seal(args.root, checkout, source, current)
    else:
        origin = json.loads(os.environ["CAPTURE_PRODUCER"])
        if args.action == "native-input":
            producer(origin, current)
            check_capture(args.root, checkout, source, current, extracted=True)
            shutil.copytree(args.root / SITE, checkout / DIST)
        elif args.action == "import":
            import_capture(args.root, checkout, source, origin, current)
        elif args.action == "guide-input":
            guide_input(args.root, checkout, source, origin, current)
        elif args.action == "seal-guides":
            seal_guides(checkout, checkout, source, origin, current, args.root)
        else:
            guide_origin = json.loads(os.environ["GUIDES_PRODUCER"])
            verify(checkout, checkout, source, origin, current, args.root, guide_origin)


if __name__ == "__main__":
    main()
