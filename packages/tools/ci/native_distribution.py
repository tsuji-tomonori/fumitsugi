"""通常配布と隔離ブラウザーを別runnerから、完全な配布証跡へ結合する。"""

import argparse
import json
import os
import re
import shutil
from pathlib import Path

from packages.tools.build_frontend import DIST, inventory
from packages.tools.ci.guide_images import FILES as GUIDE_IMAGES
from packages.tools.ci.guide_pages import PAGES
from packages.tools.ci.native_guide_index import DIRECTORY as GUIDES
from packages.tools.ci.native_print_evidence import DIRECTORY as PRINTS
from packages.tools.ci.native_spreadsheet_browser import REPORT as NATIVE_REPORT
from packages.tools.ci.native_spreadsheet_browser import check_report

CORE = "distribution-core"
NATIVE = "native-browser"
INPUTS = Path("build/evidence/native-browser-inputs.json")
PRODUCERS = Path("build/evidence/distribution-producers.json")
DERIVED = {
    "release.json",
    *(f"guide-images/{name}" for name in GUIDE_IMAGES),
    *(f"guide-pages/{name}.html" for name in PAGES),
}


def product_files(files):
    """通常配布に追加した固定の案内画像・操作例とrelease marker以外は一切省かない。"""
    if DERIVED != {
        key for key in files if key == "release.json" or key.startswith(("guide-images/", "guide-pages/"))
    }:
        raise ValueError("通常配布の派生画像または版標識が不足・余剰です。")
    result = {key: value for key, value in files.items() if key not in DERIVED}
    if not result:
        raise ValueError("通常配布の製品資材が空です。")
    return result


def attempt():
    result = int(os.environ["GITHUB_RUN_ATTEMPT"])
    if result < 1:
        raise ValueError("配布の実行試行が不正です。")
    return result


def input_inventory(root, source, *, stamp=False):
    if stamp:
        actual = inventory(root / DIST)
        if set(actual) & DERIVED or any(key.startswith(("guide-images/", "guide-pages/")) for key in actual):
            raise ValueError("隔離配布に通常側の派生資材が混入しています。")
        path = root / INPUTS
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as handle:
            json.dump({"source": source, "attempt": attempt(), "files": actual}, handle, ensure_ascii=False)
    data = json.loads((root / INPUTS).read_text(encoding="utf-8"))
    if (
        set(data) != {"source", "attempt", "files"}
        or data["source"] != source
        or type(data["attempt"]) is not int
        or data["attempt"] < 1
        or not data["files"]
        or any(not re.fullmatch(r"[a-f0-9]{64}", value) for value in data["files"].values())
        or any(
            Path(name).is_absolute()
            or ".." in Path(name).parts
            or name in DERIVED
            or name.startswith(("guide-images/", "guide-pages/"))
            for name in data["files"]
        )
    ):
        raise ValueError("隔離配布の版・製品資材一覧が不一致です。")
    if stamp and (data["attempt"] != attempt() or data["files"] != actual):
        raise ValueError("隔離配布の実資材が不一致です。")
    return data


def producer(out, expected):
    """別のrunner・成果物でも、同じ現在試行のID/digestを正確に記録する。"""
    if (
        set(out) != {"artifact", "digest", "attempt"}
        or not re.fullmatch(r"[1-9][0-9]*", str(out["artifact"]))
        or not re.fullmatch(r"(?:sha256:)?[a-f0-9]{64}", out["digest"])
        or str(out["attempt"]) != str(expected)
    ):
        raise ValueError("配布生成元の成果物ID・digest・試行が不正です。")
    return {"artifact": str(out["artifact"]), "digest": out["digest"], "attempt": expected}


def distinct_capture(root, core, native, current):
    from packages.tools.ci.core_capture import PROOF

    proof = json.loads((root / PROOF).read_text())
    capture = producer(proof["producer"], current)
    guides = producer(proof["guides"]["producer"], current)
    identities = (capture, guides, core, native)
    if len({item["artifact"] for item in identities}) != len(identities) or len(
        {item["digest"].removeprefix("sha256:") for item in identities}
    ) != len(identities):
        raise ValueError("通常撮影・通常配布・隔離配布の成果物が重複しています。")


