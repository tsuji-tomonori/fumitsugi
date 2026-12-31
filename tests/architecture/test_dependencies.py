"""本番コードの依存方向とブラウザー内の画面分割を検証する。"""

import ast
from importlib.util import resolve_name
from pathlib import Path

import pytest

PACKAGES = Path(__file__).resolve().parents[2] / "packages"
DEPENDENCIES = {
    "agent": set(),
    "backend": {"agent", "database", "model"},
    "database": set(),
    "frontend": set(),
    "infra": set(),
    "model": set(),
    "tools": {"agent", "backend", "database", "frontend", "infra", "model"},
}
FRAMEWORK_OWNERS = {
    "aws_cdk": {"infra"},
    "constructs": {"infra"},
    "fastapi": {"backend"},
    "starlette": {"backend"},
    "mangum": {"backend"},
    "sqlite3": {"database"},
    "psycopg": {"database"},
    "puepy": {"frontend"},
    "pyodide": {"frontend"},
    "js": {"frontend"},
    "onnxruntime": {"model"},
    "tokenizers": {"model"},
}
BROWSER = Path("packages/frontend/src/web_app")
BROWSER_EDGES = {
    ("manual", "guide"),
    ("manual", "articles"),
    ("manual", "controls"),
    ("approval_ui", "controls"),
    ("intake_ui", "controls"),
    ("reader", "controls"),
    ("shell", "controls"),
    ("ui", "controls"),
    ("workspace", "controls"),
    ("document_editor", "attachment_download"),
    ("document_editor", "controls"),
    ("document_editor", "editor"),
    ("document_editor", "markdown_import"),
    ("document_editor", "visuals"),
    ("formatting", "controls"),
    ("formatting", "visuals"),
    ("intake_ui", "visuals"),
    ("office_controls", "visuals"),
    ("office_ui", "visuals"),
    ("publication_review", "visuals"),
    ("reader", "reading"),
    ("reader", "visuals"),
    ("reader_ai", "controls"),
    ("reader_ai", "reading"),
    ("reader_ai", "visuals"),
    ("rich_editor", "document_editor"),
    ("rich_editor", "formatting"),
    ("shell", "visuals"),
    ("ui", "reading"),
    ("ui", "visuals"),
    ("workspace", "document_editor"),
    ("workspace", "visuals"),
    ("workspace", "office_ui"),
    ("office_ui", "controls"),
    ("office_view", "controls"),
    ("office_ui", "office_view"),
    ("office_ui", "office_charts"),
    ("office_ui", "office_controls"),
    ("office_ui", "office_mail"),
    ("office_ui", "office_paper"),
    ("office_ui", "office_reader"),
    ("office_ui", "office_text"),
    ("office_view", "office_text"),
    ("office_view", "office_charts"),
    ("office_controls", "controls"),
    ("office_controls", "office_reader"),
    ("office_controls", "office_mail"),
    ("office_controls", "office_text"),
    ("office_controls", "office_view"),
    ("office_grid", "office_view"),
    ("office_mail", "controls"),
    ("office_mail", "office_view"),
    ("office_reader", "controls"),
    ("office_reader", "office_grid"),
    ("office_reader", "office_view"),
    ("ui", "approval_ui"),
    ("workspace", "approval_ui"),
    ("governance_ui", "approval_ui"),
    ("workspace", "attachment_download"),
    ("workspace", "editor"),
    ("workspace", "intake_ui"),
    ("workspace", "markdown_import"),
    ("workspace", "organization_inputs"),
    ("workspace", "publication_review"),
    ("workspace", "reader_ai"),
    ("workspace", "rich_editor"),
    ("workspace", "native_tables"),
    ("workspace", "native_table_ui"),
    ("workspace", "native_export_ui"),
    ("native_export_ui", "native_borders"),
    ("native_export_ui", "native_data_ui"),
    ("native_export_ui", "native_format"),
    ("native_export_ui", "native_state"),
    ("rich_editor", "native_tables"),
    ("workspace", "native_state"),
    ("rich_editor", "native_state"),
    ("rich_editor", "native_inline_ui"),
    ("native_inline_ui", "native_state"),
    ("native_inline_ui", "native_grid"),
    ("native_table_ui", "native_state"),
    ("native_state", "native_tables"),
    ("native_table_ui", "native_tables"),
    ("native_table_ui", "editor"),
    ("native_table_ui", "native_grid_ui"),
    ("native_table_ui", "native_import_ui"),
    ("native_import_ui", "native_state"),
    ("native_grid_ui", "native_grid"),
    ("native_grid_ui", "native_state"),
    ("native_grid", "native_tables"),
    ("native_tables", "native_data_model"),
    ("native_tables", "native_format"),
    ("native_tables", "editor"),
    ("native_format", "editor"),
    ("native_grid", "native_borders"),
    ("native_grid", "native_merges"),
    ("native_grid", "native_format"),
    ("native_grid", "native_batch"),
    ("native_grid", "native_formula"),
    ("native_grid", "native_data_model"),
    ("native_batch", "native_data_model"),
    ("native_grid_ui", "native_data_model"),
    ("native_grid_ui", "native_data_ui"),
    ("native_grid_ui", "native_pivot_ui"),
    ("native_chart_ui", "native_data_model"),
    ("native_chart_ui", "native_data_ui"),
    ("native_chart_ui", "native_formula"),
    ("native_chart_ui", "native_tables"),
    ("native_chart_ui", "native_state"),
    ("native_table_ui", "native_chart_ui"),
    ("workspace", "native_chart_ui"),
    ("rich_editor", "native_chart_ui"),
    ("native_table_ui", "native_pivot_ui"),
    ("native_pivot_ui", "native_data_model"),
    ("native_pivot_ui", "native_data_ui"),
    ("native_pivot_ui", "native_grid"),
    ("native_pivot_ui", "native_format"),
    ("native_pivot_ui", "native_formula"),
    ("native_pivot_ui", "native_tables"),
    ("native_pivot_ui", "native_state"),
    ("native_table_ui", "native_data_ui"),
    ("native_data_ui", "native_data_model"),
    ("native_data_ui", "native_format"),
    ("native_data_ui", "native_tables"),
    ("native_data_ui", "native_state"),
    ("native_inline_ui", "native_data_model"),
    ("native_table_ui", "native_data_model"),
    ("native_inline_ui", "native_formula"),
    ("native_grid_ui", "native_formula"),
    ("native_inline_ui", "native_formula"),
    ("native_batch", "native_formula"),
    ("native_grid_ui", "native_batch"),
    ("native_batch", "native_tables"),
    ("native_batch", "native_format"),
    ("native_batch", "native_merges"),
    ("native_batch", "native_borders"),
    ("native_grid_ui", "native_format"),
    ("native_inline_ui", "native_format"),
    ("native_table_ui", "native_format"),
    ("native_grid_ui", "native_merges"),
    ("native_inline_ui", "native_merges"),
    ("native_table_ui", "native_merges"),
    ("native_table_ui", "native_grid"),
    ("native_merges", "native_borders"),
    ("native_merges", "native_formula"),
    ("native_tables", "native_merges"),
    ("native_grid_ui", "native_borders"),
    ("native_inline_ui", "native_borders"),
    ("native_table_ui", "native_borders"),
    ("workspace", "native_inline_ui"),
    ("intake_ui", "markdown_import"),
    ("reader_ai", "reader"),
    ("reader_ai", "reader_state"),
    ("markdown_import", "editor"),
    ("reader_ai", "editor"),
    # 質問の完了と非表示時の失効は同じ会話状態の正本を使う。
    ("reader_ai", "reader_state"),
    ("reader_ai", "reader"),  # 表示の位置はreaderの既存処理に一方向で委ねる。
    ("rich_editor", "editor"),
    ("ui", "reader_state"),
    ("native_grid_ui", "native_rule_ui"),
    ("native_inline_ui", "native_rule_ui"),
    ("native_table_ui", "native_rule_ui"),
    ("native_rule_ui", "native_data_model"),
    ("native_rule_ui", "native_format"),
    ("native_rule_ui", "native_tables"),
    ("native_rule_ui", "native_state"),
    ("native_formula", "native_data_model"),
}


