"""通常ブラウザー生成元を封印し、同じ原本の画像検査と配布計測を別runnerで完結する。"""

import argparse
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
    from packages.tools.ci.browser_runs import PORTS, RUN_RECEIPT, check_receipt
    from packages.tools.ci.browser_trace import REPORT as TRACE_REPORT
    from packages.tools.ci.browser_trace import check_report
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
    check_receipt(json.loads((root / RUN_RECEIPT).read_text()), source)
    check_report(
        json.loads((root / TRACE_REPORT).read_text()), source, checkout, json.loads(frontend)["files"], PORTS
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


def import_capture(root, checkout, source, origin, current):
    producer(origin, current)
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


def privacy_inventory(record):
    return {
        "positive_control": record["files"][CONTROL],
        "images": {
            name: value
            for name, value in record["files"].items()
            if name.endswith(".png") and any(name.startswith(folder + "/") for folder in IMAGE_DIRS)
        },
    }


def verify(root, checkout, source, origin, current):
    origin = producer(origin, current)
    record = check_capture(root, checkout, source, current, extracted=False)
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
    write_new(root / PROOF, {"capture": record, "producer": origin, "privacy": privacy_inventory(record)})


def check_proof(root, checkout, source, current):
    if (root / PROOF).is_symlink():
        raise ValueError("通常撮影の結合証跡をリンクから取得しません。")
    proof = json.loads((root / PROOF).read_text())
    record = proof["capture"]
    origin = producer(proof["producer"], current)
    observed = dict(record["files"])
    sample_hash = observed.pop(CONTROL)
    if (
        set(proof) != {"capture", "producer", "privacy"}
        or proof["producer"] != origin
        or set(record) != {"source", "attempt", "files"}
        or record["source"] != source
        or record["attempt"] != current
        or not re.fullmatch(r"[a-f0-9]{64}", sample_hash)
        or observed != file_hashes(root, capture_files(root, checkout, control=False))
        or proof["privacy"] != privacy_inventory(record)
        or not proof["privacy"]["images"]
    ):
        raise ValueError("通常撮影と全画像OCRの結合証跡が異なります。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("seal", "import", "verify"))
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    checkout, source, current = Path.cwd(), identity(), attempt()
    if args.action == "seal":
        seal(args.root, checkout, source, current)
    else:
        origin = json.loads(os.environ["CAPTURE_PRODUCER"])
        if args.action == "import":
            import_capture(args.root, checkout, source, origin, current)
        else:
            verify(args.root, checkout, source, origin, current)


if __name__ == "__main__":
    main()
