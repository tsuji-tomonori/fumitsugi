"""同じモデル・不変条件・試行数を維持し、各モデルを独立に実行する。"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def commands(model):
    return [
        ["test", str(model)],
        ["run", str(model), "--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"],
    ]


def verify_shards(expected, results):
    paths = [row["model"] for row in results]
    if not expected or sorted(paths) != sorted(map(str, expected)):
        raise ValueError("必須のモデル検査に欠落または重複があります。")
    for row in results:
        if row["commands"] != commands(row["model"]) or row["exit_codes"] != [0, 0]:
            raise ValueError(f"モデル検査が完走していません。{row['model']}")


def passing_tests(output):
    return re.findall(r"^\s*ok ([A-Za-z_][A-Za-z0-9_]*) passed [1-9][0-9]* test\(s\)\s*$", output, re.MULTILINE)


def storage_bindings(report, expected_sha):
    """CRUD台帳が参照する形式検査の実行・名前・版を照合し、未登録範囲を区別する。"""
    from packages.tools.testing.storage_inventory import FORMAL_SCOPE, FORMAL_UNREGISTERED, formal_references

    if not re.fullmatch("[a-f0-9]{40}", expected_sha) or report["sha"] != expected_sha:
        raise ValueError("保存先と形式検査のSHAが一致しません。")
    verify_shards(sorted(Path("tests/formal").glob("*.qnt")), report["shards"])
    measured = {row["model"]: row for row in report["shards"]}
    bindings = {}
    formal = formal_references()
    for kind, (model, invariant, test, path, function) in formal.items():
        row = measured.get("tests/formal/" + model, {})
        successful = row.get("passed_tests", [])
        if (
            successful.count(test) != 1
            or len(set(successful)) != len(successful)
            or "--invariant=" + invariant not in row.get("commands", [[], []])[1]
        ):
            raise ValueError(f"保存先が参照する形式検査の実行が欠落しています。{kind}: {model}/{test}")
        bindings[kind] = {
            "model": model,
            "invariant": invariant,
            "passed_test": test,
            "implementation_test": path + "::" + function,
            "scope": FORMAL_SCOPE[kind],
        }
    return {
        "verified": bindings,
        "unregistered": sorted(FORMAL_UNREGISTERED),
        "unregistered_reasons": FORMAL_UNREGISTERED,
    }


def implementation_nodes():
    from packages.tools.testing.storage_inventory import formal_references

    return sorted({path + "::" + function for _, _, _, path, function in formal_references().values()})


def implementation_bindings(junit, sha, expected_sha):
    from packages.tools.testing.condition_results import summarize

    if not re.fullmatch("[a-f0-9]{40}", expected_sha) or sha != expected_sha:
        raise ValueError("保存先の実装検査SHAが一致しません。")
    plan = implementation_nodes()
    # Reuse the acceptance assertion-line inventory, including expected_error receipts.
    conditions = {node: node.split("::")[1] for node in plan}
    results = summarize({"storage": {"conditions": conditions}}, plan, junit)
    if set(results) != set(plan) or any(
        row["status"] != "合格"
        or row["cases"][0]["node"] != node
        or not row["assertions"]
        or not any(check["expected"] for check in row["assertions"])
        for node, row in results.items()
    ):
        raise ValueError("保存先の実装検査・検査式の実行が欠落しています。")
    return {"sha": sha, "junit_sha256": hashlib.sha256(junit.read_bytes()).hexdigest(), "tests": results}


def run_implementation():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    expected = os.environ.get("VERIFIED_COMMIT") or sha
    if sha != expected or not re.fullmatch("[a-f0-9]{40}", expected):
        raise ValueError("保存先の実装検査SHAが一致しません。")
    junit = Path("build/model-storage.xml")
    junit.parent.mkdir(exist_ok=True)
    junit.unlink(missing_ok=True)
    subprocess.run(
        [sys.executable, "-m", "pytest", "-q", f"--junitxml={junit}", *implementation_nodes()], check=True
    )
    if subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() != sha:
        raise ValueError("保存先の実装検査中にSHAが変化しました。")
    result = implementation_bindings(junit, sha, expected)
    Path("build/model-storage-binding.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return result


def run_all(models, binary, workers):
    start = time.perf_counter()

    def run(model):
        waited = time.perf_counter() - start
        args = commands(model)
        codes, passed = [], []
        for cmd in args:
            if cmd[0] == "test":
                completed = subprocess.run([binary, *cmd], check=False, capture_output=True, text=True)
                print(completed.stdout, end="")
                if completed.stderr:
                    print(completed.stderr, end="")
                passed = passing_tests(completed.stdout)
                code = completed.returncode
            else:
                code = subprocess.run([binary, *cmd], check=False).returncode
            codes.append(code)
            if code:
                break
        return {
            "model": str(model),
            "commands": args,
            "exit_codes": codes,
            "wait_seconds": round(waited, 3),
            "passed_tests": passed,
        }

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(run, models))
    verify_shards(models, results)
    report = {
        "sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "seconds": round(time.perf_counter() - start, 3),
        "shards": results,
    }
    report["storage"] = storage_bindings(report, os.environ.get("VERIFIED_COMMIT") or report["sha"])
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary", nargs="?")
    parser.add_argument("--implementation-only", action="store_true")
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if args.implementation_only:
        if args.binary or args.compare:
            parser.error("実装再生はモデル実行と分けて指定してください。")
        print(json.dumps(run_implementation(), ensure_ascii=False, indent=2))
        raise SystemExit(0)
    if not args.binary:
        parser.error("Quintの実行ファイルを指定してください。")
    models = sorted(Path("tests/formal").glob("*.qnt"))
    runs = {}
    if args.compare:
        runs["逐次"] = run_all(models, args.binary, 1)
    runs["並列"] = run_all(models, args.binary, 2)
    report = json.dumps(runs, ensure_ascii=False, indent=2)
    print(report)
    if target := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(target, "a", encoding="utf-8") as summary:
            summary.write("\n\n```json\n" + report + "\n```\n")
