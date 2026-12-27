"""全条件の計画件数と実行件数を照合し、未実行を成功に含めない。"""

import ast
import json
import os
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.ci.provenance import identity
from packages.tools.testing.evidence import item_name

CHECKS = {"assertions": "assertion_line", "expected_errors": "expected_error_line"}


def pytest_error_aliases(tree):
    modules, names = {"pytest"}, set()
    for item in ast.walk(tree):
        if isinstance(item, ast.Import):
            modules.update(alias.asname or alias.name for alias in item.names if alias.name == "pytest")
        elif isinstance(item, ast.ImportFrom) and item.module == "pytest":
            names.update(alias.asname or "raises" for alias in item.names if alias.name in {"raises", "*"})
    return modules, names


def direct_checks(node, aliases):
    pending = list(node.body)
    pytest_modules, raises_names = aliases
    expected_calls = set()
    parameters = (*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs)
    has_error_fixture = any(arg.arg == "expected_error" for arg in parameters)
    while pending:
        child = pending.pop()
        if isinstance(child, ast.Assert):
            yield "assertions", child.lineno
            pending.extend(ast.iter_child_nodes(child))
        elif not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if isinstance(child, ast.With):
                for item in child.items:
                    call = item.context_expr
                    if (
                        isinstance(call, ast.Call)
                        and isinstance(call.func, ast.Name)
                        and call.func.id == "expected_error"
                    ):
                        if not has_error_fixture:
                            raise ValueError(f"期待例外の観測fixtureがありません: {node.name}:{call.lineno}")
                        expected_calls.add(id(call))
                        yield "expected_errors", call.lineno
            if isinstance(child, ast.Call):
                func = child.func
                raw_raises = (
                    isinstance(func, ast.Attribute)
                    and func.attr == "raises"
                    and isinstance(func.value, ast.Name)
                    and func.value.id in pytest_modules
                    or isinstance(func, ast.Name)
                    and func.id in raises_names
                )
                if raw_raises or (
                    isinstance(func, ast.Name) and func.id == "expected_error" and id(child) not in expected_calls
                ):
                    raise ValueError(
                        f"期待例外の実観測にexpected_errorを使用してください: {node.name}:{child.lineno}"
                    )
            pending.extend(ast.iter_child_nodes(child))


def check_inventory(key, sources):
    file, name = key.split("::", 1)
    path = Path(file)
    if path.is_absolute() or ".." in path.parts or path.suffix != ".py":
        raise ValueError(f"検査式の参照元が不正です: {key}")
    if path not in sources:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        aliases = pytest_error_aliases(tree)
        sources[path] = {
            node.name: list(direct_checks(node, aliases))
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_")
        }
    if name not in sources[path]:
        raise ValueError(f"検査式の参照元がありません: {key}")
    points = sources[path][name]
    if not points:
        raise ValueError(f"直接検査の実観測点がありません: {key}")
    if len(points) != len(set(points)):
        raise ValueError(f"一行に複数の検査式があります: {key}")
    return {kind: {line for label, line in points if label == kind} for kind in CHECKS}


def summarize(records, plan, junit):
    observed = {}
    receipts = {kind: defaultdict(set) for kind in CHECKS}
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
            for kind, prop_name in CHECKS.items():
                receipts[kind][key].update(
                    int(prop.attrib["value"])
                    for prop in case.findall(f'./properties/property[@name="{prop_name}"]')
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
            checks = {kind: [] for kind in CHECKS}
            for key in sorted({n.partition("[")[0] for n in nodes}):
                inventory = check_inventory(key, sources)
                for kind, expected in inventory.items():
                    ran = set().union(*(receipts[kind][n] for n in nodes if n.partition("[")[0] == key))
                    if ran - expected:
                        raise ValueError(f"検査元と実行行が一致しません: {key} {kind} {sorted(ran - expected)}")
                    checks[kind].append(
                        {"test": key, "expected": sorted(expected), "missing": sorted(expected - ran)}
                    )
            if status == "合格" and any(check["missing"] for rows in checks.values() for check in rows):
                status = "検査式未実行"
            result[cid] = {
                "objective": goal,
                "status": status,
                "test": test,
                "cases": [
                    {"node": n, "result": observed.get(n, "未実行"), "item": "items/" + item_name(n)}
                    for n in nodes
                ],
                **checks,
            }
    return result


if __name__ == "__main__":
    from packages.tools.ci.objectives import catalog

    out = Path("build/evidence")
    values = summarize(catalog(), json.loads((out / "test-plan.json").read_text()), out / "tests.xml")
    report = {"source": identity(), "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]), "conditions": values}
    (out / "condition-results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    for cid, row in values.items():
        for kind in CHECKS:
            for check in row[kind]:
                if check["missing"]:
                    name = "例外検査" if kind == "expected_errors" else "検査式"
                    print(f"{cid} {check['test']}: {name}未実行 {check['missing']}")
    if any(row["status"] not in {"合格", "対象外"} for row in values.values()):
        raise SystemExit("受入条件に未達があります。")
