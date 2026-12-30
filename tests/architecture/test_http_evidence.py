"""成功した実行だけをHTTP契約の証跡として採用する。"""

import json
from xml.etree import ElementTree

import pytest

from packages.tools.testing.http_contracts import contract_docs, response_matrix
from packages.tools.testing.http_trace import (
    CONCURRENT_CASE,
    boundary_operations,
    case_operations,
    digest,
    render,
    trace,
)


def activity_sample(*, missing=None, **changes):
    activity = "tests/test_governance.py::test_activity_inquiry_access"
    event = {"kind": "閲覧", "trace": "synthetic-activity"}
    outputs = {
        "activity-project": {"generation": 1},
        "activity-member": [event],
        "activity-roster": {"generation": 2},
        "personal-activity": [event],
        "activity-detail": [event],
        "submit-inquiry": {"id": "receipt", "trace": "synthetic-activity", "status": "受付"},
        "repeat-inquiry": {"id": "receipt", "trace": "synthetic-activity", "status": "受付"},
        "received-inquiry": [{"id": "synthetic-ref"}],
    }
    return operation_sample(activity, outputs=outputs | changes, missing=missing)


def test_contract_evidence(tmp_path, expected_error):
    """仕様の成功応答・未認証・入力エラーを照合し、本人の閲覧履歴は識別子を載せず件数と検査式を確認できる。"""
    spec = {
        "paths": {
            "/api/invitations": {
                "post": {"operationId": "demo", "requestBody": {}, "responses": {"201": {}, "422": {}}}
            }
        }
    }
    suite = ElementTree.Element("testsuite")
    names = {201: "test_publish", 401: "test_login_required", 422: "test_invalid_body"}
    for status, name in names.items():
        case = ElementTree.SubElement(suite, "testcase")
        props = ElementTree.SubElement(case, "properties")
        node = f"tests/test_http_contracts.py::{name}[POST-/api/invitations]"
        route = ("POST", "/api/invitations", status)
        ElementTree.SubElement(props, "property", name="nodeid", value=node)
        ElementTree.SubElement(props, "property", name="http_response", value=json.dumps(route))
        if operations := boundary_operations(node):
            for key, vals in boundary_sample(node, route, operations["boundary"]).items():
                if key not in {"nodeid", "http_response"}:
                    for value in vals:
                        ElementTree.SubElement(props, "property", name=key, value=value)
    invited = {"id": "synthetic-ref", "name": "synthetic-name"}
    valid = operation_sample(
        "tests/test_governance.py::test_directory_invitation",
        outputs={"invite": invited, "repeat-invite": invited, "invited-member": [invited, invited]},
    )
    add_case(suite, valid)
    add_case(suite, directory_boundary_sample())
    failed = ElementTree.SubElement(case, "failure")
    junit = tmp_path / "tests.xml"
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="POST /api/invitations → 422"):
        contract_docs(tmp_path, spec)
    case.remove(failed)
    ElementTree.ElementTree(suite).write(junit)
    contract_docs(tmp_path, spec)
    report = (tmp_path / "http-contracts.md").read_text(encoding="utf-8")
    assert "(apis/demo.md)" in report
    assert "[invite](items/" in report and "[repeat-invite](items/" in report
    assert all(f"[{name}](items/" in report for name in names.values())

    # The same HTTP result from any other passing scenario is not a boundary receipt.
    node_prop = case.find('./properties/property[@name="nodeid"]')
    node_prop.set("value", "tests/test_demo.py::test_observed_only")
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="POST /api/invitations → 422: 操作別"):
        contract_docs(tmp_path, spec)
    node_prop.set("value", "tests/test_http_contracts.py::test_invalid_body[POST-/api/invitations]")
    receipt = case.find('./properties/property[@name="http_assertion"]')
    case.find("properties").remove(receipt)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="操作別"):
        contract_docs(tmp_path, spec)

    sample = activity_sample()
    [activity] = sample["nodeid"]
    for key in (
        "activity-body",
        "activity-outside",
        "activity-member",
        "activity-roster",
        "activity-former-submit",
    ):
        missing = activity_sample(missing=key)
        with expected_error(ValueError, match="操作別"):
            render(missing, missing["observation"])
    for change in ({"activity-roster": {"generation": 1}}, {"activity-member": []}):
        wrong = activity_sample(**change)
        with expected_error(ValueError, match="照会結果"):
            render(wrong, wrong["observation"])
    proof = "\n".join(render(sample, sample["observation"]))
    assert "本人の履歴：期待 1 件 ／ 実測 1 件" in proof and "synthetic-activity" not in proof
    assert 'curl -i -X GET "$BASE_URL/api/activity"' in proof and 'body[0]["kind"] == "閲覧"' in proof
    with expected_error(ValueError, match="操作別"):
        render(sample, sample["observation"][:-1])
    event = {"kind": "閲覧", "trace": "synthetic-activity"}
    for rows in ([], [event, event], [{"kind": "閲覧"}]):
        wrong = activity_sample(**{"personal-activity": rows})
        with expected_error(ValueError, match="本人の操作履歴"):
            render(wrong, wrong["observation"])

    path = "/api/activity"
    spec = {"paths": {path: {"get": {"operationId": "activity", "responses": {"200": {}}}}}}
    suite = ElementTree.Element("testsuite")
    login = f"tests/test_http_contracts.py::test_login_required[GET-{path}]"
    add_case(suite, boundary_sample(login, ("GET", path, 401), boundary_operations(login)["boundary"]))
    add_case(
        suite,
        {"nodeid": ["tests/test_demo.py::test_observed_only"], "http_response": [json.dumps(("GET", path, 200))]},
    )
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="200: 操作別の照会検査が未実行"):
        response_matrix(spec, junit)
    add_case(suite, sample)
    ElementTree.ElementTree(suite).write(junit)
    assert activity in response_matrix(spec, junit)[0][3]["200"]

    # 掲載上限が 4 件でも、監査の測定値は元の応答で照合する。
    portal = "tests/test_api.py::test_portal_journey"
    reads = portal_responses()
    normal = operation_sample(portal, outputs=reads)
    assert "件数：期待 5 ／ 実測 5" in "\n".join(render(normal, normal["observation"]))
    for change in (
        {"document-audit": [event] * 4},
        {"auditor": {"auditor": 1}},
        {"document-metrics": {"views": 2}},
    ):
        wrong = operation_sample(portal, outputs=reads | change)
        with expected_error(ValueError, match="照会結果"):
            render(wrong, wrong["observation"])
    check_api_receipts(expected_error)
    check_shelf_evidence(expected_error)


SHELF_CASE = "tests/test_governance.py::test_personal_shelf"
SHELF_ROW = [{"id": "synthetic-ref"}]
SHELF_OUTPUTS = {
    "shelf-request": {"status": "承認待ち", "generation": 1},
    "shelf-grant": {"status": "承認済み", "generation": 2},
    "recent-start": SHELF_ROW,
    "favorites": SHELF_ROW,
    "hidden-recent": [],
    "favorite-after-hide": SHELF_ROW,
    "recent-after-reopen": SHELF_ROW,
    "another-favorites": [],
    "shelf-revoke": {"status": "取消済み", "generation": 3},
    "recent-after-revoke": [],
    "favorites-after-revoke": [],
}
SHELF_QUERY = {"favorites": b"kind=%E3%81%8A%E6%B0%97%E3%81%AB%E5%85%A5%E3%82%8A"}


def check_shelf_evidence(expected_error):
    missing_kind = operation_sample(SHELF_CASE, outputs=SHELF_OUTPUTS)
    with expected_error(ValueError, match="お気に入りの照会条件"):
        render(missing_kind, missing_kind["observation"])
    checked_shelf = operation_sample(SHELF_CASE, outputs=SHELF_OUTPUTS, queries=SHELF_QUERY)
    proof = "\n".join(render(checked_shelf, checked_shelf["observation"]))
    assert "件数：期待 1 ／ 実測 1" in proof and "一覧：期待 0 件 ／ 実測 0 件" in proof
    assert "synthetic-ref" not in proof and "応答本文：非掲載" in proof
    for key, wrong, reason in (
        ("recent-start", [], "照会結果"),
        ("hidden-recent", SHELF_ROW, "空の一覧"),
        ("shelf-revoke", {"status": "承認済み", "generation": 3}, "状態と世代"),
    ):
        sample = operation_sample(SHELF_CASE, outputs=SHELF_OUTPUTS | {key: wrong}, queries=SHELF_QUERY)
        with expected_error(ValueError, match=reason):
            render(sample, sample["observation"])


def check_api_receipts(expected_error):
    # 操作数は公開導線、入力検査、版指定の引用、表紙（10 種の入力不備と各直後の未公開を含む）。
    portal = "tests/test_api.py::test_portal_journey"
    for test, count in (
        ("portal_journey", 23),
        ("validation", 2),
        ("reader_citation_scope_and_revision", 17),
        ("revision_cover_roundtrip", 35),
    ):
        node = f"tests/test_api.py::test_{test}"
        assert len(case_operations(node)) == count
    for key in ("publish", "stale-save", "download", "search-after-retry"):
        missing = operation_sample(portal, outputs=portal_responses(), missing=key)
        with expected_error(ValueError, match="操作別"):
            render(missing, missing["observation"])
    shorter = operation_sample(portal, outputs=portal_responses() | {"download": b"short"})
    with expected_error(ValueError, match="添付サイズ"):
        render(shorter, shorter["observation"])
    reader = "tests/test_api.py::test_reader_citation_scope_and_revision"
    sample = operation_sample(
        reader,
        outputs={"writer-project": {"generation": 1}, "first-download": b"a" * 11, "current-download": b"b" * 11},
    )
    proof = "\n".join(render(sample, sample["observation"]))
    assert proof.count("添付サイズ：期待 添付 11 bytes ／ 実測 添付 11 bytes") == 2
    assert "response.content == old_file" in proof and "response.content == new_file" in proof
    receipts = sample["http_assertion"]
    keys = [json.loads(row)["key"] for row in receipts]
    first, current = keys.index("first-download"), keys.index("current-download")
    receipts[first], receipts[current] = receipts[current], receipts[first]
    with expected_error(ValueError, match="操作別"):
        render(sample, sample["observation"])


