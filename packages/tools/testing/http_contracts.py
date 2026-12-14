"""OpenAPIの操作ごとに、受入テストで観測したHTTP応答と項目別証跡をまとめる。"""

import argparse
import json
from collections import defaultdict
from xml.etree import ElementTree

from packages.tools.design_docs import save
from packages.tools.testing.evidence import item_name
from packages.tools.testing.http_trace import CASE_OPERATIONS, CONCURRENT_CASE, case_operations, render


def success_operations():
    required = defaultdict(set)
    for node, operations in CASE_OPERATIONS.items():
        for key, operation in operations.items():
            if 200 <= operation.route[2] < 300:
                required[operation.route].add((node, key))
    return required


def response_matrix(spec, junit):
    observed = defaultdict(lambda: defaultdict(set))
    checked_boundaries = set()
    checked_conflicts = set()
    representatives = success_operations()
    checked = defaultdict(set)
    conflict_routes = {
        operation.route for operation in case_operations(CONCURRENT_CASE).values() if operation.route[2] == 409
    }
    for case in ElementTree.parse(junit).iter("testcase"):
        if any(case.find(tag) is not None for tag in ("failure", "error", "skipped")):
            continue
        props = case.findall("./properties/property")
        node = next((p.get("value") for p in props if p.get("name") == "nodeid"), None)
        if node:
            if operations := case_operations(node):
                values = defaultdict(list)
                for prop in props:
                    values[prop.attrib["name"]].append(prop.attrib["value"])
                render(values, values["observation"])
                for key, operation in operations.items():
                    if 200 <= operation.route[2] < 300:
                        checked[operation.route].add((node, key))
                if "boundary" in operations:
                    checked_boundaries.add(operations["boundary"].route)
                elif node == CONCURRENT_CASE:
                    checked_conflicts.update(conflict_routes)
            for prop in props:
                if prop.get("name") == "http_response":
                    method, path, status = json.loads(prop.attrib["value"])
                    observed[(method, path)][str(status)].add(node)
    rows = []
    missing = []
    for path, item in sorted(spec["paths"].items()):
        for method, op in sorted(item.items()):
            if not isinstance(op, dict) or "operationId" not in op:
                continue
            route = (method.upper(), path)
            required = {code for code in op["responses"] if code.startswith("2") or code == "409"} | {"401"}
            if "requestBody" in op:
                required.add("422")
            codes = observed.get(route, {})
            for code in sorted(required - codes.keys()):
                missing.append(f"{route[0]} {path} → {code}")
            for code in sorted(required):
                if not code.startswith("2"):
                    continue
                target = (*route, int(code))
                if not representatives[target]:
                    missing.append(f"{route[0]} {path} → {code}: 操作別の代表検査が未登録")
                for node, key in sorted(representatives[target] - checked[target]):
                    label = "照会検査" if route[0] == "GET" else "検査"
                    missing.append(f"{route[0]} {path} → {code}: 操作別の{label}が未実行（{key}：{node}）")
            for code in sorted(required & {"401", "422"} & codes.keys()):
                if (*route, int(code)) not in checked_boundaries:
                    missing.append(f"{route[0]} {path} → {code}: 操作別の境界検査が未実行")
            if "409" in required and (*route, 409) in conflict_routes - checked_conflicts:
                missing.append(f"{route[0]} {path} → 409: 操作別の競合検査が未実行")
            rows.append((route, op["operationId"], required, codes))
    if not rows or missing:
        raise ValueError("HTTP契約の観測結果が不足しています。\n" + "\n".join(missing))
    return rows


def contract_docs(out, spec):
    representatives = success_operations()
    lines = [
        "# HTTP契約の検証結果",
        "",
        "必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。",
        "表には受入テストで実際に観測したその他の応答も掲載する。",
        "成功応答は各経路の代表操作について実測と検査式を照合する。同じ経路の準備操作すべてを個別に検査したものではない。",
        "必須の401・422と、設定・組織・文書・承認の6経路の409も操作別に照合する。",
        "",
        "| API仕様 | HTTP応答 | 必須 | 成功応答の代表検査 | 観測したテストの証跡 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for (method, path), operation, required, codes in response_matrix(spec, out / "tests.xml"):
        for code, nodes in sorted(codes.items()):
            links = ", ".join(
                f"[{node.split('::')[-1].split('[')[0]}](items/{item_name(node)})" for node in sorted(nodes)
            )
            checks = ", ".join(
                f"[{key}](items/{item_name(node)})"
                for node, key in sorted(representatives.get((method, path, int(code)), ()))
            )
            lines.append(
                f"| [{method} `{path}`](apis/{operation}.md) | {code} | {'○' if code in required else ''} | {checks} | {links} |"
            )
    save(out / "http-contracts.md", lines)


if __name__ == "__main__":
    from packages.backend.src.api import app

    parser = argparse.ArgumentParser()
    parser.add_argument("junit")
    operations = response_matrix(app.openapi(), parser.parse_args().junit)
    print(f"HTTP契約 {len(operations)} 操作を確認しました。")
