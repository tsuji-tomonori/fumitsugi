"""同じ実行で得た条件別の実測と網羅率を必須判定に結び付ける。"""

import json
import os
import sys
import tomllib
from collections import Counter
from pathlib import Path

from packages.tools.ci.provenance import identity, manifest
from packages.tools.testing.condition_results import summarize
from packages.tools.testing.coverage_gate import (
    branchless_receipts,
    branchless_unit_files,
    coverage_inventory,
    independent_unit_files,
    verify_measurements,
)


def verdict(root, source, records, limits):
    manifest("acceptance", root, source, check=True)
    evidence = root / "evidence"
    report = json.loads((evidence / "condition-results.json").read_text())
    plan = json.loads((evidence / "test-plan.json").read_text())
    if not plan or len(plan) != len(set(plan)):
        raise ValueError("全件の実行計画が必要です。")
    conditions = summarize(records, plan, evidence / "tests.xml")
    if report["source"] != source or report["conditions"] != conditions:
        raise ValueError("実行元または条件別の実測が一致しません。")
    cases = [case["node"] for row in conditions.values() for case in row["cases"]]
    if sorted(cases) != sorted(plan):
        raise ValueError("条件に対応しない実行ケースがあります。")
    totals = Counter(row["status"] for row in conditions.values())
    coverage = {}
    branchless_proofs = {}
    for filename in ("coverage.json", "unit-coverage.json"):
        data = json.loads((root / filename).read_text())
        try:
            is_unit = filename == "unit-coverage.json"
            branchless = branchless_unit_files() if is_unit else {}
            coverage[filename] = verify_measurements(
                data,
                limits,
                coverage_inventory(is_unit),
                independent=independent_unit_files() if is_unit else (),
                branchless=branchless,
                is_unit=is_unit,
            )
            if is_unit:
                branchless_proofs = branchless_receipts(data, branchless)
        except ValueError as exc:
            raise ValueError(f"{filename}: {exc}") from exc
    if totals.keys() - {"合格", "対象外"}:
        raise ValueError(f"受入条件の未達: {dict(totals)}")
    return {
        "実行元": source,
        "受入条件": dict(totals),
        "実行件数": len(plan),
        "網羅率の通過数と総数": coverage,
        "独立単体の分岐なし検証": branchless_proofs,
    }


if __name__ == "__main__":
    root = Path(sys.argv[1])
    from packages.tools.ci.registry import catalog

    records = catalog()
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    output = verdict(root, identity(), records, limits)
    output["試行"] = int(os.environ["GITHUB_RUN_ATTEMPT"])
    output["配備後確認"] = "未実行（統合SHAのDeploy to AWSで判定）"
    print(json.dumps(output, ensure_ascii=False, indent=2))
