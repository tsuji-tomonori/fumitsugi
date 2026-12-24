"""Wasm純処理の独立実測を配布・正本・全fixtureと照合する。UI計測と混ぜない。"""

import argparse
import ast
import json
import re
import subprocess
import tomllib
from hashlib import sha256
from pathlib import Path

from packages.tools.build_frontend import SHARED_MODELS
from packages.tools.ci import native_spreadsheet_browser as native
from packages.tools.ci.native_distribution import CORE, producer
from packages.tools.ci.native_spreadsheet_coverage import core_inputs, verdict
from packages.tools.testing import frontend_pyodide_unit as runner
from packages.tools.testing.frontend_coverage_report import combine, verify_checkout

REPORT = Path("build/evidence/native-pyodide-unit.json")
TOOLS = {
    "packages/tools/testing/frontend_coverage_boot.py",
    "packages/tools/testing/frontend_pyodide_unit.py",
    "packages/tools/testing/frontend_pyodide_unit.cjs",
    "packages/tools/testing/frontend_browser_coverage.cjs",
}
WHEELS = {"sqlite3", "coverage"}
SCOPE = "Pyodide WASM standalone (Node host), not browser UI or CPython"


def committed(checkout, source, path):
    return subprocess.check_output(["git", "-C", str(checkout), "show", f"{source}:{path}"])


def fixture_plan(checkout, source):
    hashes, ids, negatives = {}, set(), set()
    for module in runner.MODULES:
        data = committed(checkout, source, "tests/" + module + ".py")
        hashes[module] = sha256(data).hexdigest()
        for node in ast.parse(data).body:
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith(("test_", "pyodide_")):
                continue
            name = module + "." + node.name
            if name in runner.EXCLUDED:
                continue
            ids.add(name)
            if any(
                isinstance(call, ast.Call)
                and (
                    isinstance(call.func, ast.Name)
                    and call.func.id == "expected_error"
                    or isinstance(call.func, ast.Attribute)
                    and call.func.attr == "raises"
                )
                for call in ast.walk(node)
            ):
                negatives.add(name)
    hashes.update({name: sha256(committed(checkout, source, name)).hexdigest() for name in runner.FIXTURE_ASSETS})
    return hashes, ids, negatives


def summarize(receipt, source, files, lock, checkout):
    """全配布の分母と純処理の独立指標、各fixtureの実行を分けて報告する。"""
    if (
        receipt.get("scope") != SCOPE
        or receipt.get("workflow") != "native-pure-unit"
        or receipt.get("sha") != source["sha"]
        or receipt.get("distribution") != native.fingerprint(files)
        or receipt.get("production_gate") != "not evaluated"
        or not re.fullmatch(r"not a browser; Node \d+\.\d+\.\d+", receipt.get("browser", ""))
        or receipt.get("runtime") != lock["info"]["python"]
        or receipt.get("coverage_version") != lock["packages"]["coverage"]["version"]
        or receipt.get("platform") != "emscripten"
        or receipt.get("trace_core") != "pytrace"
        or receipt.get("network_policy") != "fixed-local-only"
        or receipt.get("flow_trace") != {}
    ):
        raise ValueError("Wasm純処理の版・配布・実行環境が不一致。")
    hashes, ids, negatives = fixture_plan(checkout, source["sha"])
    observations = receipt["observations"]
    if (
        receipt["fixture_hashes"] != hashes
        or receipt["excluded_fixtures"] != runner.EXCLUDED
        or len(observations) != len(ids)
        or {row["id"] for row in observations} != ids
        or any(
            set(row) != {"id", "rejections", "status"}
            or row["status"] != "success"
            or type(row["rejections"]) is not list
            or any(not isinstance(error, str) or not error for error in row["rejections"])
            or row["id"] in negatives
            and not row["rejections"]
            for row in observations
        )
    ):
        raise ValueError("Wasm純処理のfixtureに欠落・失敗または期待例外未観測。")
    if receipt["tools"] != {
        path: sha256(committed(checkout, source["sha"], path)).hexdigest() for path in TOOLS
    } or receipt["wheels"] != {
        name: {"file": lock["packages"][name]["file_name"], "sha256": lock["packages"][name]["sha256"]}
        for name in WHEELS
    }:
        raise ValueError("Wasm純処理の計測器・固定wheelが不一致。")
    pure = sorted(runner.PURE)
    if (
        receipt["pure_sources"] != pure
        or receipt["measured"] != pure
        or not {model.name for model in SHARED_MODELS} <= set(pure)
        or any(files.get(name) != entry["sha256"] for name, entry in receipt["source_inventory"].items())
    ):
        raise ValueError("Wasm純処理の配布在庫、共有正本または実行分母が不一致。")
    # combineの共通の実行位置検査だけを使い、ブラウザーの指標へ流用しない。
    full = combine([receipt])
    verify_checkout(full, checkout=checkout)
    for name in runner.BRANCHLESS:
        runner.validate_branchless(committed(checkout, source["sha"], receipt["source_inventory"][name]["source"]))
        row = receipt["files"][name]
        if row["num_branches"] != 0 or row["covered_lines"] <= 0:
            raise ValueError("Wasm純処理の分岐なし正本の実行位置が不一致。")
    full["scope"] = SCOPE
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    counts = {metric: {"covered": 0, "total": 0} for metric in ("line", "branch")}
    details = {}
    for name in pure:
        values = full["files"][name]
        row = receipt["files"][name]
        details[name] = {
            "counts": values,
            "verdict": verdict({"totals": values}, limits),
            "missing_lines": row["missing_lines"],
            "missing_branches": row["missing_branches"],
            "excluded_lines": row["excluded_lines"],
        }
        for metric in counts:
            for key in counts[metric]:
                counts[metric][key] += values[metric][key]
    excluded = {
        name: "UI/役割/通信・通常アプリの処理。独立純処理では実行せず全配布の分母に残す。"
        for name in full["files"]
        if name not in pure
    }
    return {
        "scope": SCOPE,
        "full": full,
        "pure": {"totals": counts, "files": details, "verdict": verdict({"totals": counts}, limits)},
        "unexecuted_in_pure": excluded,
        "fixtures": len(ids),
        "expected_errors": sum(len(row["rejections"]) for row in observations),
    }


