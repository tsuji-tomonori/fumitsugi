"""成功した実行だけをHTTP契約の証跡として採用する。"""

from xml.etree import ElementTree

import pytest

from packages.tools.testing.http_contracts import contract_docs


def test_contract_evidence(tmp_path, expected_error):
    """仕様の成功応答・未認証・入力エラーがそろったときだけ、各テストへ移動できる。"""
    spec = {
        "paths": {
            "/api/demo": {"post": {"operationId": "demo", "requestBody": {}, "responses": {"201": {}, "422": {}}}}
        }
    }
    suite = ElementTree.Element("testsuite")
    for status in (201, 401, 422):
        case = ElementTree.SubElement(suite, "testcase")
        props = ElementTree.SubElement(case, "properties")
        ElementTree.SubElement(props, "property", name="nodeid", value=f"tests/test_demo.py::test_{status}")
        ElementTree.SubElement(props, "property", name="http_response", value=f'["POST", "/api/demo", {status}]')
    failed = ElementTree.SubElement(case, "failure")
    junit = tmp_path / "tests.xml"
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="POST /api/demo → 422"):
        contract_docs(tmp_path, spec)
    case.remove(failed)
    ElementTree.ElementTree(suite).write(junit)
    contract_docs(tmp_path, spec)
    report = (tmp_path / "http-contracts.md").read_text(encoding="utf-8")
    assert "(apis/demo.md)" in report
    assert all(f"[test_{status}](items/" in report for status in (201, 401, 422))


@pytest.mark.parametrize("metric", ["covered_lines", "covered_branches"])
def test_package_coverage_gate(tmp_path, monkeypatch, expected_error, metric):
    """パッケージの行または分岐が基準未満なら、他のパッケージの成績で相殺されない。"""
    import json
    from pathlib import Path

    from packages.tools.testing.coverage_gate import coverage_report

    root = Path(__file__).resolve().parents[2]
    monkeypatch.chdir(tmp_path)
    Path("pyproject.toml").write_bytes((root / "pyproject.toml").read_bytes())
    Path("build").mkdir()
    files = {
        f"packages/{name}/src/main.py": {
            "summary": {"num_statements": 100, "covered_lines": 100, "num_branches": 100, "covered_branches": 100}
        }
        for name in ("backend", "database", "agent", "model")
    }
    data = Path("build/coverage.json")
    data.write_text(json.dumps({"files": files}))
    assert any("100.00％" in row for row in coverage_report())
    files["packages/backend/src/main.py"]["summary"][metric] = 1
    data.write_text(json.dumps({"files": files}))
    with expected_error(ValueError, match="backend"):
        coverage_report()