def portal_responses():
    return {
        "auditor": {"auditor": True},
        "create-project": {"generation": 1},
        "create-blank": {"draft": None, "published": None, "sequence": 1},
        "cited-answer": {"answer": "synthetic-answer", "status": "引用", "citations": [{"section": 1}]},
        "my-groups": [{"id": "example"}],
        "published-documents": [{"id": "example"}],
        "download": b"sample",
        "search": [{"section": 1}],
        "group-metrics": {"views": 1},
        "future-audit": [],
        "past-metrics": {"views": 0},
        "search-after-retry": [{"section": 1}],
        "document-metrics": {"views": 1, "readers": 1, "citations": 1},
        "document-audit": [{"kind": "閲覧", "trace": "synthetic-activity"}] * 5,
        "published-notices": [{"revision": "example"}],
        "no-portal-rules": [],
    }


def boundary_sample(node, route, operation):
    recorded = trace(1, route, b'{"unexpected": true}', b'{"detail":"synthetic-sensitive"}', False)
    receipt = dict(
        key="boundary",
        number=1,
        digest=digest(recorded),
        status=route[2],
        predicate=True,
        assertions=operation.assertions,
    )
    return {
        "nodeid": [node],
        "http_response": [json.dumps(route)],
        "http_trace": [recorded],
        "http_assertion": [json.dumps(receipt)],
        "observation": [f"L{n} {expr} → true [HTTP 1]" for n, expr in enumerate(operation.assertions, 18)],
    }


@pytest.mark.parametrize("name, status", [("test_login_required", 401), ("test_invalid_body", 422)])
def test_boundary_receipt_requires_same_response(name, status, expected_error):
    """境界検査の拒否内容は掲載せず、実行した式と経路が違う応答を拒否する。"""
    node = f"tests/test_http_contracts.py::{name}[POST-/api/demo]"
    route = ("POST", "/api/demo", status)
    ops = boundary_operations(node)
    values = boundary_sample(node, route, ops["boundary"])
    evidence = "\n".join(render(values, values["observation"]))
    assert f"実測 HTTP {status}" in evidence and f"assert response.status_code == {status}" in evidence
    assert evidence.count("期待") == 2 and "synthetic-sensitive" not in evidence
    assert ("応答本文：非掲載" in evidence) == (status == 401)
    assert ("掲載用にマスク済み" in evidence) == (status == 422)
    wrong = boundary_sample(node, ("POST", "/api/other", status), ops["boundary"])
    with expected_error(ValueError, match="実測応答"):
        render(wrong, wrong["observation"])
    with expected_error(ValueError, match="操作別"):
        render(values, values["observation"][:-1])
    with expected_error(ValueError, match="実測応答が一つ"):
        render({**values, "http_trace": values["http_trace"] * 2}, values["observation"])
    with expected_error(ValueError, match="別ケース"):
        render({**values, "nodeid": [node.replace("POST-", "ANY-")]}, values["observation"])


def operation_sample(node, *, routes=None, outputs=None, inputs=None, queries=None, missing=None):
    values = {key: [] for key in ("http_response", "http_trace", "http_assertion", "observation")}
    values["nodeid"] = [node]
    for number, (key, operation) in enumerate(case_operations(node).items(), 1):
        route = (routes or {}).get(key, operation.route)
        body = (outputs or {}).get(key, {"detail": "synthetic-private"})
        binary = isinstance(body, bytes)
        request = json.dumps((inputs or {}).get(key, {})).encode()
        raw = body if binary else json.dumps(body).encode()
        response = trace(number, route, request, raw, binary, query=(queries or {}).get(key, b""))
        values["http_response"].append(json.dumps(route))
        values["http_trace"].append(response)
        values["http_assertion"].append(
            json.dumps(
                dict(
                    key=key,
                    number=number,
                    digest=digest(response),
                    status=route[2],
                    predicate=True,
                    assertions=operation.assertions,
                )
            )
        )
        checks = operation.assertions[:1] if key == missing else operation.assertions
        values["observation"].extend(f"L9 {expr} → true [HTTP {number}]" for expr in checks)
    return values


ACCESS_CASE = "tests/test_governance.py::test_revoke_document_access"
ACCESS_OUTPUTS = {
    "access-request": {"status": "承認待ち", "generation": 1},
    "access-grant": {"status": "承認済み", "generation": 2},
    "access-revoke": {"status": "取消済み", "generation": 3},
    "access-reapply": {"status": "承認待ち", "generation": 4},
    "access-download": b"x" * 35,
    "access-search-empty": [],
    "access-unrelated": [],
    "access-manager": [{"status": "承認済み", "generation": 2}],
}
METADATA_CASE = "tests/test_governance.py::test_governance_http"
METADATA_OUTPUTS = {
    "set-category": {"generation": 1},
    "list-metadata": [{}, {}, {}],
    "initial-policy": {"generation": 0},
    "save-access-route": {"generation": 1},
    "before-permit": [],
    "apply-tag": {"status": "承認待ち", "generation": 1},
    "pending-access": [{"status": "承認待ち"}],
    "grant-tag": {"status": "承認済み", "generation": 2},
    "visible-tag": [{}],
    "hide-tag": {"generation": 2},
    "hidden-filter": [],
}
WITHDRAW_CASE = "tests/test_governance.py::test_access_withdrawal"
WITHDRAW_OUTPUTS = {
    "setup-publish": {"sequence": 3, "draft": None, "published": "example"},
    "setup-request": {"status": "承認待ち", "generation": 1},
    "repeat-pending": {"status": "承認待ち", "generation": 1},
    "withdraw-access": {"status": "取下げ", "generation": 2},
    "resubmit-access": {"status": "承認待ち", "generation": 3},
    "return-access": {"status": "差戻し", "generation": 4},
    "reviewer-list": [{"status": "差戻し"}],
    "applicant-list": [{"status": "差戻し"}],
    "after-rejection": {"status": "承認待ち", "generation": 5},
}


def add_case(suite, values):
    case = ElementTree.SubElement(suite, "testcase")
    props = ElementTree.SubElement(case, "properties")
    for name, entries in values.items():
        for value in entries:
            ElementTree.SubElement(props, "property", name=name, value=value)
    return case


USAGE_CASE = "tests/test_governance.py::test_usage_and_audit_export"
MOVE_CASE = "tests/test_governance.py::test_usage_after_membership_move"


def directory_boundary_sample():
    from packages.tools.testing.http_trace import DIRECTORY_BOUNDARY_CONTRACT

    invited = {"id": "synthetic-ref", "name": "synthetic-name", "display_name": "synthetic-display"}
    profile = invited | {"generation": 1}
    return operation_sample(
        DIRECTORY_BOUNDARY_CONTRACT,
        outputs={
            "invite-normal": invited,
            "invite-repeat": invited,
            "contact-plain": profile,
            "contact-unverified": profile | {"contact_status": "未確認"},
            "contact-verified-max": profile
            | {"contact_status": "確認済み", "verified_contact": "synthetic@example.invalid"},
        },
    )


def usage_sample(node, *, missing=None, remove_period=None, substitute=None):
    if node == USAGE_CASE:
        outputs = {
            "setup-publish": {"sequence": 3, "draft": None, "published": "example"},
            "setup-request": {"status": "承認待ち", "generation": 1},
            "setup-grant": {"status": "承認済み", "generation": 2},
            "hidden-usage": [],
            "owner-usage": [{}],
            "repeat-usage": [{}],
            "future-usage": [{}],
            "view-export": [{}, {}],
            "trace-export": [{}],
            "future-audit": [],
            "outside-audit": [],
            "revoke-reader": {"status": "取消済み", "generation": 3},
            "revoked-usage": [{}],
            "exclude-unpublished": [{}],
            "usage-documents": [{"sequence": 2}, {"sequence": 3}],
            "usage-pause": {"sequence": 4, "published": "example"},
            "exclude-paused": [],
            "retained-export": [{}, {}],
            "usage-resume": {"sequence": 5, "published": "example"},
            "reopened-usage": [{}],
        }
        inputs = {"usage-pause": {"expected": 3}, "usage-resume": {"expected": 4}}
        queries = {
            "future-usage": b"start=2100-01-01",
            "future-audit": b"start=2100-01-01",
            "invalid-period": b"start=2026-02-02&end=2026-01-01",
        }
    else:
        outputs = {
            "reader-usage": [],
            "shared-usage": [{}],
            "shared-audit": [{}] * 5,
            "single-role": [{}],
            "outside-usage": [],
            "moved-usage": [{}],
            "retained-audit": [{}] * 5,
        }
        inputs = {}
        queries = dict.fromkeys(
            ("shared-usage", "single-role", "outside-usage", "moved-usage"), b"start=2000-01-01&end=2099-12-31"
        )
    if remove_period:
        del queries[remove_period]
    return operation_sample(
        node, outputs=outputs | (substitute or {}), inputs=inputs, queries=queries, missing=missing
    )


