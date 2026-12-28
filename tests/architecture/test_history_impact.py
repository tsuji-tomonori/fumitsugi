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
    report = (out / "history.md").read_text()
    assert "歴史的未追跡の現行版との照合" in report
    section = report.split("#### 現行定義あり・静的対応候補未特定", 1)[1].split("\n##", 1)[0]
    assert "packages.backend.src.helper.unrelated" in section
    inverse = json.loads((out / "history-by-condition.json").read_text())
    assert inverse["source"] == latest
    assert merged in {record["sha"] for record in inverse["conditions"]["PUB-001"]}
    assert {unrelated, formatting}.isdisjoint(record["sha"] for record in inverse["conditions"]["PUB-001"])
    assert latest in {record["sha"] for record in inverse["conditions"]["QA-001"]}
    check_browser_source_history(out)
    check_precise_registered_references(tmp_path, monkeypatch)
    check_fixture_scope_history(tmp_path, monkeypatch)


def check_fixture_scope_history(tmp_path, monkeypatch):
    from packages.tools.ci.history_impact import impact

    # 最新の実供給・消費・検査ソースを独立Gitに保存し、過去版の解析に現行コードを混ぜない。
    source_root = Path(__file__).resolve().parents[2]
    paths = (
        "tests/e2e/server.py",
        "packages/tools/testing/browser_contract.py",
        "packages/tools/testing/draft_retry99.py",
    )
    original = {path: (source_root / path).read_text(encoding="utf-8") for path in paths}
    producer, consumer, retry = paths
    fixed = '    request.scope["fumitsugi.test.actor"] = account[0]\n'
    old = original[producer].replace(fixed, "")
    assert old != original[producer]
    root = tmp_path / "scope-repo"
    root.mkdir()
    monkeypatch.chdir(root)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    registry_path = "packages/tools/ci/conditions.json"
    catalog = {
        "QA": {
            "operations": [],
            "conditions": {
                "QA-176": "test_personal_draft_retry_http",
                "QA-232": "test_personal_draft_response_consistency",
                "QA-409": "test_generic_access",
            },
        }
    }
    put(registry_path, json.dumps(catalog))
    put(
        "tests/test_scope.py",
        "def test_personal_draft_retry_http(): pass\n"
        "def test_personal_draft_response_consistency(): pass\n"
        "def test_generic_access(): pass\n",
    )
    for path, source in original.items():
        put(path, old if path == producer else source)
    before = commit("No recorded fixture actor")
    put(producer, original[producer])
    valid = commit("Record actor for the fixed retry")
    symbol = "tests.e2e.server.browser_actor"
    found = impact(before, valid)
    assert found["changes"] == {symbol: "変更"} and found["untraced"] == [] and not found["unparsed"]
    assert found["operations"] == {}
    assert set(found["links"]) == {"QA-176", "QA-232"}
    for cid in ("QA-176", "QA-232"):
        assert found["links"][cid] == {
            "test": ["tests/test_scope.py::" + catalog["QA"]["conditions"][cid]],
            "symbols": [symbol],
            "via": ["当時の合成actor供給・固定再送検査"],
            "operations": [],
        }

    # 両版の片側から真の過去参照を拾う仕様は維持し、誤対応した供給・消費だけを持つ別履歴を検査する。
    cases = (
        (producer, '"fumitsugi.test.actor"', '"fumitsugi.test.actor.other"'),
        (producer, fixed.strip(), 'note = "request.scope[fumitsugi.test.actor]"'),
        (producer, "app.dependency_overrides[principal] = browser_actor", "pass"),
        (
            producer,
            "app.dependency_overrides[principal] = browser_actor",
            "app.dependency_overrides[principal] = browser_actor\napp.dependency_overrides.clear()",
        ),
        (producer, "api = TestClient(observe(app))", "api = TestClient(app)"),
        (consumer, "elif action in DRAFT_RETRY_ACTIONS:", "elif action in INQUIRY_ACTIONS:"),
        (consumer, "elif action in WRITER_JOURNEY_ACTIONS:", "elif action in INQUIRY_ACTIONS:"),
        (
            consumer,
            'writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)',
            'writer_journey_query(query, scope.get("fumitsugi.test.actor"), "draft-response-lost99")',
        ),
        (
            consumer,
            "from packages.tools.testing.writer_journey99 import query_shape as writer_journey_query",
            "from packages.tools.testing.writer_journey99 import query_shape as writer_journey_query"
            "\nwriter_journey_query = ambiguous_callback",
        ),
        (
            consumer,
            'query = writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)',
            'query = writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)'
            '\n                        note = scope.get("fumitsugi.test.actor")',
        ),
        (consumer, 'scope.get("fumitsugi.test.actor")', 'scope.get("fumitsugi.test.other")'),
        (consumer, 'scope.get("fumitsugi.test.actor")', "scope.get(actor_key)"),
        (
            consumer,
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query",
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query"
            "\ndraft_retry_query = ambiguous_callback",
        ),
        (
            consumer,
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query",
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query"
            "\nif dynamic_flag:\n    from packages.tools.testing.inquiry_actions99 import query_shape as draft_retry_query",
        ),
        (
            consumer,
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query",
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query"
            "\ndef draft_retry_query(query, actor): return query\n",
        ),
        (
            producer,
            "app.dependency_overrides[principal] = browser_actor",
            "browser_actor = ambiguous_callback\napp.dependency_overrides[principal] = browser_actor",
        ),
        (
            consumer,
            "from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query",
            "from packages.tools.testing.inquiry_actions99 import query_shape as draft_retry_query",
        ),
        (
            consumer,
            '("個人下書き再送（QA-176・QA-232）", DRAFT_RETRY_ACTIONS)',
            '("個人下書き再送（QA-409）", DRAFT_RETRY_ACTIONS)',
        ),
        (retry, 'actor != "writer"', 'actor != "reader"'),
    )
    for index, (path, expected, replacement) in enumerate(cases):
        command("checkout", "-qb", "invalid-" + str(index), before)
        for file, source in original.items():
            put(file, old if file == producer else source)
        if path != producer:
            assert expected in original[path]
            put(path, original[path].replace(expected, replacement))
        baseline = commit("Keep unrelated fixture wiring") if path != producer else before
        candidate = original[producer]
        if path == producer:
            assert expected in candidate
            candidate = candidate.replace(expected, replacement)
        put(producer, candidate)
        latest = commit("Record a different or unregistered scope")
        changed = impact(baseline, latest)
        assert symbol in changed["untraced"], (index, changed)
        assert not any(symbol in row["symbols"] for row in changed["links"].values()), (index, changed)

    command("checkout", "-qb", "missing-registration", before)
    catalog["QA"]["conditions"].pop("QA-232")
    put(registry_path, json.dumps(catalog))
    baseline = commit("No retry consistency registration")
    put(producer, original[producer])
    latest = commit("Record actor without a registered consumer")
    assert symbol in impact(baseline, latest)["untraced"]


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


