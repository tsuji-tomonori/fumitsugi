"""項目ごとに観測値か操作後の画像が残ることを検査する。"""

import json
from xml.etree import ElementTree

from packages.tools.testing import evidence


def test_item_evidence(tmp_path, monkeypatch, expected_error):
    """レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。"""
    from packages.tools.testing.http_trace import case_operations, trace
    from tests.architecture.test_http_evidence import operation_sample, portal_responses

    # 同じ画面集合にある別画面への付け替えや、リンク定義自体の欠落も検出する。
    required = {
        "tests/test_governance.py::test_admin_role_change": {"role-after-revoke": "94-role-revoked"},
        "tests/test_governance.py::test_answer_handoff_requires_owner": {"handoff-owner": "94-answer-ticket"},
        "tests/test_governance.py::test_notification_organizations": {
            "notice-for-member": "94-notice-member",
            "notice-for-outsider": "94-notice-outsider",
        },
        "tests/test_governance.py::test_personal_draft_attachments": {"read-files": "94-personal-files"},
        "tests/test_model_authorization.py::test_search_revocation_projection": {"after": "94-after-revocation"},
        "tests/test_model_authorization.py::test_attachment_revocation_window": {
            "after-download": "94-reader-revoked"
        },
        "tests/test_api.py::test_reader_citation_scope_and_revision": {"current-answer": "94-current-citation"},
        "tests/test_governance.py::test_reader_current_publication": {"reader-current": "110-reader-current"},
        "tests/test_http_contracts.py::test_concurrent_update_contract": {"vote-conflict": "94-leader-conflict"},
        "tests/test_http_contracts.py::test_openapi_boundaries": {
            "publish-valid-revision": "94-owner-published",
            "download-original-attachment": "94-owner-downloaded",
        },
        "tests/test_http_contracts.py::test_approval_and_review_contract": {
            "approve-review-rule": "94-rule-approved",
            "create-grounded-review": "94-rule-evaluated",
            "read-grounded-review": "94-rule-replayed",
        },
        "tests/test_governance.py::test_publication_withdrawal": {"withdraw-publication": "94-first-withdrawn"},
        "tests/test_http_contracts.py::test_openapi_conditional_inputs": {"move-project": "94-transfer-saved"},
        "tests/test_governance.py::test_access_withdrawal": {"withdraw-access": "94-access-withdrawn"},
        "tests/test_governance.py::test_personal_shelf": {"favorites": "94-favorites"},
        "tests/test_governance.py::test_profile_suspension": {"update-first-profile": "94-profile-saved"},
        "tests/test_api.py::test_portal_journey": {
            "create-project": "group",
            "cited-answer": "answer",
            "document-metrics": "metrics",
        },
        "tests/test_governance.py::test_governance_http": {
            "set-category": "metadata",
            "pending-access": "access-pending",
        },
        "tests/test_governance.py::test_activity_inquiry_access": {"activity-detail": "inquiry"},
        "tests/test_governance.py::test_inquiry_thread": {"answer-inquiry": "108-inquiry-acknowledged"},
    }
    links = json.loads(evidence.LINKS.read_text(encoding="utf-8"))
    cover = "tests/test_api.py::test_revision_cover_roundtrip"
    assert "cover-bytes" in case_operations(cover)
    assert links[cover] == ["145-cover-desktop", "145-cover-mobile"]
    invitation = "tests/test_governance.py::test_directory_invitation"
    assert {"invite", "repeat-invite"} <= case_operations(invitation).keys()
    assert links[invitation] == ["115-invite-invalid", "94-invite-accepted"]
    for case, pairs in required.items():
        assert pairs.keys() <= case_operations(case).keys()
        assert list(pairs.values()) == links.get(case)

    node = "tests/test_api.py::test_portal_journey"
    (tmp_path / "requirements.json").write_text(json.dumps({node: "API呼出"}), encoding="utf-8")
    screens = tmp_path / "screens.json"
    screens.write_text('{"document":"公開文書"}', encoding="utf-8")
    monkeypatch.setattr(evidence, "SCREENS", screens)
    links = tmp_path / "evidence-links.json"
    links.write_text(json.dumps({node: ["document"]}), encoding="utf-8")
    monkeypatch.setattr(evidence, "LINKS", links)
    plan = tmp_path / "test-plan.json"
    plan.write_text(json.dumps([node]), encoding="utf-8")
    suite = ElementTree.Element("testsuite")
    case = ElementTree.SubElement(suite, "testcase")
    props = ElementTree.SubElement(case, "properties")
    for key, value in [("nodeid", node), ("command", "python -m pytest")]:
        ElementTree.SubElement(props, "property", name=key, value=value)
    result = tmp_path / "tests.xml"
    ElementTree.ElementTree(suite).write(result)
    with expected_error(ValueError, match="観測結果"):
        evidence.report(tmp_path)
    with expected_error(ValueError, match="観測結果"):
        evidence.validate_cases(tmp_path)
    ElementTree.SubElement(props, "property", name="observation", value="GET /api/me → HTTP 401")
    ElementTree.ElementTree(suite).write(result)
    # 画面を参照する一般のケースでは、説明文だけを HTTP 実測には数えない。
    fixture = "tests/test_demo.py::test_screen_link"
    node_prop = props.find('./property[@name="nodeid"]')
    node_prop.set("value", fixture)
    ElementTree.ElementTree(suite).write(result)
    with expected_error(ValueError, match="HTTP実測"):
        list(evidence.cases(tmp_path, {fixture: "API呼出"}, {fixture}))
    node_prop.set("value", node)
    sample = operation_sample(node, outputs=portal_responses())
    route = ["GET", "/api/me", 401]
    for key, value in [
        ("observation", "L2 response.status_code == 401 → 401 == 401"),
        ("http_response", json.dumps(route)),
        ("http_trace", trace(len(sample["http_trace"]) + 1, route, b"", b"", False)),
    ]:
        ElementTree.SubElement(props, "property", name=key, value=value)
    ElementTree.ElementTree(suite).write(result)
    with expected_error(ValueError, match="操作別"):
        evidence.report(tmp_path)
    with expected_error(ValueError, match="操作別"):
        evidence.validate_cases(tmp_path)
    for key, values in sample.items():
        if key != "nodeid":
            for value in reversed(values):
                props.insert(0, ElementTree.Element("property", name=key, value=value))
    ElementTree.ElementTree(suite).write(result)
    assert evidence.validate_cases(tmp_path) == 1
    with expected_error(FileNotFoundError):
        evidence.report(tmp_path)
    import base64

    image = tmp_path / "screenshots/document.png"
    image.parent.mkdir()
    image.write_bytes(
        base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j1WQAAAAASUVORK5CYII="
        )
    )
    plan.write_text(json.dumps([node, node + "[別の入力]"]), encoding="utf-8")
    with expected_error(ValueError, match="収集したケース"):
        evidence.report(tmp_path)
    plan.write_text(json.dumps([node]), encoding="utf-8")
    evidence.report(tmp_path)
    evidence.report(tmp_path, check=True)
    page = tmp_path / "items" / evidence.item_name(node)
    body = page.read_text(encoding="utf-8")
    shot = evidence.item_name("browser-document")
    shot_page = page.with_name(shot)
    shot_body = shot_page.read_text(encoding="utf-8")
    assert f"[公開文書]({shot})" in body and "別の合成データ" in body
    assert f"]({page.name})" in shot_body
    assert "GET /api/me → HTTP 401" in body and "件数：期待 5 ／ 実測 5" in body
    for part in ["python -m pytest", "GET /api/me → HTTP 401"]:
        page.write_text(body.replace(part, ""), encoding="utf-8")
        with expected_error(ValueError, match="本文"):
            evidence.report(tmp_path, check=True)
    page.write_text(body, encoding="utf-8")
    shot_page.write_text(shot_body.replace(page.name, "unrelated.md"), encoding="utf-8")
    with expected_error(ValueError, match="本文"):
        evidence.report(tmp_path, check=True)
    shot_page.write_text(shot_body, encoding="utf-8")
    links.write_text(json.dumps({node: ["document", "document"]}), encoding="utf-8")
    with expected_error(ValueError, match="未登録か重複"):
        evidence.report(tmp_path, check=True)
    links.write_text(json.dumps({node: ["missing"]}), encoding="utf-8")
    with expected_error(ValueError, match="未登録か重複"):
        evidence.report(tmp_path, check=True)
    links.write_text('{"node":["document"],"node":["document"]}', encoding="utf-8")
    with expected_error(ValueError, match="受入テストの重複"):
        evidence.report(tmp_path, check=True)
    links.write_text(json.dumps({node: ["document"]}), encoding="utf-8")
    image.write_bytes(b"invalid")
    with expected_error(ValueError, match="PNG"):
        evidence.report(tmp_path, check=True)


if __name__ == "__main__":
    evidence.report(check=True)


def test_sanitized_observations(tmp_path):
    """認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。"""
    from packages.tools.ci.sanitize_evidence import sanitize

    path = tmp_path / "tests.xml"
    example = "HTTP 200 Bearer secret-one access_token=secret-two X-Api-Key: secret-three"
    root = ElementTree.Element("testcase")
    props = ElementTree.SubElement(root, "properties")
    ElementTree.SubElement(props, "property", name="observation", value=example + " person@example.invalid")
    ElementTree.SubElement(root, "system-out").text = "secret-four"
    ElementTree.ElementTree(root).write(path)
    sanitize(path)
    result = path.read_text(encoding="utf-8")
    assert (
        "HTTP 200" in result
        and "secret-" not in result
        and "system-out" not in result
        and "person@example.invalid" not in result
    )