def lifecycle_sample(node, *, missing=None, retry=None, substitute=None):
    from packages.tools.testing.http_trace import DECISIONS, MODEL_CASES, MODEL_ENDPOINTS, WINDOW_CASES

    if node == USAGE_CASE:
        return usage_sample(node, missing=missing, substitute=substitute)
    outputs = {
        "setup-publish": {"sequence": 3, "draft": None, "published": "example"},
        "setup-request": {"status": "承認待ち", "generation": 1},
        "setup-grant": {"status": "承認済み", "generation": 2},
        "setup-revoke": {"status": "取消済み", "generation": 3},
        "setup-remove": {"members": ["example"], "generation": 2},
    }
    inputs = {}
    if node == "tests/test_governance.py::test_publication_control":
        outputs.update(
            {
                "save-own-draft": {"generation": 1},
                "own-draft": {"draft": {"generation": 1}},
                "public-history": [{"current": True}],
                "visible-notice": [{"revision": "r"}],
                "paused-versions": [{"current": False}],
                "paused-list": [],
                "paused-notices": [],
                "resumed-history": [{"current": True}],
                "reopened-request": {"status": "承認待ち", "generation": 3},
            }
        )
        for seq, op in enumerate(("pause-publication", "resume-publication", "close-intake", "open-intake"), 3):
            inputs[op] = {"expected": seq}
            outputs[op] = {"sequence": seq + 1, "published": "r"}
    if node == "tests/test_governance.py::test_personal_draft_attachments":
        for seq, op in enumerate(("save-files", "keep-files", "clear-files"), 1):
            outputs[op] = {"generation": seq}
        outputs["read-files"] = {"draft": outputs["save-files"]}
        outputs["read-cleared-files"] = {"draft": outputs["clear-files"]}
    if node in DECISIONS:
        first, access = DECISIONS[node]
        accepted = first is not False
        outputs["decision-commit"] = (
            {"status": "承認済み" if accepted else "差戻し", "generation": 2}
            if access
            else {"draft": None, "published": "example" if accepted else None, "sequence": 3}
        )
        for key, choice in (
            ("decision-commit", accepted),
            ("decision-conflict", not accepted),
            ("decision-retry", accepted if retry is None else retry),
        ):
            inputs[key] = {"expected": 1 if access else 2, "accept": choice}
    if node == WITHDRAW_CASE:
        outputs.update(WITHDRAW_OUTPUTS)
        inputs["withdraw-access"] = {"expected": 1}
    if node in MODEL_CASES:
        case = MODEL_CASES[node]
        actor, stage = case["actor"], case["stage"]
        if case["permit"]["attachment"]:
            outputs[f"{actor}:{stage}:attachment"] = b"abc"
    if node in WINDOW_CASES:
        doc = {"id": "r", "document": "d", "number": 2, "status": "公開済み"}
        hit = {"document": "d", "revision": "r", "number": 2, "section": 1}
        answer = {"status": "引用", "citations": [hit]}
        insufficient = {"status": "根拠不足", "citations": []}
        outputs.update(
            {
                "public-group": {"leaders": ["owner"], "members": [], "generation": 1},
                "public-doc": {"sequence": 1, "draft": None, "published": None, "steps": []},
                "public-publish": {"sequence": 2, "draft": None, "published": "r", "steps": []},
                "before": [hit, hit | {"document": "other"}],
                "before-1": doc,
                "before-2": doc | {"document": "other"},
                "outside": [hit],
                "outside-1": doc,
                "after": [hit],
                "after-1": doc,
                "window-revoke": outputs["setup-revoke"],
                "before-download": b"abc",
                "remaining-answer": answer,
                "baseline-answer": answer,
                "filtered-answer": answer,
                "filtered-search": [hit],
                "empty-search": [],
                "empty-answer": insufficient,
            }
        )
        if "window-read" in WINDOW_CASES[node]:
            if "[unchanged-" in node:
                choice = {"document": doc, "attachment": b"abc", "search": [hit], "answers": answer}
            else:
                choice = {"document": {}, "attachment": {}, "search": [], "answers": insufficient}
            outputs["window-read"] = choice[node.rsplit("-", 1)[-1].removesuffix("]")]
    if substitute:
        outputs.update(substitute)

    result = operation_sample(node, outputs=outputs, inputs=inputs, missing=missing)
    if node in MODEL_CASES:
        vector = {k: case["permit"][k] for k in MODEL_ENDPOINTS}
        result["observations"] = [json.dumps([actor, stage, vector | {"unknown": False}])]
    return result


def include_model_cases(suite, operation):
    from packages.tools.testing.http_trace import LIFECYCLE_NODES

    nodes = {node for node in LIFECYCLE_NODES if operation in case_operations(node)}
    for node in sorted(nodes):
        add_case(suite, lifecycle_sample(node))
    return nodes


def check_access_evidence(expected_error, junit):
    values = operation_sample(ACCESS_CASE, outputs=ACCESS_OUTPUTS)
    proof = "\n".join(render(values, values["observation"]))
    for output in ACCESS_OUTPUTS.values():
        if not isinstance(output, dict):
            continue
        state = f"{output['status']}（世代 {output['generation']}）"
        assert f"状態と世代：期待 {state} ／ 実測 {state}" in proof
    assert proof.count("応答本文：非掲載") == 3
    path = "/api/documents/{key}/access-requests"
    login = f"tests/test_http_contracts.py::test_login_required[POST-{path}]"
    spec = {"paths": {path: {"post": {"operationId": "request_access", "responses": {"201": {}}}}}}
    suite = ElementTree.Element("testsuite")
    add_case(suite, boundary_sample(login, ("POST", path, 401), boundary_operations(login)["boundary"]))
    add_case(suite, operation_sample(METADATA_CASE, outputs=METADATA_OUTPUTS))
    targets = include_model_cases(suite, "setup-request")
    add_case(suite, operation_sample(SHELF_CASE, outputs=SHELF_OUTPUTS, queries=SHELF_QUERY))
    audit_case = "tests/test_governance.py::test_audit_scope_snapshot"
    audit_outputs = {
        "actual-access-request": {"status": "承認待ち", "generation": 1},
        "actual-first-access": {"status": "承認待ち", "generation": 2},
        "actual-final-access": {"status": "承認済み", "generation": 3},
        "snapshot-export": [{}] * 5,
        "current-export": [{}] * 4,
        "actual-decision-export": [{}],
    }
    audit_queries = dict.fromkeys(("combined-filter", "jst-boundary"), b"start=2026-12-02&end=2026-12-02")
    add_case(suite, operation_sample(audit_case, outputs=audit_outputs, queries=audit_queries))
    from packages.tools.testing.http_trace import SCOPE_BOUNDARY_CONTRACT

    event = {"kind": "閲覧", "trace": "synthetic-trace"}
    inquiry = {"reporter": "synthetic-auditor", "trace": "synthetic-trace", "status": "受付"}
    scope_outputs = {
        "self-history-normal": [event],
        "member-auditor-history": [event],
        "member-auditor-inquiry": inquiry,
        "member-auditor-inquiry-repeat": inquiry,
        "owner-work-attachment": b"abc",
        "different-actor-access-stage": {"author": "synthetic-other", "status": "承認待ち", "generation": 1},
    }
    scope_queries = {
        key: b"scope=organization"
        for key, operation in case_operations(SCOPE_BOUNDARY_CONTRACT).items()
        if operation.route[1].startswith("/api/activity") and key != "self-history-normal"
    }
    scope = operation_sample(SCOPE_BOUNDARY_CONTRACT, outputs=scope_outputs, queries=scope_queries)
    scope_case = add_case(suite, scope)
    # 自分だけの承認段階では拒否後の原本不変も必須。成功側の別主体検査だけでは代用できない。
    missing_scope = operation_sample(
        SCOPE_BOUNDARY_CONTRACT, outputs=scope_outputs, queries=scope_queries, missing="self-blocked-access-stage"
    )
    with expected_error(ValueError, match="操作別"):
        render(missing_scope, missing_scope["observation"])
    for name, size, change in (
        ("publication_control", 32, {"reopened-request": {"status": "承認待ち", "generation": 1}}),
        ("personal_draft_attachments", 20, {"read-cleared-files": {"draft": {"generation": 2}}}),
    ):
        node = "tests/test_governance.py::test_" + name
        assert node in targets and len(case_operations(node)) == size
        wrong = lifecycle_sample(node, substitute=change)
        with expected_error(ValueError, match="状態と世代|照会結果"):
            render(wrong, wrong["observation"])
        for key in case_operations(node):
            missing = lifecycle_sample(node, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(missing, missing["observation"])
    valid = add_case(suite, values)
    ElementTree.ElementTree(suite).write(junit)
    assert WITHDRAW_CASE in targets
    assert (
        response_matrix(spec, junit)[0][3]["201"]
        == {ACCESS_CASE, METADATA_CASE, SHELF_CASE, audit_case, SCOPE_BOUNDARY_CONTRACT} | targets
    )
    suite.remove(scope_case)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="different-actor-access-stage"):
        response_matrix(spec, junit)
    suite.append(scope_case)
    suite.remove(valid)
    # 同じPOST・201で検査式と応答ダイジェストが揃っても、初回と再申請の結果は交換できない。
    for change in (
        {"access-request": ACCESS_OUTPUTS["access-reapply"], "access-reapply": ACCESS_OUTPUTS["access-request"]},
        {"access-request": {"status": "承認待ち", "generation": True}},
        {"access-grant": {"status": "取消済み", "generation": 2}},
        {"access-revoke": {"status": "取消済み"}},
        {"access-reapply": []},
    ):
        wrong = operation_sample(ACCESS_CASE, outputs=ACCESS_OUTPUTS | change)
        with expected_error(ValueError, match="状態と世代"):
            render(wrong, wrong["observation"])
        invalid = add_case(suite, wrong)
        ElementTree.ElementTree(suite).write(junit)
        with expected_error(ValueError, match="状態と世代"):
            response_matrix(spec, junit)
        suite.remove(invalid)