def imports(source, path):
    parent = ".".join(path.parent.parts)
    for node in ast.walk(ast.parse(source, filename=str(path))):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name
        elif isinstance(node, ast.ImportFrom):
            module = resolve_name("." * node.level + (node.module or ""), parent)
            for alias in node.names:
                yield node.lineno, f"{module}.{alias.name}"


def violations(path, source, screens):
    owner = path.parts[1]
    for line, name in imports(source, path):
        top, _, tail = name.partition(".")
        target = tail.split(".")[0]
        private = top == "packages" and target != owner and any(n.startswith("_") for n in tail.split("."))
        forbidden = (
            top == "tests"
            or (top == "packages" and target not in DEPENDENCIES[owner] | {owner})
            or (top in FRAMEWORK_OWNERS and owner not in FRAMEWORK_OWNERS[top] | {"tools"})
        )
        if path == BROWSER / "native_data_model.py" and name in {
            "packages.model.src.spreadsheet_data_table",
            "packages.model.src.spreadsheet_pivot",
            "packages.model.src.spreadsheet_chart",
            "packages.model.src.spreadsheet_rules",
            "packages.model.src.spreadsheet_layout",
            "packages.model.src.spreadsheet_limits",
            "packages.model.src.spreadsheet_workbook",
        }:
            forbidden = False
        if (
            path == BROWSER / "native_batch.py"
            and name == "packages.model.src.spreadsheet_import.normalized_book_bytes"
        ):
            forbidden = False
        if path == BROWSER / "native_format.py" and name in {
            "packages.model.src.spreadsheet_display.FORMAT",
            "packages.model.src.spreadsheet_display.MARKDOWN_EMPHASIS",
            "packages.model.src.spreadsheet_display.display",
            "packages.model.src.spreadsheet_display.raw_text",
        }:
            forbidden = False
        if path == BROWSER / "native_formula.py" and name in {
            "packages.model.src.spreadsheet_formula",
            "packages.model.src.spreadsheet_formula.*",
        }:
            forbidden = False  # 同一バイトを配布する副作用なしの数式正本だけ。
        if owner in {"agent", "backend", "database", "model"} and top == "packages":
            forbidden |= tail.split(".")[1:2] == ["encoder"] or path.parts[2] == "encoder"
        if owner == "model" and path.parts[2] == "src":
            forbidden |= top in {"boto3", "botocore", "onnxruntime", "tokenizers", "numpy"}
        if path.is_relative_to(BROWSER):
            parts = name.removeprefix("packages.frontend.src.web_app.").split(".")
            local = next((part for part in parts if part in screens), parts[0])
            if local in screens and local != path.stem:
                forbidden |= path.stem != "app" and (
                    (local not in {"ui", "session", "navigation"} and (path.stem, local) not in BROWSER_EDGES)
                    or path.stem in {"editor", "controls"}
                    or (path.stem in {"session", "navigation"} and local == "ui")
                )
        if forbidden or private:
            yield f"{path.as_posix()}:{line} → {name}"


