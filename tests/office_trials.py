"""Windows の Excel と Word で合成検体を編集し、識別子と検査値だけを書き出す。"""

import argparse
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from packages.tools.ci.office_report import SUBSCRIPTIONS, TRIALS, inputs, probes
from tests import office_desktop as desktop
from tests import office_journeys as journeys
from tests import office_oracle as oracle
from tests.office_examples import CASES, OPERATORS, calculator, equivalent, evaluate

SDK = "DocumentFormat.OpenXml.dll"
VALIDATOR = "379dfb830452b1b7476f1cd3f21423d9f99cf0c84bbf70b1611ba5e53d320f4b"


def identifiers(folder, names):
    return {name: oracle.fingerprint((folder / name).read_bytes()) for name in names}


def native_path(folder):
    source = desktop.source(folder)
    assert source["initial"] == [6500, 3500, 6500] and source["changes"] == [2, 1, 1, 1]
    assert source["pages"] == 4
    report = {"source": source}
    with journeys.isolated() as client:
        writers = {}
        generated = []
        for fmt in ("xlsx", "docx"):
            writer = journeys.Client(client, approval=True)
            writers[fmt] = writer
            data = (folder / ("source." + fmt)).read_bytes()
            same, edition, details = journeys.prepare(writer, data, fmt)
            (folder / ("unchanged." + fmt)).write_bytes(same)
            (folder / ("edited." + fmt)).write_bytes(edition)
            generated.extend(["unchanged." + fmt, "edited." + fmt])
            report[fmt] = details
            if fmt == "docx":
                details["before"] = journeys.verify_word(edition, added=False)
        report["unmodified"] = desktop.desktop(
            folder,
            "office_review.ps1",
            ["Test-UneditedWorkbook", "Test-UneditedPolicy"],
            [n for n in generated if n.startswith("unchanged.")],
            [],
        )
        assert report["unmodified"]["originalBook"] == [6500, 1, 1] and report["unmodified"]["originalPolicy"] == [
            4,
            2,
            1,
        ]
        review = desktop.desktop(
            folder,
            "office_review.ps1",
            ["Test-TravelWorkbook", "Test-TravelPolicy"],
            [n for n in generated if n.startswith("edited.")],
            ["returned.xlsx", "returned.docx"],
        )
        report["review"] = review
        assert review["beforeRefresh"] == [7000, 7000] and review["afterRefresh"] == [7000, 4000, 7000, 7000]
        assert review["chart"] == [4000, 3000] and review["restored"] == [6500, 6500, 3500]
        assert review["wordAccepted"] and review["wordUpdated"] and review["finalPages"] == 4
        for fmt, writer in writers.items():
            report[fmt]["reimport"] = journeys.returned(writer, (folder / ("returned." + fmt)).read_bytes(), fmt)
    report["created"] = desktop.reverse(folder)
    report["reverse"] = journeys.verify_reverse(
        (folder / "reverse.xlsx").read_bytes(), (folder / "reverse.docx").read_bytes()
    )
    names = [
        stem + "." + fmt
        for fmt in ("xlsx", "docx")
        for stem in ("source", "unchanged", "edited", "returned", "created", "reverse")
    ]
    report["files"] = identifiers(folder, names)
    report["sdk"] = desktop.desktop(folder, "office_validate.ps1", [], names, [])
    return report


def formulas(folder):
    results = desktop.calculations(folder)
    results["files"] = identifiers(folder, ["formulas.xlsx"])
    calc = calculator()
    assert results["formulaRows"] == len(CASES)
    results["operators"] = len(OPERATORS)
    results["expressions"] = list(CASES)
    results["matched"] = []
    results["different"] = []
    for i, (formula, value) in enumerate(zip(CASES, results["results"], strict=True), 1):
        actual = evaluate(calc, formula)
        if equivalent(value, actual):
            results["matched"].append(i)
        else:
            results["different"].append({"index": i, "formula": formula, "excel": value, "app": actual})
    return results


def run(folder, suite):
    if suite == "browser":
        from tests.office_browser_trials import browser

        return browser(folder)
    if suite == "journeys":
        return native_path(folder)
    if suite == "formulas":
        return formulas(folder)
    from tests.office_feature_trials import run_feature

    return run_feature(folder, suite)


def target_build(record):
    if record["kind"] != "実機" or record["system"] != "Windows":
        raise ValueError("Windowsの実機で取得した記録を指定してください。")
    rows = list(probes(record))
    if len(rows) != TRIALS[record["suite"]]:
        raise ValueError("対象版の検査に不足があります。")
    for machine, row in rows:
        app = "Word" if row.get("format") in {"docx", "dotx"} else "Excel"
        if (
            machine["product"] not in SUBSCRIPTIONS
            or machine["language"].lower() != "ja-jp"
            or machine[app]["language"] != 1041
        ):
            raise ValueError("日本語版 Microsoft 365 の実測だけを対象版に追加できます。")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    cli.add_argument("--sdk", type=Path, required=True)
    cli.add_argument("--suites", nargs="+", choices=tuple(TRIALS))
    cli.add_argument("--microsoft365", action="store_true", help="対象版の実測を専用のサブディレクトリに保存する")
    args = cli.parse_args()
    if not __debug__ or oracle.fingerprint(args.sdk.read_bytes()) != VALIDATOR:
        raise ValueError("通常の Python と検査用の Open XML SDK 2.20.0 を使ってください。")
    destination = args.directory / "microsoft365" if args.microsoft365 else args.directory
    destination.mkdir(parents=True, exist_ok=True)
    for suite in args.suites or [s for s in TRIALS if args.microsoft365 or s != "browser"]:
        print("開始", suite, flush=True)
        snapshot = inputs(suite)
        with TemporaryDirectory(dir=destination) as name:
            folder = Path(name)
            shutil.copyfile(args.sdk, folder / SDK)
            evidence = run(folder, suite)
            if snapshot != inputs(suite):
                raise ValueError("検証中に実装が変わったため、対象の検体を再実行してください。")
            result = {
                "kind": "実機",
                "system": "Windows",
                "code": snapshot,
                "suite": suite,
                "observations": evidence,
            }
            if args.microsoft365:
                target_build(result)
            dest = destination / (suite + ".json")
            dest.write_text(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
            print("記録", dest, flush=True)


if __name__ == "__main__":
    main()
