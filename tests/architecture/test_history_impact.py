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