def test_conflict_receipts_require_each_operation(tmp_path, expected_error):
    """同じ409を観測しただけでは合格にせず、同じ見た目の別経路と実行していない検査式を拒む。"""
    path = "/api/groups/{key}"
    spec = {"paths": {path: {"put": {"operationId": "edit_group", "responses": {"200": {}, "409": {}}}}}}
    suite = ElementTree.Element("testsuite")
    junit = tmp_path / "test.xml"
    add_case(suite, usage_sample(MOVE_CASE))

    login = f"tests/test_http_contracts.py::test_login_required[PUT-{path}]"
    add_case(suite, boundary_sample(login, ("PUT", path, 401), boundary_operations(login)["boundary"]))
    add_case(
        suite,
        {
            "nodeid": ["tests/test_demo.py::test_other_scenario"],
            "http_response": [json.dumps(("PUT", path, status)) for status in (200, 409)],
        },
    )
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="409: 操作別の競合検査が未実行"):
        response_matrix(spec, junit)

    actual = operation_sample(CONCURRENT_CASE, outputs={"empty-rules": []})
    full = add_case(suite, actual)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="200: 操作別の検査が未実行（update-leaders"):
        response_matrix(spec, junit)
    success = operation_sample(
        "tests/test_http_contracts.py::test_approval_and_review_contract",
        outputs={
            "update-leaders": {"generation": 2},
            "create-rule": {"id": "id", "project": "company", "author": "owner", "title": "title"},
        },
    )
    add_case(suite, success)
    include_model_cases(suite, "setup-remove")
    bulletin = {"count": 3, "sent": True}
    message = {"items": [{"id": "synthetic"}]}
    add_case(
        suite,
        operation_sample(
            "tests/test_governance.py::test_personal_notices",
            outputs={
                "bulletin-group": {"generation": 1},
                "bulletin-membership": {"generation": 2},
                "preview-bulletin": bulletin | {"sent": False},
                "send-bulletin": bulletin,
                "repeat-bulletin": bulletin,
                "before-send": {"items": []},
                "removed-recipient": {"items": []},
                "first-recipient": message,
                "second-recipient": message,
                "mark-read": message,
                "mark-read-again": message,
                "approval-notice": message,
                "read-approval-notice": message,
                "approval-stays-pending": message,
            },
        ),
    )
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="200: 操作別の検査が未実行（activity-roster"):
        response_matrix(spec, junit)
    add_case(suite, activity_sample())
    add_case(
        suite,
        operation_sample(
            WITHDRAW_CASE,
            outputs=WITHDRAW_OUTPUTS | {"reassigned-team-change": {"generation": 2}},
            inputs={"withdraw-access": {"expected": 1}},
        ),
    )
    ElementTree.ElementTree(suite).write(junit)
    assert {status for status in response_matrix(spec, junit)[0][3]} == {"200", "401", "409"}
    shown = "\n".join(render(actual, actual["observation"]))
    assert "古い世代の組織変更を拒む" in shown
    assert "synthetic-private" not in shown
    suite.remove(full)
    for change in (
        {"routes": {"group-conflict": ("PUT", "/api/metadata/{key}", 409)}},
        {"missing": "group-conflict"},
    ):
        invalid = add_case(suite, operation_sample(CONCURRENT_CASE, **change))
        ElementTree.ElementTree(suite).write(junit)
        with expected_error(ValueError, match="操作別の検査式と実測応答"):
            response_matrix(spec, junit)
        suite.remove(invalid)


@pytest.mark.parametrize("metric", ["covered_lines", "covered_branches"])
@pytest.mark.parametrize("package", ["backend", "infra"])
def test_package_coverage_gate(tmp_path, monkeypatch, expected_error, coverage_samples, metric, package):
    """基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。"""
    import json
    from pathlib import Path

    from packages.tools.testing.coverage_gate import coverage_inventory, coverage_report, unit_scope

    root = Path(__file__).resolve().parents[2]
    monkeypatch.chdir(tmp_path)
    Path("pyproject.toml").write_bytes((root / "pyproject.toml").read_bytes())
    Path("build").mkdir()
    modules = {"backend": "operations", "database": "store", "agent": "embeddings", "model": "decision"}
    files = {
        f"packages/{name}/src/{module}.py": {
            "summary": {"num_statements": 100, "covered_lines": 100, "num_branches": 100, "covered_branches": 100}
        }
        for name, module in modules.items()
    }
    infra = "packages/infra/app.py"
    backend = "packages/backend/src/operations.py"
    files[infra] = {"summary": files[backend]["summary"].copy()}
    pure = "packages/frontend/src/web_app/runtime/articles.py"
    runner = "packages/tools/testing/coverage_gate.py"
    for path in (pure, runner):
        files[path] = {"summary": files[backend]["summary"].copy()}
    for name in files:
        source = Path(name)
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("value = 1")
    data = Path("build/coverage.json")
    report = {"meta": {"branch_coverage": True}, "files": files}

    def write_report():
        data.write_text(
            json.dumps(report | {"files": {name: coverage_samples(row["summary"]) for name, row in files.items()}})
        )

    write_report()
    assert any("100.00％" in row for row in coverage_report())
    rows = coverage_report()
    assert any("frontend/ covered_lines 未計測" in row for row in rows)
    assert "## ブラウザー専用ファイルのCPython観測（全体下限の対象外）" in rows
    assert any(row.startswith("| frontend | C0（行） | 100 / 100 |") for row in rows)
    assert any(row.startswith("| tools | C1（分岐） | 100 / 100 |") for row in rows)
    selected = infra if package == "infra" else backend
    counts = files[selected]["summary"]
    counts[metric] = 90 if metric == "covered_lines" else 85
    write_report()
    assert any(f"{counts[metric]}.00％" in row for row in coverage_report())
    counts[metric] -= 1
    write_report()
    with expected_error(ValueError, match=package):
        coverage_report()
    counts[metric] = 0
    counts["num_statements" if metric == "covered_lines" else "num_branches"] = 0
    write_report()
    with expected_error(ValueError, match=f"{package}.*分母"):
        coverage_report()
    if package != "infra":
        return
    added_file = Path("packages/infra/unmeasured.py")
    added_file.write_text("value = 1")
    unit = Path("build/unit-coverage.json")
    unit.write_bytes(data.read_bytes())
    with expected_error(ValueError, match="infra/unmeasured.py"):
        coverage_report(unit)
    added_file.unlink()
    if metric == "covered_lines":
        check_lambda_build_measurements(expected_error)
        tool = "packages/tools/unexecuted.py"
        frontend = "packages/frontend/not_browser.py"
        for filename in (tool, frontend):
            source = Path(filename)
            source.parent.mkdir(parents=True, exist_ok=True)
            source.write_text("value = 1")
        files[tool] = {"summary": dict(num_statements=1, covered_lines=0, num_branches=0, covered_branches=0)}
        files[frontend] = {"summary": dict(num_statements=1, covered_lines=1, num_branches=0, covered_branches=0)}
        counts.update(files[backend]["summary"])
        write_report()
        with expected_error(ValueError, match="未分類ソース: packages/frontend/not_browser.py"):
            coverage_report()
        Path(frontend).unlink()
        valid_frontend = "packages/frontend/src/web_app/pages/reader.py"
        Path(valid_frontend).parent.mkdir(parents=True, exist_ok=True)
        Path(valid_frontend).write_text("value = 1")
        files[valid_frontend] = files.pop(frontend)
        write_report()
        rows = coverage_report()
        assert f"| `{tool}` | 0 / 1 | 分岐なし |" in rows
        assert f"| `{valid_frontend}` | 1 / 1 | 分岐なし |" in rows
        assert any("ブラウザー実測を含まない" in row for row in rows)
        assert f"| `{tool}` | 検査・生成処理の全体下限の対象・独立単体未登録 |" in rows
        assert any(row.startswith("| tools | C0（行） | 100 / 101 |") for row in rows)
        assert any("frontend/ covered_lines 1 / 1" in row for row in rows)
        assert any(row.startswith("| frontend | C0（行） | 100 / 100 |") for row in rows)
        with expected_error(ValueError, match="未登録の正本.*packages/tools/unexecuted.py"):
            coverage_report(require_registered=True)
        assert f"| `{valid_frontend}` | ブラウザー配布版の専用計測・CPython単体未登録 |" in rows
        for file, scope in (
            ("packages/frontend/src/web_app/pages/reader.py", "ブラウザー配布版の専用計測・CPython単体未登録"),
            ("packages/model/encoder/handler.py", "専用ロックでビルドするエンコーダーの単体計測"),
            ("packages/tools/build_lambda.py", "Lambda・DSQL Layerビルドの専用単体・実ビルド計測"),
            ("packages/tools/build_frontend.py", "画面配布・オフライン再生成CLIの専用計測"),
            ("packages/tools/ci/provenance.py", "配布・公開証跡の専用計測（別プロセス含む）"),
            ("packages/tools/ci/check_text.py", "Git検査・版互換CLIの専用計測（子プロセス含む）"),
            ("packages/tools/testing/version_compatibility.py", "Git検査・版互換CLIの専用計測（子プロセス含む）"),
            ("packages/backend/src/wiki.py", "単体下限の対象"),
            ("packages/model/src/spreadsheet_formula.py", "単体下限の対象・表計算の専用配布計測"),
            ("packages/model/src/spreadsheet_workbook.py", "表計算の専用配布計測・CPython単体未登録"),
            ("packages/model/src/spreadsheet_unknown.py", "製品パッケージの全体下限の対象・独立単体未登録"),
            (
                "packages/frontend/src/web_app/actions/markdown_import.py",
                "単体下限の対象・ブラウザー配布版の専用計測",
            ),
            ("packages/tools/testing/coverage_gate.py", "単体下限の対象"),
        ):
            assert unit_scope(file, coverage_inventory(True)) == scope
        from packages.tools.testing.coverage_gate import DEDICATED_COVERAGE

        for name in DEDICATED_COVERAGE:
            assert "専用" in unit_scope(name, coverage_inventory(True))
            assert "未登録" not in unit_scope(name, coverage_inventory(True))


def check_lambda_build_measurements(expected_error):
    from copy import deepcopy

    from packages.tools.testing.lambda_build_coverage import ENTRY, classify

    limits = {"line": 90, "branch": 85}
    measured = {
        "summary": {"covered_lines": 8, "num_statements": 10, "covered_branches": 9, "num_branches": 10},
        "executed_lines": list(range(1, 9)),
        "missing_lines": [9, 10],
        "excluded_lines": [],
        "executed_branches": [[n, n + 1] for n in range(1, 10)],
        "missing_branches": [[10, -1]],
    }
    report = {"meta": {"branch_coverage": True}, "files": {ENTRY: measured}}
    results = classify(report, limits)
    assert results["line"]["passed"] is False and results["line"]["missing"] == [9, 10]
    assert results["branch"]["passed"] is True
    with expected_error(ValueError, match="分岐測定"):
        classify({**report, "meta": {"branch_coverage": False}}, limits)
    foreign = deepcopy(measured)
    foreign["executed_lines"] = list(range(1, 101))
    foreign["missing_lines"] = []
    foreign["summary"].update(covered_lines=100, num_statements=100)
    helper = "packages/backend/src/workflow.py"
    with expected_error(ValueError, match="範囲|対象外"):
        classify({**report, "files": {ENTRY: measured, helper: foreign}}, limits)
    with expected_error(ValueError, match="欠落"):
        classify({**report, "files": {helper: foreign}}, limits)
    corrupted = deepcopy(report)
    corrupted["files"][ENTRY]["missing_branches"] = []
    with expected_error(ValueError, match="計測明細と件数"):
        classify(corrupted, limits)


