"""OpenAPIの操作ごとに、受入テストで観測したHTTP応答と項目別証跡をまとめる。"""

import argparse
import json
from collections import defaultdict
from xml.etree import ElementTree

from packages.tools.design_docs import save
from packages.tools.testing.body_contract import (
    LAYOUT_BOUNDARIES,
    NATIVE_BOUNDARIES,
    RETRY_RECEIPTS,
    RULE_BOUNDARIES,
    body_inventory,
)
from packages.tools.testing.evidence import item_name
from packages.tools.testing.http_trace import (
    ALL_BROWSER_PROOF,
    ALL_FAILURE,
    ALL_STOPPED,
    ARCHIVE_CONTRACT,
    ATTACHMENT_HEADER_CONTRACT,
    BODY_FIELD_BOUNDARIES,
    CASE_OPERATIONS,
    CATALOG_VIEW_CONTRACT,
    CITATION_CONTRACT,
    CONCURRENT_CASE,
    DIRECTORY_BOUNDARY_CONTRACT,
    ENVELOPE_CONTRACT,
    INCOMPLETE_REVISION_CONTRACT,
    LAYOUT_BODY_CONTRACT,
    NATIVE_BODY_CONTRACT,
    PAGE_FRESHNESS_CONTRACT,
    PARAMETER_CONTRACT,
    POSITIVE_CONTRACT,
    RETRY_CONTRACT,
    ROLE_BOUNDARY_CONTRACT,
    RULE_BODY_CONTRACT,
    SCOPE_BOUNDARY_CONTRACT,
    TARGET_CONTRACT,
    case_operations,
    render,
)
from packages.tools.testing.parameter_contract import inventory
from packages.tools.testing.request_contract import (
    ARCHIVE_RECEIPTS,
    ATTACHMENT_HEADER_RECEIPTS,
    CATALOG_VIEW_RECEIPTS,
    CITATION_RECEIPTS,
    DECLARED_ONLY_404,
    DECLARED_ONLY_422,
    DEPENDENCY_503,
    DIRECTORY_BOUNDARIES,
    INCOMPLETE_REVISION_FAULTS,
    INCOMPLETE_REVISION_RECEIPTS,
    MISSING_TARGETS,
    NO_DIRECT_FORBIDDEN,
    PAGE_FRESHNESS_BOUNDARIES,
    POSITIVE_RECEIPTS,
    ROLE_BOUNDARIES,
    ROUTES,
    SCOPE_BOUNDARIES,
    STALE_PREVIEW,
    envelope_receipts,
    operation_key,
    route_inventory,
    unmeasured_reason,
)


def success_operations():
    required = defaultdict(set)
    for node, operations in CASE_OPERATIONS.items():
        for key, operation in operations.items():
            if 200 <= operation.route[2] < 300:
                required[operation.route].add((node, key))
    return required


