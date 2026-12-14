"""別プロセスを含む配布・公開証跡の照合処理を、対象ファイルだけで判定する。"""

import argparse
import hashlib
import json
import os
import tomllib
from pathlib import Path

from packages.tools.ci.provenance import identity
from packages.tools.testing.coverage_gate import METRICS, inventory, verify_file_details

TARGET = "packages/tools/ci/provenance.py"


def evaluate(report, limits, checkout):
    """対象外の計測や分母の欠落では、行・分岐の必須下限を満たしたとみなさない。"""
    if report.get("meta", {}).get("branch_coverage") is not True:
        raise ValueError("配布・公開証跡の行と分岐の測定が必要です。")
    target = (checkout / TARGET).resolve()
    files = report.get("files", {})
    if len(files) != 1:
        raise ValueError("配布・公開証跡の測定ファイルが一意ではありません。")
    ((name, row),) = files.items()
    if (checkout / name).resolve() != target:
        raise ValueError("配布・公開証跡の照合ソースを測定していません。")
    inventory({TARGET: row}, {TARGET}, exact=True)
    verify_file_details(TARGET, row)
    counts = {}
    for kind, (covered, total) in METRICS.items():
        seen, size = row["summary"][covered], row["summary"][total]
        minimum = limits[kind]
        if not size or seen * 100 < minimum * size:
            raise ValueError(f"{TARGET} {kind}: {seen}/{size} が {minimum}％を下回っています。")
        counts[kind] = {"covered": seen, "total": size, "minimum_percent": minimum}
    return counts


def receipt(raw, source, attempt, checkout):
    """同じ検証元と計測の明細から保存用の結果を作る。"""
    if type(attempt) is not int or attempt < 1:
        raise ValueError("独立計測の試行番号が不正です。")
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    return {
        "source": source,
        "attempt": attempt,
        "file": TARGET,
        "source_sha256": hashlib.sha256((checkout / TARGET).read_bytes()).hexdigest(),
        "raw_sha256": hashlib.sha256(raw).hexdigest(),
        "coverage": evaluate(json.loads(raw), limits, checkout),
    }


def check_receipt(record, expected):
    """実際に再計算した判定・SHA・試行がそろわない記録を証跡にしない。"""
    if json.dumps(record, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError("独立計測の元データ・検証元・試行が記録と一致しません。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    run_attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    if args.check_attempt is not None and args.check_attempt > run_attempt:
        raise ValueError("独立計測の試行番号が不正です。")
    current = receipt(
        args.raw.read_bytes(),
        identity(),
        run_attempt if args.check_attempt is None else args.check_attempt,
        Path.cwd(),
    )
    if args.check_attempt is not None:
        check_receipt(json.loads(args.report.read_bytes()), current)
        print("独立計測の元データ・検証元・試行が記録と一致しました。")
        return
    args.report.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = current["coverage"]
    print("### 配布・公開証跡の照合（別プロセスを含む）")
    for label, kind in (("C0（行）", "line"), ("C1（分岐）", "branch")):
        row = result[kind]
        print(f"- {label} {row['covered']}/{row['total']}、下限 {row['minimum_percent']}％")


if __name__ == "__main__":
    main()