def test_masked_http_trace(expected_error, tmp_path):
    """複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。"""
    import json

    from packages.tools.testing.http_trace import render, trace

    routes = [
        ["POST", "/api/search", 200],
        ["POST", "/api/search", 409],
        ["GET", "/api/documents/{key}/attachments/{name}", 200],
        ["DELETE", "/api/documents/{key}", 204],
        *(["GET", "/api/documents/{key}", status] for status in (401, 403, 404)),
    ]
    secret = b'{"title":"secret","cookie":"secret","access_token":"secret","generation":2}'
    restricted = '{"id":"secret-id","status":"公開済み","total":78421}'.encode()
    data = [
        trace(1, routes[0], secret, b'{"count":4}', False),
        trace(2, routes[1], secret, secret, False),
        trace(3, routes[2], b"", b"secret", True),
        trace(4, routes[3], b"", b"", False),
        *(trace(index, route, b"", restricted, False) for index, route in enumerate(routes[4:], 5)),
    ]
    values = {"http_response": list(map(json.dumps, routes)), "http_trace": data}
    observations = ["L2 response.status_code == 409 → 409 == 409"]
    body = " ".join(render(values, observations))
    assert "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == len(routes)
    assert "実測 HTTP 200" in body and '"count": 4' in body
    assert "実測 HTTP 409" in body and '"generation": 2' in body
    assert "実測 HTTP 204" in body and '"空"' in body
    assert body.count("応答本文：非掲載") == 3 and "公開済み" not in body and "78421" not in body
    for index, replacement, reason in (
        (0, "添付 6 bytes", "添付の要約"),
        (2, [], "添付の要約"),
        (3, [], "本文なし"),
    ):
        changed = list(data)
        changed[index] = json.dumps({**json.loads(data[index]), "output": replacement})
        with expected_error(ValueError, match=reason):
            render({**values, "http_trace": changed}, observations)
    for index, status in enumerate((401, 403, 404), 4):
        entry = json.loads(data[index])
        assert f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載"
        entry["output"] = {"status": "公開済み", "total": 78421}
        changed = list(data)
        changed[index] = json.dumps(entry)
        with expected_error(ValueError, match="拒否応答の本文"):
            render({**values, "http_trace": changed}, observations)
    for changed in [data[::-1], data[:1], [data[0].replace("非表示", "secret"), *data[1:]]]:
        with expected_error(ValueError):
            render({**values, "http_trace": changed}, observations)
    with expected_error(ValueError):
        render(values, [])

    review_route = ["POST", "/api/rules/{key}/reviews", 201]
    review = b'{"verdict":"OK","trace":[{"evidence":{"revision":"secret-id","section":1,"quote":"secret-text"}}]}'
    record = trace(1, review_route, b"", review, False)
    review_values = {"http_response": [json.dumps(review_route)], "http_trace": [record]}
    review_report = "\n".join(render(review_values, observations))
    assert '"verdict": "OK"' in review_report and '"section": 1' in review_report
    assert "secret-id" not in review_report and "secret-text" not in review_report
    with expected_error(ValueError, match="許可していない内容"):
        render({**review_values, "http_trace": [record.replace('"OK"', '"secret-verdict"')]}, observations)

    check_period_evidence(expected_error)
    check_withdrawal_and_audit(expected_error, tmp_path / "post.xml")
    check_business_posts(expected_error, tmp_path / "created.xml")
    check_operation_evidence(expected_error)
    check_directory_transfers(expected_error)
    check_access_evidence(expected_error, tmp_path / "access.xml")
    check_concurrent_trace()
    check_model_setup(expected_error)

    junit = tmp_path / "summaries.xml"
    # 操作とダイジェストがそろっても、別の合成添付や空でない一覧の要約では合格にしない。
    check_contract_samples(expected_error)
    original = "tests/test_http_contracts.py::test_openapi_boundaries"
    for node, outputs, key, other, expected, reason in (
        (
            original,
            contract_revision_example(),
            "download-original-attachment",
            b"x" * 35,
            "添付 3 bytes",
            "添付サイズ",
        ),
        (ACCESS_CASE, ACCESS_OUTPUTS, "access-download", b"abc", "添付 35 bytes", "添付サイズ"),
        (ACCESS_CASE, ACCESS_OUTPUTS, "access-search-empty", None, "0 件", "空の一覧"),
        (CONCURRENT_CASE, {"empty-rules": []}, "empty-rules", [{}], "0 件", "空の一覧"),
    ):
        correct = operation_sample(node, outputs=outputs)
        proof = "\n".join(render(correct, correct["observation"]))
        assert f"期待 {expected} ／ 実測 {expected}" in proof
        wrong = operation_sample(node, outputs=outputs | {key: other})
        with expected_error(ValueError, match=reason):
            render(wrong, wrong["observation"])
        suite = ElementTree.Element("testsuite")
        add_case(suite, wrong)
        ElementTree.ElementTree(suite).write(junit)
        with expected_error(ValueError, match=reason):
            response_matrix({"paths": {}}, junit)


def contract_revision_example():
    return {
        "revision-group": {"leaders": ["owner"], "members": [], "generation": 1},
        "revision-document": {"draft": None, "published": None, "sequence": 1},
        **{
            key: {"detail": [{"type": "example"}]}
            for key in ("title-empty", "title-long", "sections-empty", "duplicate-name", "encoding", "text-limit")
        },
        "publish-valid-revision": {"sequence": 2, "published": "example", "draft": None},
        "download-original-attachment": b"abc",
    }