def negative_operations(spec):
    """完全なOpenAPI上で操作別の拒否・競合・障害の登録を必須にする。"""
    parameters = inventory(spec)
    required = defaultdict(set)
    for node, operations in CASE_OPERATIONS.items():
        for key, operation in operations.items():
            method, path, status = operation.route
            if status >= 400:
                declared = spec["paths"].get(path, {}).get(method.lower(), {}).get("responses", {})
                if str(status) not in declared:
                    raise ValueError(f"OpenAPIに拒否応答がありません: {method} {path} → {status}")
                required[operation.route].add((node, key))
    for route, keys in parameters.items():
        missing = {(PARAMETER_CONTRACT, key) for key in keys} - required.get(route, set())
        if missing:
            raise ValueError(f"URL入力の境界検査が未登録です: {sorted(missing)}")
    route_inventory(spec)
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(ATTACHMENT_HEADER_CONTRACT, {}).items()
    } != ATTACHMENT_HEADER_RECEIPTS:
        raise ValueError("添付応答ヘッダーと秘匿のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(SCOPE_BOUNDARY_CONTRACT, {}).items()
    } != SCOPE_BOUNDARIES:
        raise ValueError("組織スコープ・作業版・承認条件の検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(ROLE_BOUNDARY_CONTRACT, {}).items()
    } != ROLE_BOUNDARIES:
        raise ValueError("主体別権限拒否・秘匿の検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(ENVELOPE_CONTRACT, {}).items()
    } != envelope_receipts():
        raise ValueError("HTTP本文外形・媒体・認証の検査が未登録です。")
    proof_case = "tests/test_governance.py::test_answer_handoff_requires_owner"
    proof_route = ("POST", "/api/activity/{trace}/inquiries", 404)
    for key in (
        "handoff-other",
        "handoff-no-proof",
        "handoff-empty-proof",
        "handoff-wrong-proof",
        "handoff-other-scope",
    ):
        if (proof_case, key) not in required.get(proof_route, set()):
            raise ValueError("回答問い合わせの証明境界が未登録です。")
    if (proof_case, "handoff-body") not in required.get((*proof_route[:2], 422), set()):
        raise ValueError("回答問い合わせの本文禁止検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS[NATIVE_BODY_CONTRACT].items()
    } != NATIVE_BOUNDARIES:
        raise ValueError("表計算のHTTP境界検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS[POSITIVE_CONTRACT].items()
    } != POSITIVE_RECEIPTS:
        raise ValueError("正常側・連絡先照合のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(CATALOG_VIEW_CONTRACT, {}).items()
    } != CATALOG_VIEW_RECEIPTS:
        raise ValueError("新旧一覧の互換・権限境界のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(PAGE_FRESHNESS_CONTRACT, {}).items()
    } != PAGE_FRESHNESS_BOUNDARIES:
        raise ValueError("一覧の最新読取境界の競合検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(ARCHIVE_CONTRACT, {}).items()
    } != ARCHIVE_RECEIPTS:
        raise ValueError("公開履歴の権限・版・派生証跡のHTTP検査が未登録です。")
    for fault in INCOMPLETE_REVISION_FAULTS:
        if {
            key: operation.route
            for key, operation in CASE_OPERATIONS.get(f"{INCOMPLETE_REVISION_CONTRACT}[{fault}]", {}).items()
        } != INCOMPLETE_REVISION_RECEIPTS:
            raise ValueError("不完全な版の部分返却拒否が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(CITATION_CONTRACT, {}).items()
    } != CITATION_RECEIPTS:
        raise ValueError("本文・表計算の引用互換・権限境界のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(RULE_BODY_CONTRACT, {}).items()
    } != RULE_BOUNDARIES:
        raise ValueError("表計算規則のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(LAYOUT_BODY_CONTRACT, {}).items()
    } != LAYOUT_BOUNDARIES:
        raise ValueError("表計算配置のHTTP検査が未登録です。")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(RETRY_CONTRACT, {}).items()
    } != RETRY_RECEIPTS:
        raise ValueError("個人下書きの再試行HTTP検査が未登録です。")
    for case in body_inventory(spec):
        if (BODY_FIELD_BOUNDARIES, case.key) not in required.get((case.method, case.path, 422), set()):
            raise ValueError(f"本文入力の境界検査が未登録です: {case.key}")
    for method, path in MISSING_TARGETS:
        if (TARGET_CONTRACT, operation_key(method, path, 404)) not in required.get((method, path, 404), set()):
            raise ValueError(f"対象404の拒否検査が未登録です: {method} {path}")
    if (TARGET_CONTRACT, "stale-preview") not in required.get(STALE_PREVIEW, set()):
        raise ValueError("承認経路試行の競合検査が未登録です。")
    missing_422 = {
        (method, path)
        for method, path, _ in ROUTES
        if "422" in spec["paths"][path][method.lower()]["responses"] and not required.get((method, path, 422))
    }
    if missing_422 != DECLARED_ONLY_422:
        raise ValueError(f"422の個別検査と宣言のみの差分: {sorted(missing_422 ^ DECLARED_ONLY_422)}")
    for method, path in DECLARED_ONLY_422:
        operation = spec["paths"][path][method.lower()]
        parameters = operation.get("parameters", [])
        if (
            "requestBody" in operation
            or len(parameters) != 1
            or parameters[0].get("name") != "key"
            or parameters[0].get("in") != "path"
            or parameters[0].get("required") is not True
            or parameters[0].get("schema") != {"type": "string", "title": "Key"}
        ):
            raise ValueError(f"422の宣言のみの経路に入力制約の変更があります: {method} {path}")
    for method, path, _ in ROUTES:
        if (method, path) not in DECLARED_ONLY_404 and not required.get((method, path, 404)):
            raise ValueError(f"対象の404契約が未登録です: {method} {path}")
        if (method, path) in DEPENDENCY_503 and not required.get((method, path, 503)):
            raise ValueError(f"依存先の503契約が未登録です: {method} {path}")
        if "409" in spec["paths"][path][method.lower()]["responses"] and not required.get((method, path, 409)):
            raise ValueError(f"公開した競合検査が未登録です: {method} {path}")
        for proof in ("missing-cookie", "mismatched-cookie"):
            key = operation_key(method, path, 401) + ":" + proof
            if (ALL_BROWSER_PROOF, key) not in required.get((method, path, 401), set()):
                raise ValueError(f"ブラウザー証明の拒否検査が未登録です: {method} {path} → {proof}")
        for status, node in ((403, ALL_STOPPED), (500, ALL_FAILURE)):
            if (node, operation_key(method, path, status)) not in required.get((method, path, status), set()):
                raise ValueError(f"共通HTTP拒否検査が未登録です: {method} {path} → {status}")
    if {
        key: operation.route for key, operation in CASE_OPERATIONS.get(DIRECTORY_BOUNDARY_CONTRACT, {}).items()
    } != DIRECTORY_BOUNDARIES:
        raise ValueError("依存先の異常返答・本人連絡先のHTTP検査が未登録です。")
    role_scope_rows(spec)
    return required


