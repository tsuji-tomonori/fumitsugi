"""全条件の計画件数と実行件数を照合し、未実行を成功に含めない。"""

import ast
import json
import os
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.ci.provenance import identity
from packages.tools.testing.evidence import item_name


def direct_assertions(node):
    pending = list(node.body)
    while pending:
        child = pending.pop()
        if isinstance(child, ast.Assert):
            yield child.lineno
        elif not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            pending.extend(ast.iter_child_nodes(child))


def assertion_inventory(key, sources):
    file, name = key.split("::", 1)
    path = Path(file)
    if path.is_absolute() or ".." in path.parts or path.suffix != ".py":
        raise ValueError(f"検査式の参照元が不正です: {key}")
    if path not in sources:
        sources[path] = {
            node.name: list(direct_assertions(node))
            for node in ast.parse(path.read_text(encoding="utf-8")).body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_")
        }
    if name not in sources[path]:
        raise ValueError(f"検査式の参照元がありません: {key}")
    points = sources[path][name]
    if len(points) != len(set(points)):
        raise ValueError(f"一行に複数の検査式があります: {key}")
    return set(points)


def summarize(records, plan, junit):
    observed = {}
    assertions = defaultdict(set)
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
        if observed[key] == "合格":
            assertions[key].update(
                int(prop.attrib["value"]) for prop in case.findall('./properties/property[@name="assertion_line"]')
            )
    result = {}
    sources = {}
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
            checks = []
            for key in sorted({n.partition("[")[0] for n in nodes}):
                expected = assertion_inventory(key, sources)
                ran = set().union(*(assertions[n] for n in nodes if n.partition("[")[0] == key))
                if ran - expected:
                    raise ValueError(f"検査元と実行行が一致しません: {key} {sorted(ran - expected)}")
                checks.append({"test": key, "expected": sorted(expected), "missing": sorted(expected - ran)})
            if status == "合格" and any(check["missing"] for check in checks):
                status = "検査式未実行"
            result[cid] = {
                "objective": goal,
                "status": status,
                "test": test,
                "cases": [
                    {"node": n, "result": observed.get(n, "未実行"), "item": "items/" + item_name(n)}
                    for n in nodes
                ],
                "assertions": checks,
            }
    return result


if __name__ == "__main__":
    from packages.tools.ci.objectives import catalog

    out = Path("build/evidence")
    values = summarize(catalog(), json.loads((out / "test-plan.json").read_text()), out / "tests.xml")
    report = {"source": identity(), "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]), "conditions": values}
    (out / "condition-results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    for cid, row in values.items():
        for check in row["assertions"]:
            if check["missing"]:
                print(f"{cid} {check['test']}: 検査式未実行 {check['missing']}")
    if any(row["status"] not in {"合格", "対象外"} for row in values.values()):
        raise SystemExit("受入条件に未達があります。")
