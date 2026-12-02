"""項目ごとに観測値か操作後の画像が残ることを検査する。"""

import json
from xml.etree import ElementTree

from packages.tools.testing import evidence


def test_item_evidence(tmp_path, monkeypatch, expected_error):
    """レビュー担当者は結果・画像が欠けた項目や別ケースの結果を検出できる。"""
    node = "tests/test_api.py::test_portal_journey"
    (tmp_path / "requirements.json").write_text(json.dumps({node: "API呼出"}), encoding="utf-8")
    screens = tmp_path / "screens.json"
    screens.write_text('{"document":"公開文書"}', encoding="utf-8")
    monkeypatch.setattr(evidence, "SCREENS", screens)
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
    ElementTree.SubElement(props, "property", name="observation", value="GET /api/me → HTTP 401")
    ElementTree.ElementTree(suite).write(result)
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
    assert "GET /api/me → HTTP 401" in body
    for part in ["python -m pytest", "GET /api/me → HTTP 401"]:
        page.write_text(body.replace(part, ""), encoding="utf-8")
        with expected_error(ValueError, match="本文"):
            evidence.report(tmp_path, check=True)
    page.write_text(body, encoding="utf-8")
    image.write_bytes(b"invalid")
    with expected_error(ValueError, match="PNG"):
        evidence.report(tmp_path, check=True)


if __name__ == "__main__":
    evidence.report(check=True)