def check_precise_registered_references(tmp_path, monkeypatch):
    from packages.tools.ci.history_impact import impact

    root = tmp_path / "reference-repo"
    root.mkdir()
    monkeypatch.chdir(root)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    tests = ("import", "comparison", "identity", "inline", "browser", "visitor")
    put(
        "packages/tools/ci/conditions.json",
        json.dumps(
            {
                "QA": {
                    "operations": [],
                    "conditions": {f"QA-{i:03}": f"test_{name}" for i, name in enumerate(tests, 1)},
                }
            }
        ),
    )
    shared = "packages/model/src/shared.py"
    put(shared, "def actual(): return 1\ndef unreferenced(): return 1\n")
    put("packages/model/src/other.py", "def actual(): return 9\n")
    bridge = "packages/frontend/src/web_app/bridge.py"
    bridge_source = (
        "if __package__:\n    from packages.model.src.shared import actual as harvest\n"
        "else:\n    from shared import actual as harvest\n"
    )
    put(bridge, bridge_source)
    put(
        "packages/frontend/src/web_app/panel.py",
        (
            "from puepy import t\n"
            'def selected(): t.button("Save action", id="save"); return 1\n'
            'def other(): t.button("Unused action", id="unused"); return 1\n'
        ),
    )
    put(
        "packages/tools/build_frontend.py",
        (
            'from pathlib import Path\nSHARED_FILE = Path("packages/model/src/shared.py")\nSHARED_MODELS = (SHARED_FILE,)\n'
        ),
    )
    first = "packages/tools/first.py"
    second = "packages/tools/second.py"
    fragments = (
        "def selected():\n    return marker() + 1\n"
        "def finish():\n    return after() + 1\n"
        "def ambiguous_a(): return duplicated() + 1\n"
        "def ambiguous_b(): return duplicated() + 1\n"
    )
    put(first, fragments)
    put(second, fragments)
    source = "tests/runner.py"
    put(source, "def real(): return 1\ndef internal(): return 2\n")
    put("tests/lookalike.py", "def unrelated(): return 1\n")
    put(
        "packages/tools/receipt.py",
        (
            "import hashlib\n"
            'SOURCES=("tests/runner.py",)\n'
            "def verify(checkout, report):\n"
            '    if report["sources"] != {name: hashlib.sha256((checkout / name).read_bytes()).hexdigest() for name in SOURCES}:\n'
            '        raise ValueError("identity")\n'
            '    unused = "tests/lookalike.py"\n'
        ),
    )
    put("packages/tools/inline.py", "def selected(): return 1\ndef unused(): return 1\n")
    for name in ("direct_module", "direct_path", "other_name"):
        put(
            f"tests/{name}.py",
            'def selected(): return 1\ndef unused(): return 1\nif __name__ == "__main__":\n    selected()\n',
        )
    put(
        "tests/e2e/snapshot.py",
        ('def selected(): return 1\ndef unused(): return 1\nif __name__ == "__main__":\n    print(selected())\n'),
    )
    put("tests/e2e/unrelated.py", 'def selected(): return 1\nif __name__ == "__main__":\n    selected()\n')
    put("tests/e2e/snapshot_fallback.py", 'def selected(): return 1\nif __name__ == "__main__":\n    selected()\n')
    put(
        "tests/e2e/flow.cjs",
        (
            'const {execFileSync}=require("node:child_process");\n'
            'const python="python";\n'
            'const fallbackPython=process.env.FUMITSUGI_BROWSER_PYTHON||".venv/bin/python";\n'
            'const node="node";\n'
            'execFileSync(python,["-m","tests.e2e.snapshot"]);\n'
            'execFileSync(fallbackPython,["-m","tests.e2e.snapshot_fallback"]);\n'
            'execFileSync(node,["-m","tests.e2e.unrelated"]);\n'
            'const button=n=>page.getByRole("button",{name:n,exact:true});\n'
            'await button("Save action").click();\n'
            "const ignored = 'button(\"Unused action\").click()';\n"
        ),
    )
    put(
        "packages/tools/visitor.py",
        (
            "import ast\nclass Calls(ast.NodeVisitor):\n"
            "    def visit_Call(self, node): return 1\n"
            "    def unrelated(self): return 1\n"
            "class Other(ast.NodeVisitor):\n"
            "    def visit_Call(self, node): return 1\n"
            "def inspect():\n    Calls().visit(ast.parse('x()'))\n"
        ),
    )
    put(
        "tests/test_registered.py",
        (
            "import subprocess, sys, runpy\nfrom pathlib import Path\n"
            "from packages.frontend.src.web_app.bridge import harvest\n"
            "from packages.tools.receipt import verify\nfrom packages.tools.visitor import inspect\n"
            "ROOT=Path(__file__).resolve().parents[1]\n"
            "def test_import(): assert harvest()==1\n"
            "def test_comparison():\n"
            '    first=(ROOT / "packages/tools/first.py").read_text()\n'
            '    other=(ROOT / "packages/tools/second.py").read_text()\n'
            '    assert first.index("marker(") < first.index("after(")\n'
            '    assert "duplicated(" in first\n'
            "def test_identity(): verify(ROOT, {})\n"
            'def test_inline():\n    subprocess.run([sys.executable, "-c", "from packages.tools.inline import selected; selected()"], check=True)\n'
            '    runpy.run_module("tests.direct_module", run_name="__main__")\n'
            '    runpy.run_path("tests/direct_path.py", run_name="__main__")\n'
            '    runpy.run_module("tests.other_name", run_name="shadow")\n'
            'def test_browser(): return (ROOT / "tests/e2e/flow.cjs").read_text()\n'
            "def test_visitor(): inspect()\n"
        ),
    )
    before = commit("Register precise references")
    for path in (
        shared,
        first,
        second,
        source,
        "tests/lookalike.py",
        "packages/tools/inline.py",
        "tests/direct_module.py",
        "tests/direct_path.py",
        "tests/other_name.py",
        "tests/e2e/snapshot.py",
        "tests/e2e/snapshot_fallback.py",
        "tests/e2e/unrelated.py",
        "packages/frontend/src/web_app/panel.py",
        "packages/tools/visitor.py",
    ):
        content = (
            Path(path)
            .read_text()
            .replace("return 1", "return 3")
            .replace("return 2", "return 4")
            .replace("+ 1", "+ 3")
        )
        put(path, content)
    changed = commit("Modify exact and unrelated sources")
    result = impact(before, changed)
    linked = {cid: set(row["symbols"]) for cid, row in result["links"].items()}
    assert linked["QA-001"] == {"packages.model.src.shared.actual"}
    assert linked["QA-002"] == {"packages.tools.first.selected", "packages.tools.first.finish"}
    assert linked["QA-003"] == {"tests.runner.real", "tests.runner.internal"}
    assert "当時のソース原本SHA照合" in result["links"]["QA-003"]["via"]
    assert linked["QA-004"] == {
        "packages.tools.inline.selected",
        "tests.direct_module.selected",
        "tests.direct_path.selected",
    }
    assert linked["QA-005"] == {
        "packages.frontend.src.web_app.panel.selected",
        "tests.e2e.snapshot.selected",
        "tests.e2e.snapshot_fallback.selected",
    }
    assert linked["QA-006"] == {"packages.tools.visitor.Calls.visit_Call"}
    assert {
        "packages.model.src.shared.unreferenced",
        "packages.tools.first.ambiguous_a",
        "packages.tools.first.ambiguous_b",
        "packages.tools.second.selected",
        "tests.lookalike.unrelated",
        "packages.tools.inline.unused",
        "tests.direct_module.unused",
        "tests.direct_path.unused",
        "tests.other_name.selected",
        "packages.frontend.src.web_app.panel.other",
        "tests.e2e.snapshot.unused",
        "tests.e2e.unrelated.selected",
        "packages.tools.visitor.Calls.unrelated",
        "packages.tools.visitor.Other.visit_Call",
    } <= set(result["untraced"])
    # importのみの差分（関数ASTは同じ）も、実参照先変更として検出する。
    put(bridge, bridge_source.replace("packages.model.src.shared", "packages.model.src.other"))
    retargeted = commit("Change package import target")
    result = impact(changed, retargeted)
    assert result["changes"]["tests.test_registered.test_import"] == "変更"
    assert result["links"]["QA-001"]["symbols"] == ["tests.test_registered.test_import"]
    # Pathの文言だけで同名候補を付けず、helperの変数衝突も展開しない。
    put(
        "tests/e2e/flow.cjs",
        Path("tests/e2e/flow.cjs").read_text()
        + '\nfunction another(button){ button("Unused action").click(); }\n',
    )
    shadowed = commit("Add ambiguous browser helper")
    put(
        "packages/frontend/src/web_app/panel.py",
        Path("packages/frontend/src/web_app/panel.py").read_text().replace("return 3", "return 5"),
    )
    last = commit("Change browser sources with shadowed helper")
    result = impact(shadowed, last)
    assert "QA-005" not in result["links"]
    assert set(result["untraced"]) == {
        "packages.frontend.src.web_app.panel.selected",
        "packages.frontend.src.web_app.panel.other",
    }

    # 固定tupleの実生成型を明示呼出へ接続する。再代入・曖昧な戻り・要素数不一致は推定しない。
    put(
        "packages/model/src/pair.py",
        "class Grid:\n    def append(self): return 1\n    def unused(self): return 1\n",
    )
    put(
        "tests/pair.py",
        "from packages.model.src.pair import Grid\n"
        "def model():\n    grid = Grid()\n    return grid, 'id'\n"
        "def wrap():\n    grid, ident = model()\n    return grid, ident\n"
        "def ambiguous(flag):\n    if flag: return Grid(), 'id'\n    return None, 'id'\n"
        "def star(): return *[], Grid()\n"
        "def generator():\n    yield Grid()\n    return Grid(), 'id'\n",
    )
    put(
        "tests/test_pair.py",
        "from tests.pair import model, wrap, ambiguous, star, generator\n"
        "def test_pair():\n    grid, ident = model()\n    grid.append()\n"
        "def test_wrapped():\n    grid, ident = wrap()\n    grid.append()\n"
        "def test_rebound():\n    grid, ident = model()\n    grid = None\n    grid.append()\n"
        "def test_ambiguous():\n    grid, ident = ambiguous(False)\n    grid.append()\n"
        "def test_bad_arity():\n    grid, ident, another = model()\n    grid.append()\n"
        "def test_unrelated():\n    grid, ident = model()\n    grid.other()\n"
        "def test_shadow():\n    def model(): return None, None\n    grid, ident = model()\n    grid.append()\n"
        "def test_star():\n    ident, grid = star()\n    grid.append()\n"
        "def test_generator():\n    grid, ident = generator()\n    grid.append()\n",
    )
    registry = json.loads(Path("packages/tools/ci/conditions.json").read_text())
    registry["QA"]["conditions"].update(
        {
            f"QA-{i:03}": f"test_{name}"
            for i, name in enumerate(
                (
                    "pair",
                    "wrapped",
                    "rebound",
                    "ambiguous",
                    "bad_arity",
                    "unrelated",
                    "shadow",
                    "star",
                    "generator",
                ),
                7,
            )
        }
    )
    put("packages/tools/ci/conditions.json", json.dumps(registry))
    pair_start = commit("Introduce independently registered tuple tests")
    put(
        "packages/model/src/pair.py",
        "class Grid:\n    def append(self): return 2\n    def unused(self): return 2\n",
    )
    pair_changed = commit("Change tuple methods without recorded reason")
    result = impact(pair_start, pair_changed)
    assert set(result["links"]) == {"QA-007", "QA-008"}
    assert all(row["symbols"] == ["packages.model.src.pair.Grid.append"] for row in result["links"].values())
    assert result["untraced"] == ["packages.model.src.pair.Grid.unused"]
    from packages.tools.ci.history import integration_reasons

    assert integration_reasons(pair_changed, pair_start, {}) == {
        "status": "Gitに明記なし（件名のみ）",
        "entries": [],
    }