def check_contract_samples(expected_error):
    from packages.tools.testing.http_trace import INPUT_CONTRACT, REVISION_CONTRACT, SHAPE_CONTRACT

    group = {"leaders": ["manager"], "members": [], "generation": 1}
    preview = {"generation": 1, "groups": []}
    thread = {"id": "record", "trace": "number", "status": "受付"}
    valid = {
        "destination-group": group,
        "transfer-group": group,
        "preview-transfer": preview,
        "preview-delete": preview,
        "preview-null": preview,
        "move-project": {"id": "move"},
        "question": {"answer": "none", "citations": [], "status": "根拠不足", "request_id": "number"},
        "open-thread": thread,
        "contract-take": thread | {"answer": None, "generation": 1},
        "contract-answer": thread | {"answer": "text", "generation": 2},
        "contract-confirm": thread | {"answer": "text", "generation": 3},
    }
    for key, operation in case_operations(INPUT_CONTRACT).items():
        if operation.route[2] == 422:
            valid[key] = {"detail": [{}]}
    inputs = {
        key: {"expected": n} for n, key in enumerate(("contract-take", "contract-answer", "contract-confirm"))
    }
    for node, expected, size in (
        (REVISION_CONTRACT, contract_revision_example(), 10),
        (SHAPE_CONTRACT, {}, 3),
        (INPUT_CONTRACT, valid, 20),
    ):
        data = operation_sample(node, outputs=expected, inputs=inputs)
        assert len(data["http_trace"]) == size
        render(data, data["observation"])
        for key in case_operations(node):
            missing = operation_sample(node, outputs=expected, inputs=inputs, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(missing, missing["observation"])
    for change in (
        {"preview-transfer": {"generation": True, "groups": []}},
        {"null-parent-commit": {"detail": []}},
        {"question": valid["question"] | {"citations": [{}]}},
        {"contract-confirm": valid["contract-answer"]},
    ):
        mismatch = operation_sample(INPUT_CONTRACT, outputs=valid | change, inputs=inputs)
        with expected_error(ValueError, match="応答要約"):
            render(mismatch, mismatch["observation"])


def check_model_setup(expected_error):
    node = "tests/test_model_authorization.py::test_attachment_revocation_window"
    data = lifecycle_sample(node)
    keys = [json.loads(text)["key"] for text in data["http_assertion"]]
    assert keys == [
        "setup-audience",
        "setup-editors",
        "setup-document",
        "setup-draft",
        "setup-publish",
        "setup-request",
        "setup-grant",
        "before-download",
        "window-revoke",
        "after-download",
    ]
    assert len(render(data, data["observation"])) > 0
    for key in keys:
        missing = lifecycle_sample(node, missing=key)
        with expected_error(ValueError, match="操作別"):
            render(missing, missing["observation"])
    # 公開先と編集組織の作成は同一経路・同一ステータスでも交換できない。
    receipts = data["http_assertion"]
    for changed in (receipts[1:], [receipts[0], *receipts], [receipts[1], receipts[0], *receipts[2:]]):
        with expected_error(ValueError, match="操作別"):
            render(data | {"http_assertion": changed}, data["observation"])

    # ダイジェストだけを再計算しても、別の準備状態は成功にしない。
    wrong = lifecycle_sample(node)
    idx = 4
    actual = json.loads(wrong["http_trace"][idx])
    actual["output"]["sequence"] = 4
    changed = json.dumps(actual)
    wrong["http_trace"][idx] = changed
    receipt = json.loads(wrong["http_assertion"][idx])
    wrong["http_assertion"][idx] = json.dumps(receipt | {"digest": digest(changed)})
    with expected_error(ValueError, match="準備操作の結果"):
        render(wrong, wrong["observation"])

    from packages.tools.testing.http_trace import MODEL_SUITE, WINDOW_CASES

    assert len(WINDOW_CASES) == 19 and sum(map(len, WINDOW_CASES.values())) == 39
    for target, operations in WINDOW_CASES.items():
        sample = lifecycle_sample(target)
        render(sample, sample["observation"])
        for key in operations:
            incomplete = lifecycle_sample(target, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(incomplete, incomplete["observation"])
    # 受領証と要約のダイジェストが一致しても、世代・件数・版・節の取り違えは認めない。
    for test, substitute in (
        (
            "search_revocation_projection",
            {"public-doc": {"sequence": True, "draft": None, "published": None, "steps": []}},
        ),
        (
            "search_revocation_projection",
            {"before": [{"document": "d", "revision": "r", "number": 2, "section": 1}]},
        ),
        (
            "search_revocation_projection",
            {"after-1": {"id": "r", "document": "d", "status": "公開済み", "number": 1}},
        ),
        ("attachment_revocation_window", {"before-download": b"xx"}),
        ("attachment_revocation_window", {"window-revoke": {"status": "承認済み", "generation": 2}}),
        (
            "answer_candidate_boundary",
            {
                "filtered-answer": {
                    "status": "引用",
                    "citations": [{"document": "d", "revision": "r", "number": 2, "section": True}],
                }
            },
        ),
        ("revocation_during_read[transfer-answers]", {"window-read": {"status": "引用", "citations": []}}),
        ("revocation_during_read[unchanged-search]", {"window-read": []}),
    ):
        wrong = lifecycle_sample(MODEL_SUITE + test, substitute=substitute)
        with expected_error(ValueError, match="閲覧操作|引用の状態"):
            render(wrong, wrong["observation"])

    from packages.tools.testing.http_trace import DECISIONS

    for node, (first, _) in DECISIONS.items():
        data = lifecycle_sample(node)
        render(data, data["observation"])
        wrong = lifecycle_sample(node, retry=first is False)
        with expected_error(ValueError, match="再送"):
            render(wrong, wrong["observation"])
        for key in ("decision-commit", "decision-conflict", "decision-retry"):
            missing = lifecycle_sample(node, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(missing, missing["observation"])


def check_business_posts(expected_error, junit):
    portal = "tests/test_api.py::test_portal_journey"
    for change in (
        {"create-blank": {"published": None, "sequence": 1}},
        {"create-blank": {"draft": None, "published": None, "sequence": True}},
        {"cited-answer": {"status": "引用", "answer": "synthetic-answer", "citations": []}},
    ):
        bad = operation_sample(portal, outputs=portal_responses() | change)
        with expected_error(ValueError, match="POST"):
            render(bad, bad["observation"])
    unknown = "/api/demo"
    suite = ElementTree.Element("testsuite")
    login = f"tests/test_http_contracts.py::test_login_required[POST-{unknown}]"
    add_case(suite, boundary_sample(login, ("POST", unknown, 401), boundary_operations(login)["boundary"]))
    add_case(
        suite,
        {"nodeid": ["tests/test_demo.py::test_unmapped"], "http_response": [json.dumps(["POST", unknown, 201])]},
    )
    ElementTree.ElementTree(suite).write(junit)
    spec = {"paths": {unknown: {"post": {"operationId": "demo", "responses": {"201": {}}}}}}
    with expected_error(ValueError, match="201: 操作別の代表検査が未登録"):
        response_matrix(spec, junit)
    path = "/api/invitations"
    node = "tests/test_governance.py::test_directory_invitation"
    invited = {"id": "synthetic-ref", "name": "synthetic-name"}
    outputs = {"invite": invited, "repeat-invite": invited, "invited-member": [invited, invited]}
    sample = operation_sample(node, outputs=outputs)
    assert "synthetic-name" not in str(render(sample, sample["observation"]))
    spec = {"paths": {path: {"post": {"operationId": "invite", "responses": {"201": {}}}}}}
    suite = ElementTree.Element("testsuite")
    login = f"tests/test_http_contracts.py::test_login_required[POST-{path}]"
    add_case(suite, boundary_sample(login, ("POST", path, 401), boundary_operations(login)["boundary"]))
    add_case(
        suite, {"nodeid": ["tests/test_demo.py::test_only"], "http_response": [json.dumps(["POST", path, 201])]}
    )
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="201: 操作別"):
        response_matrix(spec, junit)
    add_case(suite, sample)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="invite-normal"):
        response_matrix(spec, junit)
    add_case(suite, directory_boundary_sample())
    ElementTree.ElementTree(suite).write(junit)
    assert node in response_matrix(spec, junit)[0][3]["201"]
    for path, field, value in (
        ("/api/bulletins", "sent", False),
        ("/api/organization-changes/preview", "sole", ["secret"]),
    ):
        result = trace(1, ("POST", path, 200), b"", json.dumps({field: value}).encode(), False)
        assert "secret" not in result and json.loads(result)["post_fact"] == (False if field == "sent" else 1)
        sample = operation_sample(portal, outputs=portal_responses())
        record = json.loads(sample["http_trace"][0]) | {"post_fact": json.loads(result)["post_fact"]}
        recorded = json.dumps(record)
        sample["http_trace"][0] = recorded
        sample["http_assertion"][0] = json.dumps(
            json.loads(sample["http_assertion"][0]) | {"digest": digest(recorded)}
        )
        with expected_error(ValueError, match="許可していない POST"):
            render(sample, sample["observation"])


def check_withdrawal_and_audit(expected_error, junit):
    def receipt(name, key, generation, output):
        node = f"tests/test_governance.py::test_{name}_withdrawal"
        outputs = WITHDRAW_OUTPUTS if node == WITHDRAW_CASE else {}
        return operation_sample(node, outputs=outputs | {key: output}, inputs={key: {"expected": generation}})

    for name, key, generation, output, bad in (
        (
            "access",
            "withdraw-access",
            1,
            {"status": "取下げ", "generation": 2, "author": "synthetic-owner"},
            {"status": "承認待ち"},
        ),
        (
            "publication",
            "withdraw-publication",
            2,
            {"draft": None, "published": None, "sequence": 3},
            {"published": "synthetic-id"},
        ),
    ):
        sample = receipt(name, key, generation, output)
        lines = render(sample, sample["observation"])
        summary = "取下げ（世代 2）" if name == "access" else "更新番号：期待 3 ／ 実測 3"
        assert summary in str(lines) and "synthetic-owner" not in str(lines)
        for wrong in (receipt(name, key, generation, output | bad), receipt(name, key, generation + 1, output)):
            with expected_error(ValueError, match="取下げ|状態と世代"):
                render(wrong, wrong["observation"])
        with expected_error(ValueError, match="操作別"):
            render(sample, sample["observation"][:-1])

    for node, size, outputs, inputs in (
        (METADATA_CASE, 18, METADATA_OUTPUTS, {}),
        (ACCESS_CASE, 19, ACCESS_OUTPUTS, {}),
        (WITHDRAW_CASE, 29, WITHDRAW_OUTPUTS, {"withdraw-access": {"expected": 1}}),
        (
            "tests/test_governance.py::test_publication_withdrawal",
            18,
            {"withdraw-publication": {"draft": None, "published": None, "sequence": 3}},
            {"withdraw-publication": {"expected": 2}},
        ),
    ):
        assert len(case_operations(node)) == size
        for key in case_operations(node):
            missing = operation_sample(node, outputs=outputs, inputs=inputs, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(missing, missing["observation"])
    swapped = WITHDRAW_OUTPUTS | {"after-rejection": WITHDRAW_OUTPUTS["resubmit-access"]}
    changed = operation_sample(WITHDRAW_CASE, outputs=swapped, inputs={"withdraw-access": {"expected": 1}})
    with expected_error(ValueError, match="状態と世代"):
        render(changed, changed["observation"])

    node = "tests/test_governance.py::test_usage_and_audit_export"
    for target, count in ((USAGE_CASE, 32), (MOVE_CASE, 21)):
        assert len(case_operations(target)) == count
        valid = usage_sample(target)
        render(valid, valid["observation"])
        for key, op in case_operations(target).items():
            incomplete = usage_sample(target, missing=key)
            with expected_error(ValueError, match="操作別"):
                render(incomplete, incomplete["observation"])
            if op.audit_period:
                incomplete = usage_sample(target, remove_period=key)
                with expected_error(ValueError, match="監査出力の期間"):
                    render(incomplete, incomplete["observation"])
    for target, change in (
        (USAGE_CASE, {"retained-export": [{}]}),
        (USAGE_CASE, {"exclude-paused": [{}]}),
        (MOVE_CASE, {"retained-audit": [{}] * 4}),
    ):
        changed = usage_sample(target, substitute=change)
        with expected_error(ValueError, match="照会結果"):
            render(changed, changed["observation"])
    sample = usage_sample(node, remove_period="future-audit")
    with expected_error(ValueError, match="監査出力の期間"):
        render(sample, sample["observation"])
    path = "/api/audit-export"
    spec = {"paths": {path: {"post": {"operationId": "audit_export", "responses": {"200": {}}}}}}
    suite = ElementTree.Element("testsuite")
    login = f"tests/test_http_contracts.py::test_login_required[POST-{path}]"
    add_case(suite, boundary_sample(login, ("POST", path, 401), boundary_operations(login)["boundary"]))
    add_case(
        suite, {"nodeid": ["tests/test_demo.py::test_only"], "http_response": [json.dumps(["POST", path, 200])]}
    )
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="future-audit"):
        response_matrix(spec, junit)
    correct = usage_sample(node)
    add_case(suite, correct)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="snapshot-export"):
        response_matrix(spec, junit)
    snapshot_node = "tests/test_governance.py::test_audit_scope_snapshot"
    snapshot = operation_sample(
        snapshot_node,
        outputs={"snapshot-export": [{}] * 5, "current-export": [{}] * 4},
        queries={key: b"start=2026-12-02&end=2026-12-02" for key in ("combined-filter", "jst-boundary")},
    )
    add_case(suite, snapshot)
    ElementTree.ElementTree(suite).write(junit)
    assert {node, snapshot_node} <= response_matrix(spec, junit)[0][3]["200"]


def check_period_evidence(expected_error):
    import json

    from packages.tools.testing.http_trace import render, trace

    start, end = "2026-12-01", "2026-12-14"
    usage = ["GET", "/api/usage", 200]
    audit = ["POST", "/api/audit-export", 200]
    denied = ["GET", "/api/usage", 403]
    search = ["GET", "/api/documents", 200]
    routes = usage, audit, denied, search, usage
    query = b"start=2026%2D12%2D01&end=2026-12-14&trace=trace-secret&query=search-secret"
    requests = [trace(i, route, b"", b"[]", False, query=query) for i, route in enumerate(routes[:4], 1)]
    requests.append(trace(5, usage, b"", b"[]", False, query=b"start=2026-02-31&end=token-secret"))
    values = {"http_response": list(map(json.dumps, routes)), "http_trace": requests}
    observations = ["L2 observed_status == 200 → 200 == 200"]
    body = "\n".join(render(values, observations))
    suffix = f"?end={end}&start={start}"
    assert f'curl -i -X GET "$BASE_URL/api/usage{suffix}"' in body
    assert f'curl -i -X POST "$BASE_URL/api/audit-export{suffix}"' in body
    assert body.count(suffix) == 2 and body.count('curl -i -X GET "$BASE_URL/api/usage"') == 2
    assert "secret" not in body and all("secret" not in row for row in requests)
    for index, period in [(0, {"start": "token-secret"}), (0, {"trace": start}), (2, {"start": start})]:
        altered = requests.copy()
        altered[index] = json.dumps(json.loads(altered[index]) | {"period": period})
        with expected_error(ValueError, match="期間だけ"):
            render({**values, "http_trace": altered}, observations)