def test_all_packages_have_dependency_rules():
    """新しいパッケージを加えるときは依存できる相手を明示する。"""
    assert {p.name for p in PACKAGES.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))} == set(
        DEPENDENCIES
    )


@pytest.mark.parametrize("owner", DEPENDENCIES)
def test_package_dependencies(owner):
    """各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。"""
    screens = {p.stem for p in (PACKAGES.parent / BROWSER).rglob("*.py")}
    errors = []
    for path in sorted((PACKAGES / owner).rglob("*.py")):
        relative = path.relative_to(PACKAGES.parent)
        if {"vendor", "dist", ".venv", "tests", "build", "cdk.out"}.intersection(relative.parts[2:]):
            continue
        errors.extend(violations(relative, path.read_text(encoding="utf-8"), screens))
    assert not errors, "\n" + "\n".join(errors)


@pytest.mark.parametrize(
    ("file", "source", "invalid"),
    [
        ("agent/src/search.py", "from ...database.src import store", True),
        ("database/src/store.py", "def read():\n    import fastapi as api", True),
        ("backend/src/wiki.py", "from packages import agent, frontend", True),
        ("model/src/decision.py", "import onnxruntime", True),
        ("backend/src/wiki.py", "from packages.model.encoder import handler", True),
        ("frontend/src/web_app/components/ui.py", "from components.controls import operation", False),
        ("frontend/src/web_app/components/controls.py", "from components.ui import state", True),
        ("frontend/src/web_app/components/controls.py", "from pages.reader import reader", True),
        ("frontend/src/web_app/components/controls.py", "from packages.database.src import store", True),
        ("frontend/src/web_app/components/ui.py", "from pages.workspace import content", True),
        ("frontend/src/web_app/runtime/articles.py", "from pages.manual import guides", True),
        ("frontend/src/web_app/pages/manual.py", "from runtime.articles import matches", False),
        ("frontend/src/web_app/pages/workspace.py", "from rich_editor import rich_controls", False),
        (
            "frontend/src/web_app/pages/workspace.py",
            "from actions.attachment_download import transfer_attachment",
            False,
        ),
        (
            "frontend/src/web_app/pages/workspace.py",
            "from runtime.organization_inputs import eligible_parents",
            False,
        ),
        ("frontend/src/web_app/runtime/organization_inputs.py", "from pages.workspace import save_group", True),
        ("frontend/src/web_app/actions/attachment_download.py", "from pages.workspace import download", True),
        ("frontend/src/web_app/rich_editor.py", "from editor import visual_blocks", False),
        ("frontend/src/web_app/rich_editor.py", "from pages.workspace import content", True),
        ("frontend/src/web_app/editor.py", "from rich_editor import rich_controls", True),
        ("frontend/src/web_app/editor.py", "from .markdown_import import unmasked_links", True),
        ("frontend/src/web_app/actions/markdown_import.py", "from .editor import unmasked_links", False),
        ("frontend/src/web_app/actions/markdown_import.py", "from editor import unmasked_links", False),
        ("frontend/src/web_app/native_format.py", "from editor import markdown_emphasis_runs", False),
        (
            "frontend/src/web_app/native_format.py",
            "from packages.model.src.spreadsheet_display import MARKDOWN_EMPHASIS",
            False,
        ),
        ("frontend/src/web_app/native_format.py", "from native_grid_ui import Editor", True),
        ("frontend/src/web_app/native_tables.py", "from native_table_ui import controls", True),
        ("frontend/src/web_app/native_table_ui.py", "from pages.workspace import save", True),
        ("frontend/src/web_app/rich_editor.py", "from native_tables import MARKER", False),
        ("frontend/src/web_app/rich_editor.py", "from native_inline_ui import InlineEditor", False),
        ("frontend/src/web_app/native_inline_ui.py", "from native_state import lookup, pending", False),
        ("frontend/src/web_app/native_grid_ui.py", "from native_grid import Grid", False),
        ("frontend/src/web_app/native_state.py", "from native_tables import collect", False),
        ("frontend/src/web_app/native_table_ui.py", "from native_state import lookup", False),
        ("frontend/src/web_app/native_grid_ui.py", "from native_inline_ui import render", True),
        ("frontend/src/web_app/native_inline_ui.py", "from native_table_ui import lookup", True),
        ("frontend/src/web_app/native_state.py", "from native_table_ui import controls", True),
        ("frontend/src/web_app/native_inline_ui.py", "from native_grid_ui import Editor", True),
        ("frontend/src/web_app/pages/review_ui.py", "from .workspace import content", True),
        ("frontend/src/web_app/app.py", "from pages.workspace import content", False),
        (
            "frontend/src/web_app/actions/reader_ai.py",
            "from runtime.reader_state import begin_reader_request",
            False,
        ),
        ("frontend/src/web_app/actions/reader_ai.py", "from pages.reader import remember_reader_position", False),
        ("frontend/src/web_app/pages/reader.py", "from actions.reader_ai import ask_reader", True),
        ("frontend/src/web_app/runtime/reader_state.py", "from actions.reader_ai import ask_reader", True),
        ("backend/src/wiki.py", "from ...database.src.store import uid", False),
        ("agent/src/retrieval.py", "from . import semantic", False),
    ],
)
def test_dependency_rule_examples(file, source, invalid):
    """別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。"""
    screens = {p.stem for p in (PACKAGES.parent / BROWSER).rglob("*.py")}
    errors = list(violations(Path("packages") / file, source, screens))
    assert bool(errors) == invalid
    if errors:
        assert errors[0].startswith(f"packages/{file}:")


