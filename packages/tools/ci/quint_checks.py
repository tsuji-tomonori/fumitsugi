"""同じモデル・不変条件・試行数を維持し、各モデルを独立に実行する。"""

import argparse
import json
import os
import subprocess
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


def run_all(models, binary, workers):
    start = time.perf_counter()

    def run(model):
        waited = time.perf_counter() - start
        args = commands(model)
        codes = []
        for cmd in args:
            code = subprocess.run([binary, *cmd], check=False).returncode
            codes.append(code)
            if code:
                break
        return {"model": str(model), "commands": args, "exit_codes": codes, "wait_seconds": round(waited, 3)}

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(run, models))
    verify_shards(models, results)
    return {
        "sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "seconds": round(time.perf_counter() - start, 3),
        "shards": results,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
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