def native_assets(root, source, checkout, *, stamp=False):
    data = input_inventory(root, source, stamp=stamp)
    if inventory(root / DIST) != data["files"]:
        raise ValueError("隔離配布の実資材全量が不一致です。")
    check_report(
        json.loads((root / NATIVE_REPORT).read_text()),
        source,
        data["files"],
        checkout,
        guide_directory=root / GUIDES,
        print_directory=root / PRINTS,
    )
    return data


def combined_record(root, source, checkout, *, expected_attempt=None, expected_producers=None):
    """結合後の二つの正本manifestと、製品asset全量を毎回照合する。"""
    from packages.tools.ci.provenance import digest, manifest

    record = json.loads((root / PRODUCERS).read_text(encoding="utf-8"))
    if (
        set(record) != {"source", "attempt", "core", "native", "manifests"}
        or record["source"] != source
        or type(record["attempt"]) is not int
        or record["attempt"] < 1
        or expected_attempt is not None
        and record["attempt"] != expected_attempt
    ):
        raise ValueError("配布結合の版・実行・試行が不一致です。")
    current = record["attempt"]
    core, native = (producer(record[key], current) for key in ("core", "native"))
    if core["artifact"] == native["artifact"] or record["core"] != core or record["native"] != native:
        raise ValueError("配布生成元が重複しています。")
    if expected_producers is not None and (core, native) != expected_producers:
        raise ValueError("配布生成元の成果物が不一致です。")
    distinct_capture(root, core, native, current)
    paths = {name: root / f"{name}.json" for name in (CORE, NATIVE)}
    if record["manifests"] != {name: digest(path) for name, path in paths.items()}:
        raise ValueError("配布結合の正本manifestが不一致です。")
    for name in paths:
        if json.loads(paths[name].read_text())["attempt"] != current:
            raise ValueError("配布生成元の過去試行を採用できません。")
        manifest(name, root, source, check=True, checkout=checkout)
    native_input = input_inventory(root, source)
    full = json.loads((root / "build/frontend.json").read_text())["files"]
    if native_input["attempt"] != current or native_input["files"] != product_files(full):
        raise ValueError("通常配布と隔離実画面の製品資材全量が不一致です。")
    return record


def assemble(core_root, native_root, output, source, checkout, core_out, native_out, current):
    from packages.tools.ci.provenance import digest, manifest

    core, native = producer(core_out, current), producer(native_out, current)
    if core["artifact"] == native["artifact"]:
        raise ValueError("配布生成元が重複しています。")
    roots = [p.resolve() for p in (core_root, native_root, output, checkout)]
    if len(set(roots)) != len(roots) or any(a.is_relative_to(b) for a in roots for b in roots if a != b):
        raise ValueError("配布結合の展開元・出力先を分離してください。")
    if output.exists():
        raise ValueError("既存の配布結合先を上書きしません。")
    prepared = {}
    for name, root in ((CORE, core_root), (NATIVE, native_root)):
        indexed = manifest(name, root, source, check=True, checkout=checkout)
        if json.loads((root / f"{name}.json").read_text())["attempt"] != current:
            raise ValueError("配布生成元の過去試行を採用できません。")
        for item in (*indexed, f"{name}.json"):
            if item in prepared:
                raise ValueError("配布生成元に重複ファイルがあります。")
            prepared[item] = root / item
    distinct_capture(core_root, core, native, current)
    full = json.loads((core_root / "build/frontend.json").read_text())["files"]
    data = input_inventory(native_root, source)
    if data["attempt"] != current or data["files"] != product_files(full):
        raise ValueError("通常配布と隔離実画面の製品資材全量が不一致です。")
    output.mkdir()
    for item, path in prepared.items():
        target = output / item
        target.parent.mkdir(parents=True, exist_ok=True)
        with path.open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)
    record = {
        "source": source,
        "attempt": current,
        "core": core,
        "native": native,
        "manifests": {name: digest(output / f"{name}.json") for name in (CORE, NATIVE)},
    }
    (output / PRODUCERS).write_text(json.dumps(record, sort_keys=True, ensure_ascii=False, indent=2) + "\n")
    combined_record(output, source, checkout, expected_attempt=current, expected_producers=(core, native))
    manifest("distribution", output, source, checkout=checkout)


def main():
    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("native", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    assemble(
        args.core,
        args.native,
        args.output,
        identity(),
        Path.cwd(),
        json.loads(os.environ["CORE_PRODUCER"]),
        json.loads(os.environ["NATIVE_BROWSER_PRODUCER"]),
        attempt(),
    )


if __name__ == "__main__":
    main()
