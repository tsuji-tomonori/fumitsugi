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
@pytest.mark.parametrize("package", ["backend", "infra"])
def test_package_coverage_gate(tmp_path, monkeypatch, expected_error, metric, package):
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
    infra = "packages/infra/app.py"
    files[infra] = {"summary": files["packages/backend/src/main.py"]["summary"].copy()}
    data = Path("build/coverage.json")
    report = {"meta": {"branch_coverage": True}, "files": files}

    def write_report():
        data.write_text(json.dumps(report))

    write_report()
    assert any("100.00％" in row for row in coverage_report())
    assert any("frontend/ covered_lines 未計測" in row for row in coverage_report())
    selected = infra if package == "infra" else "packages/backend/src/main.py"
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
    added_file.parent.mkdir(parents=True)
    added_file.write_text("value = 1")
    unit = Path("build/unit-coverage.json")
    for name in ("agent/src/embeddings", "backend/src/operations", "database/src/store", "model/src/decision"):
        files[f"packages/{name}.py"] = files[f"packages/{name.split('/')[0]}/src/main.py"]
    unit.write_text(json.dumps(report))
    with expected_error(ValueError, match="infra/unmeasured.py"):
        coverage_report(unit)


def test_masked_http_trace(expected_error):
    """複数のHTTP応答を順序と検査式で照合し、添付・入力・認証情報の漏れと実測欠落を拒否する。"""
    import json

    from packages.tools.testing.http_trace import render, trace

    routes = [["POST", "/api/search", 409], ["GET", "/api/documents/{key}/attachments/{name}", 200]]
    secret = b'{"title":"secret","cookie":"secret","access_token":"secret","generation":2}'
    data = [trace(1, routes[0], secret, secret, False), trace(2, routes[1], b"", b"secret", True)]
    values = {"http_response": list(map(json.dumps, routes)), "http_trace": data}
    observations = ["L2 response.status_code == 409 → 409 == 409"]
    body = " ".join(render(values, observations))
    assert "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == 2
    for changed in [data[::-1], data[:1], [data[0].replace("非表示", "secret"), data[1]]]:
        with expected_error(ValueError):
            render({**values, "http_trace": changed}, observations)
    with expected_error(ValueError):
        render(values, [])