def sealed(receipt, source, checkout, distribution_root, distribution, attempt):
    files, _, lock, hashes = core_inputs(distribution_root, source)
    if json.loads((distribution_root / f"{CORE}.json").read_text())["attempt"] != attempt:
        raise ValueError("Wasm純処理の配布元の過去試行を採用できません。")
    summary = summarize(receipt, source, files, lock, checkout)
    return {
        "source": source,
        "attempt": attempt,
        "distribution_producer": producer(distribution, attempt),
        "inputs_sha256": hashes,
        "receipt": receipt,
        "report": summary,
    }


def check(record, source, checkout, distribution_root, distribution, attempt):
    expected = sealed(record["receipt"], source, checkout, distribution_root, distribution, attempt)
    if record != expected:
        raise ValueError("Wasm純処理の生成元・試行・元データが不一致。")
    return expected["report"]


def enforce(report):
    for metric, row in report["pure"]["verdict"].items():
        if row["status"] != "合格":
            raise ValueError(f"Wasm純処理の独立品質未達: {metric} {row['covered']}/{row['total']}")


def markdown(report):
    rows = [
        "同一配布Pyodide WASMをNodeで実行した独立純処理。ブラウザーUI、CPython単体とは合算しません。",
        f"fixture {report['fixtures']}件・期待例外 {report['expected_errors']}件。",
        "",
        "| 検査範囲 | C0 実行/総数 | C1 実行/総数 |",
        "| --- | ---: | ---: |",
    ]
    for label, counts in [
        ("純処理の独立分母", report["pure"]["totals"]),
        ("全配布の分母", report["full"]["totals"]),
    ]:
        line, branch = counts["line"], counts["branch"]
        rows.append(f"| {label} | {line['covered']}/{line['total']} | {branch['covered']}/{branch['total']} |")
    for name, row in report["pure"]["files"].items():
        line, branch = row["counts"]["line"], row["counts"]["branch"]
        rows.append(f"| `{name}` | {line['covered']}/{line['total']} | {branch['covered']}/{branch['total']} |")
    return rows + ["", "UI固有とパッケージ別の全実行率・個別分岐の未達は別掲し、純処理の合格に置き換えません。"]


def main():
    import os

    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--distribution", type=Path, required=True)
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--output", default=REPORT, type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    source = identity()
    current = int(os.environ["GITHUB_RUN_ATTEMPT"])
    distribution = json.loads(os.environ["DISTRIBUTION_PRODUCER"])
    if args.check_attempt is not None:
        if args.check_attempt != current:
            raise ValueError("Wasm純処理の試行が不一致。")
        record = json.loads(args.output.read_text())
        report = check(record, source, Path.cwd(), args.distribution, distribution, args.check_attempt)
    else:
        if not args.receipt:
            parser.error("独立Wasm実測のreceiptが必要です。")
        record = sealed(
            json.loads(args.receipt.read_text()), source, Path.cwd(), args.distribution, distribution, current
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(record, output, ensure_ascii=False, indent=2, sort_keys=True)
            output.write("\n")
        report = record["report"]
    print("\n".join(markdown(report)))
    enforce(report)


if __name__ == "__main__":
    main()
