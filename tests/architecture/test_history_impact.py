import json
import subprocess
from pathlib import Path

from packages.tools.ci.gates import acceptance_bodies, validate_impact_declaration
from packages.tools.ci.history import history


def command(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def put(path, content):
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content, encoding="utf-8")


def commit(message):
    command("add", ".")
    command("commit", "-qm", message)
    return command("rev-parse", "HEAD")


def test_implementation_requirement_reverse_history(tmp_path, monkeypatch):
    """間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。"""
    root = tmp_path / "repo"
    root.mkdir()
    monkeypatch.chdir(root)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    put("README.md", "Synthetic baseline")
    initial = commit("Initial commit")
    put(
        "packages/tools/ci/conditions.json",
        json.dumps(
            {
                "PUB": {"operations": ["POST /api/items"], "conditions": {"PUB-001": "test_save"}},
                "QA": {"operations": [], "conditions": {"QA-001": "test_fixture"}},
            }
        ),
    )
    put(
        "packages/backend/src/api.py",
        'from .service import submit\n@app.post("/api/items")\ndef submit_route(): return submit()\n',
    )
    put(
        "packages/backend/src/service.py",
        "from .helper import change as step\ndef submit(): return step()\n"
        "class Wiki:\n    def save(self): return step()\n",
    )
    helper = "def change(): return 1\ndef unrelated(): return 100\n"
    put("packages/backend/src/helper.py", helper)
    put(
        "tests/conftest.py",
        "import pytest\nfrom packages.backend.src.service import Wiki\n@pytest.fixture\ndef store(): return Wiki()\n",
    )
    put(
        "tests/test_example.py",
        "from .fixture_helper import fixture_value\ndef test_save(store): return store.save()\n"
        "def test_fixture(): return fixture_value()\n",
    )
    put(
        "tests/fixture_helper.py",
        'from pathlib import Path\ndef fixture_value(): return Path("tests/data.json").read_text()\n',
    )
    put("tests/data.json", '{"seed":1}\n')
    introduced = commit("Introduce test registry")
    command("checkout", "-qb", "feature")
    helper = helper.replace("return 1\n", "return 2\n")
    put("packages/backend/src/helper.py", helper)
    changed = commit(
        "Change independent check\n\n受入変更理由：判定を見直す\n要件への影響：機能変更"
        "\n要件対応：PUB-001 tests/test_example.py::test_save"
    )
    command("checkout", "-q", "main")
    command("merge", "--no-ff", "-qm", "Integrate feature", "feature")
    merged = command("rev-parse", "HEAD")
    helper = helper.replace("return 100", "return 101")
    put("packages/backend/src/helper.py", helper)
    unrelated = commit("Do not claim the unrelated change")
    put("packages/backend/src/helper.py", "\n" + helper)
    formatting = commit("Move lines only")
    put("tests/data.json", '{"seed":2}\n')
    asset = commit("Change data")
    put(
        "tests/fixture_helper.py",
        'from pathlib import Path\ndef fixture_value(): return Path("tests/data.json").read_text().strip()\n',
    )
    latest = commit("Change relative fixture helper")
    out = tmp_path / "evidence"
    out.mkdir()
    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    assert list(rows) == [initial, introduced, merged, unrelated, formatting, asset, latest]
    assert rows[initial]["status"] == "固定IDの導入前"
    assert rows[introduced]["implementation_impact"]["status"] == "固定ID導入時（第一親に固定IDなし）"
    assert rows[merged]["changes"] == []
    observed = rows[merged]["implementation_impact"]
    binding = observed["links"]["PUB-001"]
    assert binding["symbols"] == ["packages.backend.src.helper.change"]
    assert binding["test"] == ["tests/test_example.py::test_save"]
    assert binding["operations"] == ["POST /api/items"]
    assert set(binding["via"]) == {"当時のテスト静的依存", "当時の公開操作と要件登録"}
    assert rows[merged]["recorded_reason"]["entries"] == [
        {"sha": changed, "field": "受入変更理由", "text": "判定を見直す"},
        {"sha": changed, "field": "要件への影響", "text": "機能変更"},
        {"sha": changed, "field": "要件対応", "text": "PUB-001 tests/test_example.py::test_save"},
    ]
    assert rows[unrelated]["implementation_impact"]["untraced"] == ["packages.backend.src.helper.unrelated"]
    assert rows[unrelated]["recorded_reason"] == {"status": "Gitに明記なし（件名のみ）", "entries": []}
    assert rows[formatting]["implementation_impact"]["status"] == "定義・資材差分なし"
    assert rows[asset]["implementation_impact"]["links"]["QA-001"]["symbols"] == ["tests/data.json"]
    assert rows[latest]["implementation_impact"]["links"]["QA-001"]["symbols"] == [
        "tests.fixture_helper.fixture_value"
    ]
    inverse = json.loads((out / "history-by-condition.json").read_text())
    assert inverse["source"] == latest
    assert merged in {record["sha"] for record in inverse["conditions"]["PUB-001"]}
    assert {unrelated, formatting}.isdisjoint(record["sha"] for record in inverse["conditions"]["PUB-001"])
    assert latest in {record["sha"] for record in inverse["conditions"]["QA-001"]}
    check_browser_source_history(out)


