"""全条件の計画件数と実行件数を照合し、未実行を成功に含めない。"""

import json
import os
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.ci.provenance import identity
from packages.tools.testing.evidence import item_name


def summarize(records, plan, junit):
    observed = {}
    for case in ElementTree.parse(junit).iter("testcase"):
        node = case.find('./properties/property[@name="nodeid"]')
        if node is None:
            if case.find("error") is not None:
                raise ValueError("テスト収集失敗")
            raise ValueError("テスト識別子がありません。")
        key = node.attrib["value"]
        if key in observed or key not in plan:
            raise ValueError(f"実行計画と不一致: {key}")
        observed[key] = (
            "不合格"
            if any(case.find(tag) is not None for tag in ("failure", "error"))
            else "未実行"
            if case.find("skipped") is not None
            else "合格"
        )
    result = {}
    for goal, record in records.items():
        for cid, test in record["conditions"].items():
            nodes = [n for n in plan if n.split("::")[-1].partition("[")[0] == test]
            states = {observed.get(n, "未実行") for n in nodes}
            if not test:
                status = "対象外"
            elif "不合格" in states:
                status = "不合格"
            elif states == {"合格"}:
                status = "合格"
            elif "合格" in states:
                status = "部分実行"
            else:
                status = "未実行"
            result[cid] = {
                "objective": goal,
                "status": status,
                "test": test,
                "cases": [
                    {"node": n, "result": observed.get(n, "未実行"), "item": "items/" + item_name(n)}
                    for n in nodes
                ],
            }
    return result


if __name__ == "__main__":
    from packages.tools.ci.objectives import catalog

    out = Path("build/evidence")
    values = summarize(catalog(), json.loads((out / "test-plan.json").read_text()), out / "tests.xml")
    report = {"source": identity(), "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]), "conditions": values}
    (out / "condition-results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    if any(row["status"] not in {"合格", "対象外"} for row in values.values()):
        raise SystemExit("受入条件に未達があります。")