def test_source_safety():
    """配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。"""
    from packages.tools.ci.source_policy import Entry, inspect_sources, violations

    assert inspect_sources() == []
    for bad in [
        "cursor.execute(f'SELECT id FROM items WHERE key={key}')",
        "db.sql('SELECT * FROM items')",
        "from builtins import eval as run; run(text)",
        "node.innerHTML=value",
        "import unittest as unit; unit.mock.Mock()",
        "from faker import Faker",
    ]:
        assert list(violations(bad, "example.py")), bad
    for valid in ["cursor.execute('SELECT id FROM items WHERE key=?',(key,))", "node.textContent = value"]:
        assert list(violations(valid, "example.py")) == []
    path = "packages/database/src/store.py"
    batch = """def read(self, kind, batch):
    params = ",".join("?" for _ in batch)
    return self.sql(f"SELECT id,version FROM entries WHERE kind=? AND id IN ({params})", (kind, *batch))
"""
    assert not list(violations(batch, path))
    for unsafe in (
        batch.replace('join("?" for _ in batch)', "join(batch)"),
        batch.replace("(kind, *batch)", "(kind,)"),
        batch.replace("    return self.sql", "    params = batch[0]\n    return self.sql"),
        batch.replace("    return self.sql", "    if batch:\n        return self.sql"),
    ):
        assert list(violations(unsafe, path)), unsafe
    audit_batch = """def read(self, batch):
    observed = set()
    params = ",".join("?" for _ in batch)
    for key, _, data in self.sql(f"SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})", ("audit", *batch)):
        observed.add(key)
    return observed
"""
    assert not list(violations(audit_batch, path))
    for unsafe in (
        audit_batch.replace('join("?" for _ in batch)', "join(batch)"),
        audit_batch.replace('("audit", *batch)', '("audit",)'),
        audit_batch.replace("    for key", "    params = batch[0]\n    for key"),
        audit_batch.replace("    for key", "    observed = set()\n    for key"),
        audit_batch.replace("IN ({params})", "IN ({params}) UNION SELECT id,version,payload FROM entries"),
    ):
        assert list(violations(unsafe, path)), unsafe
    parser = Entry()
    parser.feed('<script>run()</script><div onclick="run()"></div>')
    assert len(parser.errors) == 2


