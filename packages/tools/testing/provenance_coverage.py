"""別プロセスを含む配布・公開証跡の照合処理を、対象ファイルだけで判定する。"""

import hashlib
import json
import sys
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


def main():
    source = identity()
    raw, out = map(Path, sys.argv[1:])
    checkout = Path.cwd()
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    result = evaluate(json.loads(raw.read_text()), limits, checkout)
    out.write_text(
        json.dumps(
            {
                "source": source,
                "file": TARGET,
                "source_sha256": hashlib.sha256((checkout / TARGET).read_bytes()).hexdigest(),
                "raw_sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
                "coverage": result,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print("### 配布・公開証跡の照合（別プロセスを含む）")
    for label, kind in (("C0（行）", "line"), ("C1（分岐）", "branch")):
        row = result[kind]
        print(f"- {label} {row['covered']}/{row['total']}、下限 {row['minimum_percent']}％")


if __name__ == "__main__":
    main()