def check_directory_transfers(expected_error):
    from packages.tools.testing.http_trace import ROLE_CASE, transfer_order

    groups = {key: {"generation": 1} for key in ("role-first", "role-second", "role-source")}
    groups.update({key: {"auditor": False} for key in ("role-after-grant", "role-after-revoke")})
    sample = operation_sample(ROLE_CASE, outputs=groups)
    operations = case_operations(ROLE_CASE)
    traces = sample["http_trace"]
    assert list(transfer_order(operations, traces)) == list(operations)
    reverse = [*traces[:-2], traces[-1], traces[-2]]
    assert list(transfer_order(operations, reverse)) == [*list(operations)[:-2], "role-conflict", "role-moved"]
    assert list(operations)[-2:] == ["role-moved", "role-conflict"]
    for invalid in (traces[:-1], traces[:-1] + [traces[-2]], traces[:-2] + [traces[-1]] * 2, traces[:-1] + ["[]"]):
        with expected_error(ValueError, match="移管|組織変更"):
            transfer_order(operations, invalid)
    for key in ("role-previous-submit", "role-moved", "role-conflict"):
        missing = operation_sample(ROLE_CASE, outputs=groups, missing=key)
        with expected_error(ValueError, match="操作別"):
            render(missing, missing["observation"])
    swapped = sample["http_assertion"].copy()
    swapped[-2], swapped[-1] = swapped[-1], swapped[-2]
    with expected_error(ValueError, match="操作別"):
        render(sample | {"http_assertion": swapped}, sample["observation"])


def check_operation_evidence(expected_error):
    node = CONCURRENT_CASE
    registered = case_operations(node)
    keys = list(registered)
    final = keys[-1]
    routes = [registered[key].route for key in [*keys[:-1], final, final]]
    early = len(routes) - 1
    bodies = [
        b"[]" if route == registered["empty-rules"].route else b'{"detail":"synthetic-body"}' for route in routes
    ]
    traces = [trace(n, route, b"", content, False) for n, (route, content) in enumerate(zip(routes, bodies), 1)]
    receipts = [
        dict(
            key=key,
            number=n,
            digest=digest(traces[n - 1]),
            status=routes[n - 1][2],
            predicate=True,
            assertions=registered[key].assertions,
        )
        for key, n in zip(keys, [*range(1, early), early + 1], strict=True)
    ]
    values = {"nodeid": [node], "http_response": list(map(json.dumps, routes)), "http_trace": traces}
    observations = [
        f"L{20 + index} {expression} → true [HTTP {receipt['number']}]"
        for receipt in receipts
        for index, expression in enumerate(receipt["assertions"])
    ]
    values["http_assertion"] = list(map(json.dumps, receipts))
    text = "\n".join(render(values, observations))
    lines = [line for line in text.splitlines() if line.startswith("- 検査式 ")]
    assert text.count("目的：") == len(keys) and len(lines) == 2 * len(keys), "操作と検査の対応"
    assert all("期待" in line and "実測" in line for line in lines)
    assert "規程がない状態を照会する" in text and "curl -i -X GET" in text and "[]" in text
    assert text.index("規程を承認する") < text.index("再承認が競合で拒否されることを確認する")
    assert "synthetic-body" not in text
    for invalid in (
        [],
        receipts[:-1],
        [*receipts[:-1], {**receipts[-1], "number": early}],
        [*receipts[:-1], {**receipts[-1], "number": early, "digest": digest(traces[early - 1])}],
        [*receipts[:-1], {**receipts[-1], "digest": receipts[1]["digest"]}],
        [*receipts[:-1], {**receipts[-1], "predicate": 1}],
        [*receipts[:-1], {**receipts[-1], "predicate": False}],
        [*receipts[:-1], {**receipts[-1], "assertions": ["predicate"]}],
    ):
        with expected_error(ValueError, match="操作別"):
            render({**values, "http_assertion": list(map(json.dumps, invalid))}, observations)

    for invalid_observations in (
        observations[:-1],
        [*observations, observations[-1]],
        [*observations, f"L30 predicate → true [HTTP {early}]"],
    ):
        with expected_error(ValueError, match="操作別"):
            render(values, invalid_observations)
    with expected_error(ValueError, match="別ケース"):
        render({**values, "nodeid": ["tests/test_demo.py::test_other"], "http_assertion": []}, observations)


def check_concurrent_trace():
    import asyncio
    import json
    from collections import defaultdict
    from types import SimpleNamespace

    from packages.tools.testing.http_trace import observe, render

    async def parallel():
        first_started, second_finished = asyncio.Event(), asyncio.Event()
        properties = []

        async def synthetic(scope, receive, send):
            status = scope["status"]
            scope["route"] = SimpleNamespace(path_format="/api/rules/{key}/approve")
            await send({"type": "http.response.start", "status": status})
            if status == 200:
                first_started.set()
                await second_finished.wait()
            await send({"type": "http.response.body", "body": b"[]"})

        async def send(_):
            pass

        observed = observe(synthetic, properties)
        first = asyncio.create_task(observed({"method": "POST", "status": 200}, None, send))
        await first_started.wait()
        await observed({"method": "POST", "status": 409}, None, send)
        second_finished.set()
        await first
        values = defaultdict(list)
        for key, value in properties:
            values[key].append(value)
        return values

    values = asyncio.run(parallel())
    responses = [json.loads(item)[2] for item in values["http_response"]]
    traces = [json.loads(item)["route"][2] for item in values["http_trace"]]
    assert responses == traces == [409, 200], "並行の同一応答"
    result = "\n".join(render(values, ["L20 actual == expected → True"]))
    assert result.index("実測 HTTP 409") < result.index("実測 HTTP 200")