def role_scope_rows(spec):
    """全操作を主体別403・秘匿/対象404・成功の実行必須登録へ対応させる。"""
    direct = defaultdict(set)
    for node, operations in CASE_OPERATIONS.items():
        if node == ALL_STOPPED:
            continue
        for key, operation in operations.items():
            if operation.route[2] in (403, 404):
                direct[operation.route].add((node, key))
    routes = {(method, path) for method, path, _ in ROUTES}
    individual = {(method, path) for method, path, status in direct if status == 403}
    if routes - individual != set(NO_DIRECT_FORBIDDEN) or any(not r.strip() for r in NO_DIRECT_FORBIDDEN.values()):
        raise ValueError("操作別403の実測と不要理由の差分があります。")
    positive = success_operations()
    rows = []
    for method, path, _ in ROUTES:
        operation = spec["paths"][path][method.lower()]
        normal = sum(len(keys) for (m, p, status), keys in positive.items() if (m, p) == (method, path))
        if not normal:
            raise ValueError(f"操作別成功の登録がありません: {method} {path}")
        rejects = len(direct.get((method, path, 403), ()))
        hidden = len(direct.get((method, path, 404), ()))
        rows.append(
            (
                method,
                path,
                operation["operationId"],
                operation["x-fumitsugi-permission"],
                normal,
                f"主体別 {rejects}件" if rejects else NO_DIRECT_FORBIDDEN[method, path],
                f"対象/秘匿 {hidden}件" if hidden else unmeasured_reason(method, path, "404"),
            )
        )
    return rows


def missing_negative_receipts(required, checked):
    return [
        f"{method} {path} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）"
        for (method, path, status), cases in sorted(required.items())
        for node, key in sorted(cases - checked.get((method, path, status), set()))
    ]


def response_matrix(spec, junit):
    observed = defaultdict(lambda: defaultdict(set))
    checked_boundaries = set()
    checked_conflicts = set()
    representatives = success_operations()
    negative = negative_operations(spec) if spec.get("openapi") else {}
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
            required.update(str(status) for method, address, status in negative if (method, address) == route)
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
            boundary_codes = {"401"} | ({"422"} if "requestBody" in op else set())
            for code in sorted(boundary_codes & codes.keys()):
                if (*route, int(code)) not in checked_boundaries:
                    missing.append(f"{route[0]} {path} → {code}: 操作別の境界検査が未実行")
            if "409" in required and (*route, 409) in conflict_routes - checked_conflicts:
                missing.append(f"{route[0]} {path} → 409: 操作別の競合検査が未実行")
            rows.append((route, op["operationId"], required, codes))
    missing.extend(missing_negative_receipts(negative, checked))
    if not rows or missing:
        raise ValueError("HTTP契約の観測結果が不足しています。\n" + "\n".join(missing))
    return rows


def contract_docs(out, spec):
    representatives = success_operations()
    if spec.get("openapi"):
        representatives.update(negative_operations(spec))
    lines = [
        "# HTTP契約の検証結果",
        "",
        "必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。",
        "表には受入テストで実際に観測したその他の応答も掲載する。",
        "成功応答は各経路の代表操作について実測と検査式を照合する。同じ経路の準備操作すべてを個別に検査したものではない。",
        "全操作の401、本文・URLの入力境界、登録した拒否・競合・依存先障害もそれぞれの実測と検査式を照合する。",
        "登録されていない拒否条件は観測されても必須条件の合格と扱わない。共通応答として宣言されただけで観測がないものも区別する。",
        "",
        "| API仕様 | HTTP応答 | 必須 | 操作別の代表検査 | 観測したテストの証跡 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for (method, path), operation, required, codes in response_matrix(spec, out / "tests.xml"):
        declared = spec["paths"][path][method.lower()]["responses"]
        for code in sorted(codes.keys() | declared.keys()):
            nodes = codes.get(code, ())
            if not nodes:
                lines.append(
                    f"| [{method} `{path}`](apis/{operation}.md) | {code} | "
                    f"{'○' if code in required else ''} | {unmeasured_reason(method, path, code)} | — |"
                )
                continue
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
    if spec.get("openapi"):
        lines.extend(
            [
                "",
                "## 主体別拒否・秘匿・正常経路の全操作照合",
                "",
                "全操作の停止403とは区別する。件数はこの実行で検査式の照合を要求する登録の数。",
                "個別403の不要理由は、一覧の絞込み、固定された秘匿404等の正本に基づく。",
                "404の件数は秘匿と対象不存在を含む。宣言だけの応答は実行成功に数えない。",
                "",
                "| API仕様 | 正本の権限条件 | 正常検査 | 主体別403/不要理由 | 対象404/宣言のみ |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for method, path, operation, permission, normal, forbidden, hidden in role_scope_rows(spec):
            lines.append(
                f"| [{method} `{path}`](apis/{operation}.md) | {permission} | {normal}件 | {forbidden} | {hidden} |"
            )
    save(out / "http-contracts.md", lines)


if __name__ == "__main__":
    from packages.backend.src.api import app

    parser = argparse.ArgumentParser()
    parser.add_argument("junit")
    operations = response_matrix(app.openapi(), parser.parse_args().junit)
    print(f"HTTP契約 {len(operations)} 操作を確認しました。")