def test_packaged_references():
    """画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。"""
    from packages.tools.ci.reachability import regression

    root = "packages/frontend/src/web_app/"
    entry = root + "app.py"
    feature = root + "feature.py"
    before = {
        entry: "from feature import first as start\nstart()",
        feature: "def first(): second()\ndef second(): first()",
    }
    assert regression(before, before | {feature: "\n\n" + before[feature]}, {"app"}) == [[], [], [], []]
    changed = {
        entry: "from feature import _hidden",
        feature: before[feature] + "\nimport app\ndef _hidden(): pass",
    }
    lost, cycles, private, unused = regression(before, changed, {"app"})
    assert {"feature.first", "feature.second"} <= set(lost)
    assert ("feature", "app") in cycles and ("app", "feature._hidden") in private
    assert not unused
    assert regression(before, before | {entry: "pass"}, {"app"})[-1] == ["feature"]

    # 実配布先へ登録された共有正本と、条件付きimportの明示的な再公開だけをたどる。
    from packages.tools.ci.reachability import analyze, resource_graph, shared_browser_paths

    bridge = root + "bridge.py"
    model = "packages/model/src/shared.py"
    other = "packages/model/src/unregistered.py"
    build = "packages/tools/build_frontend.py"
    modules = {
        entry: "from feature import invoke\ninvoke()\n",
        feature: "from bridge import engine\ndef invoke(): return engine.used()\n",
        bridge: "if __package__:\n from packages.model.src import shared as engine\nelse:\n import shared as engine\n",
        model: "def used(): return 1\ndef unused(): return 2\n",
        other: "def used(): return 3\n",
    }
    explicit = modules | {build: 'SHARED = Path("packages/model/src/shared.py")\nSHARED_MODELS = (SHARED,)\n'}
    assert shared_browser_paths(explicit) == {model}
    lost, cycles, private, orphan = analyze(modules, {"app"}, shared={model})
    assert "packages.model.src.shared.used" not in lost
    assert "packages.model.src.shared.unused" in lost
    assert "packages.model.src.unregistered.used" in lost
    assert not cycles and not private and "packages.model.src.unregistered" in orphan
    assert model in resource_graph(explicit)[0][bridge]
    # 配布未登録の短縮名は解決できない。たとえ同じファイル名が存在しても孤立を隠さない。
    assert "packages.model.src.shared.used" in analyze(modules, {"app"})[0]
    invalid = modules | {bridge: "def local():\n from packages.model.src import shared as engine\n"}
    assert "packages.model.src.shared.used" in analyze(invalid, {"app"}, shared={model})[0]
    wrong = modules | {bridge: modules[bridge].replace("import shared as engine", "import unregistered as engine")}
    assert "packages.model.src.shared.used" in analyze(wrong, {"app"}, shared={model})[0]