def check_browser_source_history(out):
    registry_path = Path("packages/tools/ci/conditions.json")
    catalog = json.loads(registry_path.read_text())
    catalog["UI"] = {
        "operations": [],
        "conditions": {
            "UI-001": "test_source",
            "UI-002": "test_browser",
        },
    }
    put(str(registry_path), json.dumps(catalog))
    source = "packages/frontend/src/web_app/page.py"
    frontend = (
        'def visible(): return field("first", 1)\n'
        'def chosen(): return button("specific", 1)\n'
        'def unused(): return field("unrelated", 1)\n'
    )
    put(source, frontend)
    put(
        "tests/test_browser_ref.py",
        "import ast\nfrom pathlib import Path\n"
        'FRONT = Path("packages/frontend/src/web_app")\n'
        "def test_source():\n"
        '    tree = ast.parse((FRONT / "page.py").read_text())\n'
        '    assert any(n.name == "visible" for n in tree.body)\n'
        "def test_browser():\n"
        '    return (Path("tests/e2e") / "flows" / "fixture.cjs").read_text()\n',
    )
    browser = (
        'const exact = page.locator("#specific");\n'
        'const unrelated = page.locator("#unrelated");\n'
        'await capture(page, "static-shot", exact);\n'
        'await capture(page, "dynamic-" + id, unrelated);\n'
        '// await capture(page, "static-shot", unrelated);\n'
    )
    put("tests/e2e/flows/fixture.cjs", browser)
    put("tests/e2e/screens.json", json.dumps({"static-shot": "UI-002：明示撮影", "dynamic-1": "UI-001：動的撮影"}))
    commit("Register explicit source and screenshot")
    put(source, frontend.replace('field("first", 1)', 'field("first", 2)'))
    named = commit("Change explicit AST selection")
    put(
        source,
        frontend.replace('button("specific", 1)', 'button("specific", 2)').replace(
            'field("first", 1)', 'field("first", 2)'
        ),
    )
    captured = commit("Change element appearing in explicit capture")
    put(source, Path(source).read_text().replace('field("unrelated", 1)', 'field("unrelated", 2)'))
    unrelated = commit("Change only unrelated selector")
    put("tests/e2e/flows/fixture.cjs", browser + "assert.ok(true);\n")
    cjs = commit("Change actual browser source")
    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    assert "当時のソース検査の明示比較" in rows[named]["implementation_impact"]["links"]["UI-001"]["via"]
    assert "UI-002" not in rows[named]["implementation_impact"]["links"]
    assert "当時のCJS固定撮影ID・要素参照" in rows[captured]["implementation_impact"]["links"]["UI-002"]["via"]
    assert "UI-001" not in rows[captured]["implementation_impact"]["links"]
    assert rows[unrelated]["implementation_impact"]["untraced"] == ["packages.frontend.src.web_app.page.unused"]
    assert "UI-001" not in rows[cjs]["implementation_impact"]["links"]
    assert "当時のCJS固定撮影ID" in rows[cjs]["implementation_impact"]["links"]["UI-002"]["via"]