def check_product_pr_impact(tmp_path, monkeypatch, expected_error):
    from packages.tools.ci.gates import validate_direct_impact
    from packages.tools.ci.history_impact import pr_impact, validate_pr_impact_partition

    root = tmp_path / "direct-pr"
    root.mkdir()
    monkeypatch.chdir(root)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    registry = {"QA": {"operations": [], "conditions": {"QA-001": "test_actual", "QA-002": "test_other"}}}
    put("packages/tools/ci/conditions.json", json.dumps(registry))
    helper = "def actual(): return 1\ndef unused(): return 2\n"
    file = "packages/backend/src/helper.py"
    put(file, helper)
    put("packages/backend/src/service.py", "from .helper import actual as step\ndef action(): return step()\n")
    source = (
        "from packages.backend.src.service import action\n"
        "def test_actual(): return action()\n"
        "def test_other():\n    action = lambda: 0\n    return action()\n"
    )
    put("tests/test_actual.py", source)
    before = commit("Introduce explicit helper chain")
    put(file, helper.replace("return 1", "return 3").replace("return 2", "return 4"))
    put("packages/frontend/public/generated.js", "const value = 1;\n")
    after = commit("Change product only")
    report = pr_impact(before, after)
    first, second = "tests/test_actual.py::test_actual", "tests/test_actual.py::test_other"
    tests = {first: "actual", second: "unrelated"}
    assert report["source"] == after and report["base"] == before
    assert report["required"] == {"QA-001": first}
    assert report["direct"]["QA-001"]["symbols"] == ["packages.backend.src.helper.actual"]
    assert set(report["full"]["untraced"]) == {
        "packages.backend.src.helper.unused",
        "packages/frontend/public/generated.js",
    }
    assert report["full"]["changes"]["packages/frontend/public/generated.js"] == "追加"
    assert report["full"]["unparsed"] == [] and report["direct_not_required"] == []
    assert report["paths"] == [file, "packages/frontend/public/generated.js"]
    with expected_error(ValueError, match="分母・未追跡"):
        validate_pr_impact_partition(report | {"full": report["full"] | {"untraced": []}})
    with expected_error(ValueError, match="分母・未追跡"):
        validate_pr_impact_partition(report | {"required": {}})
    # 同じbase/headのPR本文editedを想定し、別の登録済みIDへの付替えも拒否する。
    good = f"要件への影響：機能変更\n受入変更理由：判定値を変更\n要件対応：QA-001 {first}"
    bad = f"要件への影響：機能変更\n受入変更理由：判定値を変更\n要件対応：QA-002 {second}"
    valid = validate_impact_declaration(good, registry, tests, registry, tests)
    validate_direct_impact(good, valid, report)
    edited = validate_impact_declaration(bad, registry, tests, registry, tests)
    with expected_error(ValueError, match="明示呼出に対応する受入IDが不足"):
        validate_direct_impact(bad, edited, report)
    unchanged = "要件への影響なし：既存契約のまま内部処理を変更"
    decision = validate_impact_declaration(unchanged, registry, tests, registry, tests)
    with expected_error(ValueError, match="維持理由が不足"):
        validate_direct_impact(unchanged, decision, report)
    with expected_error(ValueError, match="不一致"):
        validate_direct_impact(unchanged + f"\n影響候補維持理由：QA-002 {second} 誤対応", decision, report)
    validate_direct_impact(
        unchanged + f"\n影響候補維持理由：QA-001 {first} 呼出先の契約は同じとする宣言", decision, report
    )
    # 同一GitでPR本文・第一親を独立特定し、候補receiptの改変/欠測を拒否する。
    import hashlib

    from packages.tools.ci import gates

    producer = {"sha": after, "repository": "org/repo", "run": "7", "pr": "2", "event": "pull_request"}
    assert gates.impact_base(before, producer) == (after, before)
    for kind in ("push", "schedule"):
        assert gates.impact_base(None, producer | {"event": kind}) == (after, before)
    assert gates.impact_base(None, None) == (after, before)
    with expected_error(ValueError, match="基準と実行種別"):
        gates.impact_base(None, producer)
    with expected_error(ValueError, match="基準と実行種別"):
        gates.impact_base(before, producer | {"event": "push"})
    with expected_error(ValueError, match="実行種別"):
        gates.impact_base(None, producer | {"event": "workflow_dispatch"})
    with expected_error(ValueError, match="未確定"):
        gates.impact_base(before, producer | {"sha": before})
    put(file, helper)
    with expected_error(ValueError, match="未確定"):
        gates.impact_base(before, producer)
    command("checkout", "--", file)
    with monkeypatch.context() as context:
        original_git = gates.git
        context.setattr(
            gates,
            "git",
            lambda *args: "true" if args == ("rev-parse", "--is-shallow-repository") else original_git(*args),
        )
        with expected_error(ValueError, match="完全なGit履歴"):
            gates.impact_base(before, producer)
    event = tmp_path / "event.json"
    event_body = {"pull_request": {"head": {"sha": after}, "base": {"sha": before}, "body": good}}
    event.write_text(json.dumps(event_body))
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    assert gates.impact_body(after, before) == good
    with expected_error(ValueError, match="比較版"):
        gates.impact_body(after, after)
    with expected_error(ValueError, match="比較版"):
        gates.impact_body(before, before)
    event_body["pull_request"]["body"] = None
    event.write_text(json.dumps(event_body))
    assert gates.impact_body(after, before) == ""
    event_body["pull_request"]["body"] = True
    event.write_text(json.dumps(event_body))
    with expected_error(ValueError, match="本文が不正"):
        gates.impact_body(after, before)
    event_body["pull_request"]["body"] = good
    event.write_text(json.dumps(event_body))
    receipt = report | {
        "producer": producer,
        "attempt": 1,
        "declaration": {
            "status": "照合済み",
            "body_sha256": hashlib.sha256(good.encode()).hexdigest(),
            "classification": valid["classification"],
            "links": valid["links"],
        },
    }
    directory = tmp_path / "pr-impact-artifact"
    directory.mkdir()
    saved = directory / "pr-impact.json"
    saved.write_text(gates.impact_bytes(receipt))
    monkeypatch.setenv("VERIFIED_COMMIT", after)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")

    def replay(out):
        # 本体の直接関数追跡を実Gitから再計算する。全製品registryを要するG1の代りに
        # この隔離正本では同じ宣言検査とreceiptを構成する。
        assert out != directory
        fresh = pr_impact(before, after)
        body = gates.impact_body(after, before)
        declare = validate_impact_declaration(body, registry, tests, registry, tests)
        validate_direct_impact(body, declare, fresh)
        data = fresh | {
            "producer": producer,
            "attempt": 1,
            "declaration": {
                "status": "照合済み",
                "body_sha256": hashlib.sha256(body.encode()).hexdigest(),
                "classification": declare["classification"],
                "links": declare["links"],
            },
        }
        (out / "pr-impact.json").write_text(gates.impact_bytes(data))

    with monkeypatch.context() as context:
        context.setattr(gates, "references", replay)
        gates.verify_impact_saved(saved, 1)
        for bad_receipt in (
            receipt | {"source": before},
            receipt | {"base": after},
            receipt | {"producer": producer | {"run": "8"}},
            receipt | {"attempt": 2},
            receipt | {"full": report["full"] | {"untraced": []}},
            receipt | {"declaration": receipt["declaration"] | {"status": "未検証"}},
            receipt | {"declaration": receipt["declaration"] | {"body_sha256": "0" * 64}},
        ):
            saved.write_text(gates.impact_bytes(bad_receipt))
            with expected_error(ValueError, match="独立再計算"):
                gates.verify_impact_saved(saved, 1)
        saved.write_text(gates.impact_bytes(receipt))
        event_body["pull_request"]["body"] = good + "\n追記した説明"
        event.write_text(json.dumps(event_body))
        with expected_error(ValueError, match="独立再計算"):
            gates.verify_impact_saved(saved, 1)
        event_body["pull_request"]["body"] = good
        event.write_text(json.dumps(event_body))
        for wrong_attempt in (0, 2, True):
            with expected_error(ValueError, match="試行"):
                gates.verify_impact_saved(saved, wrong_attempt)
        context.delenv("VERIFIED_COMMIT")
        with expected_error(ValueError, match="試行"):
            gates.verify_impact_saved(saved, 1)
        context.setenv("VERIFIED_COMMIT", after)
        extra = directory / "extra.json"
        extra.write_text("{}")
        with expected_error(ValueError, match="余剰"):
            gates.verify_impact_saved(saved, 1)
        extra.unlink()
        saved.unlink()
        with expected_error(ValueError, match="欠落"):
            gates.verify_impact_saved(saved, 1)
        saved.symlink_to(event)
        with expected_error(ValueError, match="欠落"):
            gates.verify_impact_saved(saved, 1)
        saved.unlink()
        saved.write_text(gates.impact_bytes(receipt))
        alias = tmp_path / "impact-link"
        alias.symlink_to(directory, target_is_directory=True)
        with expected_error(ValueError, match="欠落"):
            gates.verify_impact_saved(alias / "pr-impact.json", 1)
        with expected_error(ValueError, match="欠落"):
            gates.verify_impact_saved(directory / "wrong.json", 1)
    # ソースの意味が変わらない移動は除外するが、未知資材や読取不能は全量に残す。
    put(file, "# comment\n\n" + Path(file).read_text())
    moved = commit("Move only")
    clean = pr_impact(after, moved)
    assert not clean["required"] and not clean["full"]["changes"]
    put("packages/backend/src/broken.py", "def ???\n")
    broken = commit("Malformed source")
    assert pr_impact(moved, broken)["full"]["unparsed"] == ["packages/backend/src/broken.py: SyntaxError"]