def test_cdk_script_import_resolution():
    """CDK appの実在する兄弟モジュールを両起動経路からたどり、任意のスクリプト名や不一致の別名を入口にしない。"""
    from packages.tools.ci.reachability import analyze

    entry = "packages/infra/app.py"
    floor = "packages/infra/approval_graph_floor.py"
    actual = {name: Path(name).read_text(encoding="utf-8") for name in (entry, floor)}
    lost, cycles, private, orphan = analyze(actual, {"packages.infra.app"})
    assert not lost and not cycles and not private and not orphan
    paired = (
        "if __package__:\n"
        "    from .floor import deploy as setup\n"
        "else:\n"
        "    from floor import deploy as setup\n"
        "def start(): setup()\n"
        "start()\n"
    )
    base = {entry: paired, "packages/infra/floor.py": "def deploy(): check()\ndef check(): pass"}
    assert analyze(base, {"packages.infra.app"}) == (set(), set(), set(), set())
    extra = base | {
        entry: paired + "from unrelated import anything\nanything()\n",
        "packages/infra/unrelated.py": "def anything(): pass",
        "packages/infra/script.py": paired,
    }
    inactive, _, _, modules = analyze(extra, {"packages.infra.app"})
    assert {"packages.infra.unrelated.anything", "packages.infra.script.start"} <= inactive
    assert {"packages.infra.unrelated", "packages.infra.script"} <= modules
    mismatch = base | {
        entry: paired.replace("from floor import deploy as setup", "from floor import deploy as unrelated")
    }
    assert "packages.infra.floor.deploy" in analyze(mismatch, {"packages.infra.app"})[0]
    unused_function = base | {"packages/infra/floor.py": base["packages/infra/floor.py"] + "\ndef unused(): pass"}
    assert analyze(unused_function, {"packages.infra.app"})[0] == {"packages.infra.floor.unused"}
    assert (
        "packages.infra.floor"
        in analyze({key: value for key, value in base.items() if key != entry}, {"packages.infra.app"})[-1]
    )
    wrong_module = {"packages/infra/script.py": paired, "packages/infra/floor.py": base["packages/infra/floor.py"]}
    assert "packages.infra.floor.deploy" in analyze(wrong_module, {"packages.infra.script"})[0]