def test_pr_impact_declaration(expected_error):
    """機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。"""
    previous = {"PUB": {"operations": ["POST /items"], "conditions": {"PUB-001": "test_save"}}}
    current = {
        "PUB": {
            "operations": ["POST /items", "DELETE /items/{id}"],
            "conditions": {"PUB-001": "test_save", "PUB-002": "test_delete"},
        }
    }
    old_tests = {"tests/test_flow.py::test_save": "保存"}
    tests = {"tests/test_flow.py::test_save": "指定の対象だけ保存", "tests/test_flow.py::test_delete": "削除"}
    changed = "要件への影響：機能変更\n"
    first = "要件対応：PUB-001 tests/test_flow.py::test_save\n"
    second = "要件対応：PUB-002 tests/test_flow.py::test_delete"
    assert validate_impact_declaration(changed + first + second, current, tests, previous, old_tests)["links"] == {
        "PUB-001": "tests/test_flow.py::test_save",
        "PUB-002": "tests/test_flow.py::test_delete",
    }
    assert (
        validate_impact_declaration(
            "要件への影響なし：CIに独立した検査を追加し既存業務処理を変更しない",
            previous,
            old_tests,
            previous,
            old_tests,
        )["classification"]
        == "影響なし"
    )
    with expected_error(ValueError):
        validate_impact_declaration("要件への影響：機能追加\n" + first, previous, old_tests, previous, old_tests)
    assert (
        validate_impact_declaration(
            changed.replace("機能変更", "機能追加") + first + second, current, tests, previous, old_tests
        )["classification"]
        == "機能追加"
    )
    # 同じ説明のまま検証本体だけが変わっても、機能変更の対応漏れを拒否する。
    old_source = 'def test_save():\n    """保存"""\n    assert result == 1\n'
    old_bodies = acceptance_bodies(old_source, "tests/test_flow.py")
    new_bodies = acceptance_bodies(old_source.replace("== 1", "== 2"), "tests/test_flow.py")
    assert old_bodies.keys() == new_bodies.keys()
    modified = {name for name, syntax in new_bodies.items() if old_bodies.get(name) != syntax}
    assert not {
        name
        for name, syntax in acceptance_bodies("\n" + old_source, "tests/test_flow.py").items()
        if old_bodies.get(name) != syntax
    }
    same = {**tests, "tests/test_flow.py::test_save": old_tests["tests/test_flow.py::test_save"]}
    with expected_error(ValueError, match="受入ID"):
        validate_impact_declaration(changed + second, current, same, previous, old_tests, modified)
    with expected_error(ValueError, match="要件の目的"):
        changed_goal = {"PUB": previous["PUB"] | {"goal": "別の目的"}}
        validate_impact_declaration(
            "要件への影響なし：内部の変更のみ", changed_goal, old_tests, previous, old_tests
        )
    for body in (
        "",
        "要件への影響なし：",
        "要件への影響なし：なし",
        "要件への影響なし：テストを追加した",
        "要件への影響なし：内部のみ\n" + first,
        changed,
        changed + first,
        changed + second,
        changed + first + first + second,
        changed + first.replace("PUB-001", "PUB-999") + second,
        changed + first.replace("test_save", "test_delete") + second,
        changed + first + second + "\n要件への影響なし：内部だけ",
    ):
        with expected_error(ValueError):
            validate_impact_declaration(body, current, tests, previous, old_tests)
    assert (
        "edited"
        in Path(".github/workflows/check.yml").read_text().split("pull_request:", 1)[1].split("branches:", 1)[0]
    )
    assert "要件対応：" in Path(".github/pull_request_template.md").read_text()