def test_pr_impact_declaration(expected_error, tmp_path, monkeypatch):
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
    import ast

    import yaml

    workflow = Path(".github/workflows/check.yml").read_text()
    review = yaml.safe_load(Path(".github/workflows/review.yml").read_text())
    assert review[True]["pull_request"] == {"types": ["edited"], "branches": ["main"]}
    assert "edited" not in yaml.safe_load(workflow)[True]["pull_request"]["types"]
    assert any(
        step.get("run") == "uv run --locked python -m packages.tools.ci.review_check"
        for step in review["jobs"]["review"]["steps"]
    )
    checker = ast.parse(Path("packages/tools/ci/review_check.py").read_text())
    [main] = [node for node in checker.body if isinstance(node, ast.FunctionDef) and node.name == "main"]
    assert any(
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Call)
        and ast.unparse(statement.value.func) == "gates.references"
        for statement in main.body
    )
    jobs = yaml.safe_load(workflow)["jobs"]
    assert any(
        step.get("run") == "uv run --locked python -m packages.tools.ci.gates references"
        for step in jobs["references"]["steps"]
    )
    source = Path("packages/tools/ci/gates.py").read_text()
    [entry] = [
        node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef) and node.name == "references"
    ]
    calls = {
        node.func.id for node in ast.walk(entry) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert {"reason_changed", "dependency_reason_changed", "validate_impact_declaration"} <= calls
    assert "要件対応：" in Path(".github/pull_request_template.md").read_text()
    assert "validate_direct_impact" in calls and "pr_impact" in calls
    check_product_pr_impact(tmp_path, monkeypatch, expected_error)


def test_typed_and_browser_history_candidates(tmp_path, monkeypatch):
    """明示型・validator・DOM操作から当時の条件を逆引きし、無関係な型・普通のメソッド・コメントを候補にしない。"""
    from packages.tools.ci.history_impact import impact

    root = tmp_path / "typed-repo"
    root.mkdir()
    monkeypatch.chdir(root)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    put(
        "packages/tools/ci/conditions.json",
        json.dumps(
            {
                "QA": {
                    "operations": [],
                    "conditions": {
                        "QA-001": "test_storage",
                        "QA-002": "test_grid",
                        "QA-003": "test_schema",
                        "QA-004": "test_browser",
                    },
                }
            }
        ),
    )
    store = (
        "from contextlib import contextmanager as context\n"
        "class Store:\n"
        "    def read(self): return 1\n"
        "    def from_fixture(self): return 1\n"
        "    def unused(self): return 1\n"
        "class Other:\n"
        "    def read(self): return 1\n"
        "@context\n"
        "def tx(): yield Store()\n"
        "@context\n"
        "def ambiguous(flag):\n"
        "    if flag: yield Store()\n"
        "    else: yield Other()\n"
    )
    schema = (
        "from pydantic import BaseModel, model_validator as validator\n"
        "class Contract(BaseModel):\n"
        "    @validator(mode='after')\n"
        "    def validate(self):\n"
        "        assert 1\n"
        "        return self\n"
        "    @other_decorator\n"
        "    def ignored(self): return 1\n"
    )
    ui = (
        "from puepy import t as tag\n"
        "from widgets import field, button\n"
        "class Grid:\n"
        "    def move(self): return 1\n"
        "    def unused(self): return 1\n"
        "def grid_factory():\n"
        "    value = Grid()\n"
        "    return value\n"
        "class Editor:\n"
        "    def __init__(self): self.grid = Grid()\n"
        "    def click(self): return self.grid.move()\n"
        "    def callback(self): return 1\n"
        "def forward(editor): return editor.callback()\n"
        "def helper_panel():\n"
        "    field('helper-field')\n"
        "    button('Helper action')\n"
        "    return forward(Editor()) + 1\n"
        "def duplicate_a(): return tag.button('Same action', title='1')\n"
        "def duplicate_b(): return tag.button('Same action', title='1')\n"
        "def short_role(): return tag.button('Short action', title='1')\n"
        "def longer_role(): return tag.button('Short action extra', title='1')\n"
        "def panel(): return tag.button(id='save-control', on_click=Editor().click, title='1')\n"
        "def unused(): return tag.button(id='unused-control', title='1')\n"
        "def hidden(): return tag.button(id='comment-control', title='1')\n"
        "def string_only(): return tag.button(id='string-control', title='1')\n"
        "def shadowed(): return tag.button(id='alias-control', title='1')\n"
        "def unrelated_id(): return not_dom(id='fake-control', value='1')\n"
    )
    put("packages/database/src/store.py", store)
    put("packages/backend/src/schemas.py", schema)
    put("packages/frontend/src/web_app/panel.py", ui)
    put(
        "packages/frontend/src/web_app/widgets.py",
        "from puepy import t\ndef field(key): return t.input(id=key)\ndef button(label): return t.button(label)\n",
    )
    put(
        "packages/backend/src/wiki.py",
        "class Wiki:\n    def __init__(self, db): self.db = db\n",
    )
    put(
        "tests/conftest.py",
        "import pytest\n"
        "from packages.backend.src.wiki import Wiki\n"
        "from packages.database.src.store import tx\n"
        "@pytest.fixture\n"
        "def wiki():\n"
        "    with tx() as db: yield Wiki(db)\n",
    )
    put(
        "tests/test_edges.py",
        "from pathlib import Path\n"
        "from packages.database.src.store import tx, ambiguous\n"
        "from packages.frontend.src.web_app.panel import grid_factory\n"
        "from packages.backend.src.schemas import Contract\n"
        "def test_storage(wiki):\n"
        "    local = wiki.db\n"
        "    local.read()\n"
        "    local.from_fixture()\n"
        "    with tx() as db: db.read()\n"
        "    with ambiguous(True) as other: other.read()\n"
        "def test_grid():\n"
        "    grid = grid_factory()\n"
        "    grid.move()\n"
        "def test_schema(): return Contract()\n"
        "def test_browser(): return Path('tests/e2e/flow.cjs').read_text()\n",
    )
    put(
        "tests/e2e/flow.cjs",
        'const save = page.locator("#save-control");\n'
        "await save.click();\n"
        'await page.locator("#helper-field").fill("value");\n'
        'await page.getByRole("button",{name:"Helper action",exact:true}).click();\n'
        'await page.getByRole("button",{name:"Same action"}).click();\n'
        'await page.getByRole("button",{name:"Short action"}).click();\n'
        'const unused = page.locator("#unused-control");\n'
        '// await page.locator("#comment-control").click();\n'
        '/* await page.locator("#comment-control").fill("fake"); */\n'
        "const source = 'await page.locator(\"#string-control\").click();';\n"
        'function a(){ const alias = page.locator("#alias-control"); }\n'
        "function b(){ const alias = other; alias.click(); }\n"
        'await page.locator("#fake-control").click();\n',
    )
    before = commit("Register independent evidence")
    put("packages/database/src/store.py", store.replace("return 1", "return 2"))
    put("packages/backend/src/schemas.py", schema.replace("assert 1", "assert 2").replace("return 1", "return 2"))
    put(
        "packages/frontend/src/web_app/panel.py",
        ui.replace("return 1", "return 2")
        .replace("'1'", "'2'")
        .replace("forward(Editor()) + 1", "forward(Editor()) + 2"),
    )
    after = commit("Change exact definitions")
    result = impact(before, after)
    detected = {cid: set(row["symbols"]) for cid, row in result["links"].items()}
    assert detected["QA-001"] == {
        "packages.database.src.store.Store.read",
        "packages.database.src.store.Store.from_fixture",
    }
    assert detected["QA-002"] == {"packages.frontend.src.web_app.panel.Grid.move"}
    assert detected["QA-003"] == {"packages.backend.src.schemas.Contract.validate"}
    assert {
        "packages.frontend.src.web_app.panel.panel",
        "packages.frontend.src.web_app.panel.helper_panel",
        "packages.frontend.src.web_app.panel.Editor.callback",
    } <= detected["QA-004"]
    assert "当時のCJS明示操作要素" in result["links"]["QA-004"]["via"]
    assert {
        "packages.database.src.store.Store.unused",
        "packages.database.src.store.Other.read",
        "packages.backend.src.schemas.Contract.ignored",
        "packages.frontend.src.web_app.panel.Grid.unused",
        "packages.frontend.src.web_app.panel.unused",
        "packages.frontend.src.web_app.panel.hidden",
        "packages.frontend.src.web_app.panel.string_only",
        "packages.frontend.src.web_app.panel.shadowed",
        "packages.frontend.src.web_app.panel.unrelated_id",
        "packages.frontend.src.web_app.panel.duplicate_a",
        "packages.frontend.src.web_app.panel.duplicate_b",
        "packages.frontend.src.web_app.panel.short_role",
        "packages.frontend.src.web_app.panel.longer_role",
    } <= set(result["untraced"])
    put(
        "packages/frontend/src/web_app/panel.py", "\n" + Path("packages/frontend/src/web_app/panel.py").read_text()
    )
    moved = commit("Move unrelated lines")
    assert impact(after, moved)["changes"] == {}


def test_history_condition_identity_lifetime(tmp_path, monkeypatch, expected_error, request):
    """初回登録から廃止・復元不能版をまたぐ固定IDの再利用を拒否し、同名検査や重複IDの誤帰属を防ぐ。"""
    from packages.tools.ci.history import history, module, remember_conditions, snapshot, test_fingerprints

    repo = tmp_path / "repo"
    repo.mkdir()
    monkeypatch.chdir(repo)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    catalog = Path("packages/tools/ci/conditions.json")
    base = {"QA": {"operations": [], "conditions": {"QA-001": "test_save", "QA-002": "test_unique"}}}
    put(str(catalog), json.dumps(base))
    put("tests/test_original.py", "def test_save(): return 1\ndef test_unique(): return 1\n")
    initial = commit("Register fixed identities")
    put(str(catalog), "{")
    gap = commit("Historical format not readable")
    put(str(catalog), json.dumps(base))
    recovered = commit("Same identities after historical gap")
    out = tmp_path / "evidence"
    out.mkdir()
    history(out)
    rows = json.loads((out / "history.json").read_text())
    assert "既知の固定ID 2 件" in (out / "history.md").read_text()
    assert [r["sha"] for r in rows] == [initial, gap, recovered]
    assert rows[1]["status"] == "旧形式を復元できず"
    assert rows[2]["status"] == "第一親を復元できず比較不能"
    assert rows[2]["recorded_reason"]["status"] == "Gitに明記なし（件名のみ）"

    # 以前の条件が削除された後は同じ名前であっても復活させない。
    retired = {"QA": {"operations": [], "conditions": {"QA-002": "test_unique"}}}
    put(str(catalog), json.dumps(retired))
    gone = commit("Remove fixed identity")
    history(out)
    prior = (out / "history.json").read_bytes()
    assert json.loads(prior)[-1]["changes"] == [["QA-001", "廃止", "tests/test_original.py::test_save"]]
    for name in ("test_save", "test_other"):
        put(
            str(catalog),
            json.dumps({"QA": {"operations": [], "conditions": {"QA-001": name, "QA-002": "test_unique"}}}),
        )
        put("tests/test_other.py", "def test_other(): return 9\n")
        commit("Attempt to reuse retired identity")
        with expected_error(ValueError, match="固定ID再利用"):
            history(out)
        assert (out / "history.json").read_bytes() == prior
        command("reset", "--hard", gone)  # 合成リポジトリだけの分岐を戻す。

    # 台帳が読めない時期の前後も、既知だったIDから別の検査へ替えることを拒否する。
    command("reset", "--hard", gap)
    put(
        str(catalog),
        json.dumps({"QA": {"operations": [], "conditions": {"QA-001": "test_other", "QA-002": "test_unique"}}}),
    )
    put("tests/test_other.py", "def test_other(): return 9\n")
    commit("Change known identity after unreadable registry")
    with expected_error(ValueError, match="固定ID再利用"):
        history(out)
    assert (out / "history.json").read_bytes() == prior

    # 検査名の衝突は静的な参照先を限定できない。後から読んだファイルを候補にしない。
    command("reset", "--hard", recovered)
    put("tests/test_conflict.py", "def test_save(): return 2\n")
    collision = commit("Duplicate test name")
    points = snapshot(collision)
    assert points["QA-001"][1] == "当時の検査先不明::test_save"
    assert points["QA-002"][1] == "tests/test_original.py::test_unique"
    assert "test_save" not in test_fingerprints(
        {
            "tests/test_a.py": "def test_save(): return 1",
            "tests/test_b.py": "def test_save(): return 2",
        },
        load=module,
    )
    history(out)
    # 古いJSON台帳にも固定IDを重複して掲載し、別の要件群の検査へ置き換えない。
    duplicate = base | {"OTHER": {"operations": [], "conditions": {"QA-001": "test_other"}}}
    put(str(catalog), json.dumps(duplicate))
    commit("Duplicate condition ID")
    with expected_error(ValueError, match="固定IDが重複"):
        history(out)
    from packages.tools.ci.history_impact import catalog_blob

    blob = command("rev-parse", "HEAD:" + catalog.as_posix())
    assert catalog_blob(blob) is None

    known = {}
    remember_conditions(known, {"QA-010": ("test_before", "a.py", "body")})
    remember_conditions(known, None)
    remember_conditions(known, {"QA-010": ("test_before", "b.py", "body")})
    remember_conditions(known, {"QA-010": (None, "廃止", "body")})
    with expected_error(ValueError, match="固定ID再利用"):
        remember_conditions(known, {"QA-010": ("test_before", "b.py", "body")})
    request.node.user_properties.append(
        (
            "history_identity_measurement",
            json.dumps(
                {
                    "retired_reuse_rejections": 2,
                    "unreadable_gap_rejections": 1,
                    "explicit_retirement_rejections": 1,
                    "duplicate_test_unknown": True,
                    "duplicate_condition_rejected": True,
                }
            ),
        )
    )


def test_pr_dependency_change_and_current_history_scope(expected_error):
    """検査の相対・関数内importとfixtureの間接変更をPRに対応付け、歴史的未追跡を現況と混同しない。"""
    import copy

    from packages.tools.ci.gates import dependency_reason_changed
    from packages.tools.ci.history import dependency_changed_tests, history_summary
    from packages.tools.ci.history_impact import current_untraced_scope, trace_links

    source = {
        "tests/test_flow.py": (
            "from .helper import outer\n"
            "def test_direct(): assert outer()==1\n"
            "def test_fixture(value): assert value==1\n"
            "def test_local():\n    from . import helper as h\n    assert h.outer()==1\n"
            "def test_dotted():\n    import tests.helper\n    assert tests.helper.outer()==1\n"
            "def test_unrelated(): assert True\n"
        ),
        "tests/conftest.py": (
            "from pytest import fixture\nfrom .leaf import value as helper\n"
            "@fixture\ndef value(): return helper()\n"
        ),
        "tests/helper.py": "from .leaf import value\ndef outer(): return value()\ndef unused(): return 2\n",
        "tests/leaf.py": "def value(): return 1\n",
    }
    changed = source | {"tests/leaf.py": "def value(): return 2\n"}
    affected = dependency_changed_tests(source, changed)
    names = ("test_direct", "test_fixture", "test_local", "test_dotted")
    assert affected == {f"tests/test_flow.py::{name}" for name in names}
    for body in ("要件への影響：機能変更", "要件への影響:機能追加\r\n"):
        with expected_error(ValueError, match="受入変更理由"):
            dependency_reason_changed(body, affected)
    dependency_reason_changed("要件への影響：機能変更\n受入変更理由：検査fixtureの計算結果変更を確認", affected)
    dependency_reason_changed("要件への影響なし：検査補助だけを変更", affected)
    dependency_reason_changed("要件への影響：機能変更", set())

    assert not dependency_changed_tests(source, source | {"tests/helper.py": "\n" + source["tests/helper.py"]})
    assert not dependency_changed_tests(
        source, source | {"tests/helper.py": source["tests/helper.py"].replace("return 2", "return 3")}
    )
    records = {"QA": {"operations": [], "conditions": {f"QA-{i:03}": name for i, name in enumerate(names, 1)}}}
    tests = {f"tests/test_flow.py::{name}": "同じ検査説明" for name in names}
    declaration = "要件への影響：機能変更\n" + "\n".join(
        f"要件対応：QA-{i:03} tests/test_flow.py::{name}" for i, name in enumerate(names, 1)
    )
    assert len(validate_impact_declaration(declaration, records, tests, records, tests, affected)["links"]) == 4
    with expected_error(ValueError, match="新規・変更受入ID.*QA-004"):
        validate_impact_declaration(
            "\n".join(declaration.splitlines()[:-1]), records, tests, records, tests, affected
        )
    # 影響なしの明示根拠と静的検査候補は区別する。静的参照そのものだけでは業務意味変更は証明できない。
    assert (
        validate_impact_declaration(
            "要件への影響なし：検査の補助実装だけを変更", records, tests, records, tests, affected
        )["classification"]
        == "影響なし"
    )

    # 同じ実装定義に複数の公開操作を登録しても一方へ誤帰属させない。
    nodes = {
        "tests.test_flow.test_direct": {"path": "tests/test_flow.py", "symbol": "test_direct"},
        "tests.test_flow.test_local": {"path": "tests/test_flow.py", "symbol": "test_local"},
        "pkg.endpoint": {"path": "packages/backend/src/api.py", "symbol": "endpoint"},
    }
    registry = {
        "QA": {"operations": ["GET /one"], "conditions": {"QA-001": "test_direct"}},
        "PUB": {"operations": ["POST /two"], "conditions": {"PUB-001": "test_local"}},
    }
    edges = {"pkg.endpoint": {"pkg.changed"}}
    collected = (
        nodes,
        edges,
        {"GET /one": "pkg.endpoint", "POST /two": "pkg.endpoint"},
        registry,
        {"pkg.changed": "hash", "pkg.unlinked": "hash"},
        [],
        {},
        {},
        {},
    )
    links, operations, tracked = trace_links(collected, {"pkg.changed"})
    assert set(links) == {"QA-001", "PUB-001"} and tracked == {"pkg.changed"}
    assert operations == {"GET /one": {"pkg.changed"}, "POST /two": {"pkg.changed"}}
    historical = {"status": "静的影響候補あり", "links": {}, "changes": {}, "operations": {}, "unparsed": []}
    unknown = {"status": "Gitに明記なし（件名のみ）", "entries": []}
    rows = [
        {
            "sha": "a",
            "first_parent": None,
            "status": "変更あり",
            "recorded_reason": unknown,
            "implementation_impact": historical | {"untraced": ["pkg.changed", "pkg.removed", "pkg.unlinked"]},
        },
        {
            "sha": "b",
            "first_parent": "a",
            "status": "受入テスト定義の変更なし",
            "recorded_reason": unknown,
            "implementation_impact": historical | {"untraced": ["pkg.changed"]},
        },
    ]
    before = copy.deepcopy(rows)
    scope = current_untraced_scope(rows, collected)
    assert scope == {
        "linked": ["pkg.changed"],
        "unlinked": ["pkg.unlinked"],
        "unresolved": [],
        "not_identified": ["pkg.removed"],
    }
    unknown_scope = current_untraced_scope(rows, (*collected[:3], None, *collected[4:]))
    assert unknown_scope["unresolved"] == ["pkg.changed", "pkg.unlinked"]
    assert unknown_scope["not_identified"] == ["pkg.removed"]
    text = "\n".join(history_summary(rows, "b", 2, scope))
    assert "静的未追跡：延べ4件（異なる識別子3件）" in text
    assert "現行定義あり・静的対応候補未特定：1件" in text
    assert "Gitに明記なし（件名のみ） 2版" in text
    assert rows == before
    with expected_error(ValueError, match="現行照合の分類"):
        history_summary(rows, "b", 2, scope | {"linked": ["pkg.unlinked"]})


def test_observed_session_and_field_history_boundaries(expected_error):
    """実公開OpenAPIの認証契約と入力訂正の実関数を独立観測し、要件影響の明示候補を保つ。"""
    import ast
    from types import SimpleNamespace

    from fastapi.openapi.utils import get_openapi

    from packages.backend.src.api import app
    from packages.backend.src.responses.security import session_contract

    def build():
        return get_openapi(
            title=app.title,
            version=app.version,
            description=app.description,
            openapi_version=app.openapi_version,
            routes=app.routes,
            servers=app.servers,
        )

    # 実公開操作から毎回作る未加工のOpenAPIと、実際の認証・権限ラッパーを照合する。
    raw = build()
    assert "security" not in raw
    wrapped = session_contract(build, app.routes)()
    assert wrapped == app.openapi()
    assert wrapped["security"] == [{"accessToken": [], "browserSession": []}]
    assert wrapped["components"]["securitySchemes"]["browserSession"]["in"] == "cookie"
    assert all(
        row["x-fumitsugi-permission"] and {"403", "404", "500", "503"} <= row["responses"].keys()
        for operations in wrapped["paths"].values()
        for row in operations.values()
    )
    with expected_error(ValueError, match="権限定義とAPIの差分"):
        session_contract(build, app.routes[:-1])()

    # JS/PyodideのDOM境界だけを隔離し、同一ソースの入力イベント処理自体を実行する。
    source = Path("packages/frontend/src/web_app/components/ui.py").read_text(encoding="utf-8")
    [function] = [
        node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef) and node.name == "mark_dirty"
    ]
    events = []
    state = {"dirty": False}
    buttons = []
    summary = SimpleNamespace(
        hidden=False,
        querySelectorAll=lambda _: list(buttons),
        querySelector=lambda _: buttons[0] if buttons else None,
    )
    edit_attributes = {}
    editor = SimpleNamespace(setAttribute=lambda key, value: edit_attributes.update({key: value}))
    target = SimpleNamespace(id="title", matches=lambda _: True, closest=lambda _: editor, invalid=False)

    def add_warning(field):
        button = SimpleNamespace(dataset=SimpleNamespace(field=field))
        button.parentElement = SimpleNamespace(remove=lambda: buttons.remove(button))
        buttons.append(button)

    scope = {
        "document": SimpleNamespace(getElementById=lambda name: summary if name == "validation" else None),
        "state": state,
        "inline_validation": lambda item: events.append(("inline", item.id)),
        "invalid_field": lambda item: item.invalid,
        "field_description": lambda item, *, invalid: events.append(("description", item.id, invalid)),
    }
    # 明示した1関数だけ。ブラウザーの網羅率と混同しない独立DOM境界検査。
    exec(compile(ast.Module(body=[function], type_ignores=[]), "<isolated-mark-dirty>", "exec"), scope)
    changed = scope["mark_dirty"]
    add_warning("title")
    add_warning("other")
    target.invalid = True
    changed(SimpleNamespace(target=target))
    assert events == [("inline", "title")] and len(buttons) == 2 and not summary.hidden and state["dirty"]
    assert edit_attributes == {"data-dirty": "true"}
    events.clear()
    target.invalid = False
    changed(SimpleNamespace(target=target))
    assert events == [("inline", "title"), ("description", "title", False)]
    assert [button.dataset.field for button in buttons] == ["other"] and not summary.hidden
    events.clear()
    target.id = "other"
    changed(SimpleNamespace(target=target))
    assert events == [("inline", "other"), ("description", "other", False)] and not buttons and summary.hidden
    events.clear()
    state["dirty"] = False
    edit_attributes.clear()
    target.matches = lambda _: False
    changed(SimpleNamespace(target=target))
    assert not events and not state["dirty"] and not edit_attributes and summary.hidden