def test_negative_http_receipts_are_independent(expected_error, monkeypatch):
    """OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。"""
    from copy import deepcopy

    from packages.backend.src.api import app
    from packages.tools.testing.http_contracts import missing_negative_receipts, negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, PARAMETER_CONTRACT

    spec = app.openapi()
    expected = negative_operations(spec)
    checked = deepcopy(expected)
    assert missing_negative_receipts(expected, checked) == []
    for status in (401, 403, 404, 409, 422, 503):
        route = next(
            route
            for route, keys in expected.items()
            if route[2] == status and (status != 422 or any(node == PARAMETER_CONTRACT for node, _ in keys))
        )
        node, key = sorted(expected[route])[0]
        broken = deepcopy(checked)
        broken[route].remove((node, key))
        [missing] = missing_negative_receipts(expected, broken)
        assert missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）"

    wrong = deepcopy(spec)
    wrong["paths"]["/api/invitations"]["post"]["responses"].pop("503")
    with expected_error(ValueError, match="OpenAPIに拒否応答がありません: POST /api/invitations → 503"):
        negative_operations(wrong)
    wrong = deepcopy(spec)
    rows = wrong["paths"]["/api/documents"]["get"]["parameters"]
    limit = next(row for row in rows if row["name"] == "limit")
    limit["schema"]["anyOf"][0]["maximum"] = 101
    with expected_error(ValueError, match="URL入力制約と境界検査の差分"):
        negative_operations(wrong)
    wrong = deepcopy(spec)
    wrong["paths"]["/api/activity"]["get"]["parameters"].clear()
    with expected_error(ValueError, match="URL入力制約と境界検査の差分"):
        negative_operations(wrong)
    from packages.tools.testing.http_trace import ALL_BROWSER_PROOF, ALL_FAILURE, ALL_STOPPED
    from packages.tools.testing.request_contract import operation_key

    for code, node in ((403, ALL_STOPPED), (500, ALL_FAILURE)):
        with monkeypatch.context() as isolated:
            isolated.setitem(
                CASE_OPERATIONS,
                node,
                {
                    k: op
                    for k, op in CASE_OPERATIONS[node].items()
                    if k != operation_key("GET", "/api/profile", code)
                },
            )
            with expected_error(ValueError, match="共通HTTP拒否検査が未登録"):
                negative_operations(spec)
    for mode in ("missing-cookie", "mismatched-cookie"):
        key = operation_key("GET", "/api/profile", 401) + ":" + mode
        with monkeypatch.context() as isolated:
            isolated.setitem(
                CASE_OPERATIONS,
                ALL_BROWSER_PROOF,
                {k: op for k, op in CASE_OPERATIONS[ALL_BROWSER_PROOF].items() if k != key},
            )
            with expected_error(ValueError, match="ブラウザー証明の拒否検査が未登録"):
                negative_operations(spec)
    # 旧6経路のうち閲覧申請の422は、申請者自身しか承認できない実操作で測定済みとなった。
    # 残る5宣言と新しく独立測定した1経路を区別し、どちらの台帳欠落も拒否する。
    from packages.tools.testing.http_trace import SCOPE_BOUNDARY_CONTRACT
    from packages.tools.testing.request_contract import DECLARED_ONLY_422, unmeasured_reason

    assert DECLARED_ONLY_422 == {
        ("GET", "/api/documents/{key}/personal-draft"),
        ("GET", "/api/documents/{key}/versions"),
        ("PUT", "/api/messages/{key}/read"),
        ("POST", "/api/rules/{key}/approve"),
        ("GET", "/api/reviews/{key}"),
    }
    route = ("POST", "/api/documents/{key}/access-requests", 422)
    measured = (SCOPE_BOUNDARY_CONTRACT, "self-blocked-access-stage")
    assert measured in expected[route] and route[:2] not in DECLARED_ONLY_422
    broken = deepcopy(checked)
    broken[route].remove(measured)
    assert missing_negative_receipts(expected, broken) == [
        f"POST {route[1]} → 422: 操作別の拒否・境界検査が未実行（{measured[1]}：{measured[0]}）"
    ]
    assert "個別422は未実測" in unmeasured_reason("GET", "/api/documents/{key}/versions", "422")
    changed = deepcopy(spec)
    changed["paths"]["/api/documents/{key}/versions"]["get"]["parameters"][0]["schema"]["maxLength"] = 32
    with expected_error(ValueError, match="422の宣言のみの経路に入力制約の変更|URL入力制約"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["paths"]["/api/profile"]["put"]["requestBody"]["content"]["application/json"]["schema"]["$ref"] = (
        "#/components/schemas/MetadataField"
    )
    with expected_error(ValueError, match="公開HTTP操作・入力の母集団差分"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["security"] = [{"accessToken": []}, {"browserSession": []}]
    with expected_error(ValueError, match="認証資格情報を同時に必要"):
        negative_operations(changed)

    from packages.tools.testing.http_trace import (
        BODY_FIELD_BOUNDARIES,
        NATIVE_BODY_CONTRACT,
        POSITIVE_CONTRACT,
        TARGET_CONTRACT,
    )
    from packages.tools.testing.request_contract import validation_body

    valid_error = {
        "detail": [{"loc": ["body", "items", 0], "type": "value_error", "msg": "境界", "ctx": {}, "input": ""}]
    }
    assert validation_body(valid_error)
    for invalid in (
        "not an object",
        {"detail": []},
        {"detail": valid_error["detail"], "other": True},
        {"detail": [{"loc": ["body", True], "type": "value_error", "msg": "境界"}]},
        {"detail": [{"loc": ["body"], "type": 1, "msg": "境界"}]},
        {"detail": [{"loc": ["body"], "type": "value_error", "msg": "", "extra": True}]},
    ):
        assert not validation_body(invalid)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["ValidationError"]["additionalProperties"] = True
    with expected_error(ValueError, match="HTTPエラー本文"):
        negative_operations(changed)
    for key, message in (
        (operation_key("GET", "/api/reviews/{key}", 404), "対象404の拒否検査が未登録"),
        ("stale-preview", "承認経路試行の競合検査が未登録"),
    ):
        with monkeypatch.context() as isolated:
            isolated.setitem(
                CASE_OPERATIONS,
                TARGET_CONTRACT,
                {k: op for k, op in CASE_OPERATIONS[TARGET_CONTRACT].items() if k != key},
            )
            with expected_error(ValueError, match=message):
                negative_operations(spec)

    changed = deepcopy(spec)
    inquiry = changed["paths"]["/api/activity/{trace}/inquiries"]["post"]
    inquiry["parameters"] = [row for row in inquiry["parameters"] if row["in"] != "header"]
    with expected_error(ValueError, match="回答問い合わせの証明ヘッダー"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["paths"]["/api/activity/{trace}/inquiries"]["post"]["x-answer-proof"]["invalid_status"] = 422
    with expected_error(ValueError, match="回答問い合わせの証明ヘッダー"):
        negative_operations(changed)
    with monkeypatch.context() as isolated:
        node = "tests/test_governance.py::test_answer_handoff_requires_owner"
        isolated.setitem(
            CASE_OPERATIONS, node, {k: op for k, op in CASE_OPERATIONS[node].items() if k != "handoff-empty-proof"}
        )
        with expected_error(ValueError, match="回答問い合わせの証明境界が未登録"):
            negative_operations(spec)

    changed = deepcopy(spec)
    changed["components"]["schemas"]["Revision"]["required"].remove("title")
    with expected_error(ValueError, match="本文入力の必須項目"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["Section"]["properties"]["text"]["maxLength"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["Query"]["properties"]["query"].pop("pattern")
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        negative_operations(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["ApprovalStage"]["properties"]["id"]["pattern"] = ".*"
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        negative_operations(changed)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            NATIVE_BODY_CONTRACT,
            {
                k: op
                for k, op in CASE_OPERATIONS[NATIVE_BODY_CONTRACT].items()
                if k != "personal-draft-normalized-byte-over"
            },
        )
        with expected_error(ValueError, match="表計算のHTTP境界検査が未登録"):
            negative_operations(spec)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            POSITIVE_CONTRACT,
            {k: op for k, op in CASE_OPERATIONS[POSITIVE_CONTRACT].items() if k != "contact-true"},
        )
        with expected_error(ValueError, match="正常側・連絡先照合のHTTP検査が未登録"):
            negative_operations(spec)
    with monkeypatch.context() as isolated:
        key = next(iter(CASE_OPERATIONS[BODY_FIELD_BOUNDARIES]))
        isolated.setitem(
            CASE_OPERATIONS,
            BODY_FIELD_BOUNDARIES,
            {k: op for k, op in CASE_OPERATIONS[BODY_FIELD_BOUNDARIES].items() if k != key},
        )
        with expected_error(ValueError, match="本文入力の境界検査が未登録"):
            negative_operations(spec)

    removed = next(
        key for key, operation in CASE_OPERATIONS[PARAMETER_CONTRACT].items() if operation.route[2] == 422
    )
    monkeypatch.setitem(
        CASE_OPERATIONS,
        PARAMETER_CONTRACT,
        {k: op for k, op in CASE_OPERATIONS[PARAMETER_CONTRACT].items() if k != removed},
    )
    with expected_error(ValueError, match="URL入力の境界検査が未登録です"):
        negative_operations(spec)


def test_catalog_view_compatibility_contract(expected_error, monkeypatch):
    """一覧の旧API利用者・新API利用者の契約を、生成OpenAPIから独立した期待値と照合する。"""
    from copy import deepcopy

    from packages.backend.src.api import app
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, CATALOG_VIEW_CONTRACT
    from packages.tools.testing.request_contract import (
        CATALOG_VIEW_RECEIPTS,
        catalog_view_compatibility,
        route_inventory,
    )

    spec = app.openapi()
    catalog_view_compatibility(spec)
    routes = route_inventory(spec)
    assert len(routes) == 59 and routes["GET", "/api/catalog"] is None
    assert routes["GET", "/api/me"] is None
    assert len(CATALOG_VIEW_RECEIPTS) == 23
    negative_operations(spec)
    with monkeypatch.context() as local:
        local.setitem(
            CASE_OPERATIONS,
            CATALOG_VIEW_CONTRACT,
            {k: op for k, op in CASE_OPERATIONS[CATALOG_VIEW_CONTRACT].items() if k != "revoked-workspace"},
        )
        with expected_error(ValueError, match="新旧一覧の互換・権限境界のHTTP検査が未登録"):
            negative_operations(spec)
    for field, value in (("default", "workspace"), ("enum", ["public", "workspace"])):
        changed = deepcopy(spec)
        view = next(row for row in changed["paths"]["/api/catalog"]["get"]["parameters"] if row["name"] == "view")
        view["schema"][field] = value
        with expected_error(ValueError, match="一覧viewの公開既定値"):
            route_inventory(changed)
    changed = deepcopy(spec)
    view = next(row for row in changed["paths"]["/api/catalog"]["get"]["parameters"] if row["name"] == "view")
    view["required"] = True
    with expected_error(ValueError, match="一覧viewの公開既定値"):
        route_inventory(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["CatalogPage"]["required"].append("pending_total")
    with expected_error(ValueError, match="一覧の承認待ち件数"):
        route_inventory(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["CatalogPage"]["properties"]["pending_total"]["anyOf"][0]["type"] = "string"
    with expected_error(ValueError, match="一覧の承認待ち件数"):
        route_inventory(changed)
    for capability in ("catalog_paging", "catalog_views"):
        changed = deepcopy(spec)
        changed["components"]["schemas"]["Identity"]["required"].append(capability)
        with expected_error(ValueError, match="一覧能力の任意・真値限定"):
            route_inventory(changed)
        changed = deepcopy(spec)
        changed["components"]["schemas"]["Identity"]["properties"][capability]["anyOf"][0].pop("const")
        with expected_error(ValueError, match="一覧能力の任意・真値限定"):
            route_inventory(changed)


def test_http_trace_independent_scope(expected_error):
    """HTTP証跡の掲載範囲と業務観測の型を、実アプリから独立した入力で検査する。"""
    from packages.tools.testing import http_trace as h

    assert h.payload(b"not json") == "非JSON"
    assert h.payload(b"\xff") == "非JSON"
    assert h.payload(b"") == "空"
    assert h.payload(b'{"body":"private-text","generation":true,"password":"secret","count":100000000}') == {
        "generation": True,
        "count": "非表示",
    }
    target = ("GET", "/api/usage", 200)
    assert h.period_query(target, b"start=2026-12-01&end=2026-12-31&query=secret") == {
        "start": "2026-12-01",
        "end": "2026-12-31",
    }
    for raw in (b"\xff", b"&".join(b"x=1" for _ in range(65)), b"start=2026-02-30", b""):
        assert h.period_query(target, raw) == {}
    assert h.period_query(("GET", "/api/usage", 403), b"start=2026-12-01") == {}
    assert h.period_query(("GET", "/api/search", 200), b"start=2026-12-01") == {}
    audit = h.Operation("監査", ("GET", h.DOCUMENT + "/audit", 200), "rows == 6", readout=("件数", 6))
    assert h.check_readout(audit, {"output": [{}, {}, {}, {}], "measurement": 6}) == "- 件数：期待 6 ／ 実測 6"
    for data, reason in (
        ({"output": {"items": []}}, "形式"),
        ({"output": [{}, {}], "measurement": True}, "件数"),
        ({"output": [{}, {}], "measurement": 6}, "件数"),
        ({"output": [{}, {}, {}, {}], "measurement": 5}, "期待値"),
    ):
        with expected_error(ValueError, match=reason):
            h.check_readout(audit, data)
    raw = h.trace(1, ("GET", h.DOCUMENT + "/versions", 200), b"", b"[]", False)
    assert json.loads(raw) == {
        "number": 1,
        "route": ["GET", h.DOCUMENT + "/versions", 200],
        "input": "空",
        "output": [],
    }
    publication = h.Operation("公開", ("POST", h.DOCUMENT + "/publication", 200), "sequence == 2")
    assert h.check_post_summary(
        "publish", publication, {"input": {"expected": 1}, "output": {"sequence": 2, "published": "非表示"}}
    ) == ["- 更新番号：期待 2 ／ 実測 2"]
    for invalid in (
        {"sequence": True, "published": "非表示"},
        {"sequence": 3, "published": "非表示"},
        {"sequence": 2, "published": None},
    ):
        with expected_error(ValueError, match="版と更新番号"):
            h.check_post_summary("publish", publication, {"input": {"expected": 1}, "output": invalid})
    with expected_error(ValueError, match="応答が不正"):
        h.check_post_summary("publish", publication, {"input": {"expected": 1}, "output": []})
    with expected_error(ValueError, match="操作数"):
        h.check_contract_receipts({"publish": publication}, [])
