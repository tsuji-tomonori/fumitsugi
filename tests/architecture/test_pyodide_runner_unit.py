"""Wasm純処理ランナーの変換・観測と独立したCPython単体検査。"""


def test_pyodide_runner_independent_unit(tmp_path, monkeypatch, expected_error):
    """純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。"""
    import ast
    import hashlib
    import json
    import sys
    import types
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import patch

    import coverage

    from packages.tools.testing import frontend_pyodide_unit as runner

    for text, error in (
        ("import pytest as p", "別名"),
        ("pytest.skip('skip')", "未対応"),
        ("from packages.backend.src import something", "バックエンド"),
    ):
        with expected_error(ValueError, match=error):
            runner.FixtureImports().visit(ast.parse(text))
    tree = runner.FixtureImports().visit(
        ast.parse(
            "import pytest\nimport json\n"
            "from packages.frontend.src.web_app import native_grid as grid\n"
            "from packages.model.src.spreadsheet_limits import capacity\n"
            "from typing import Literal\npytest.raises(ValueError)\n"
        )
    )
    assert ast.unparse(tree).splitlines() == [
        "import json",
        "import native_grid as grid",
        "from spreadsheet_limits import capacity",
        "from typing import Literal",
        "expected_error(ValueError)",
    ]
    runner.validate_branchless("def capacity():\n    return {'n': 2}")
    with expected_error(ValueError, match="分岐なし"):
        runner.validate_branchless("def capacity(n):\n    return 2 if n else 1")
    module = types.ModuleType("spreadsheet_chart")
    module.POINTS = 100
    patcher = runner.Patch()
    patcher.setattr(module, "POINTS", 7)
    assert module.POINTS == 7
    with patcher.context() as other:
        other.setattr(module, "POINTS", 0)
        assert module.POINTS == 0
    assert module.POINTS == 7
    patcher.restore()
    assert module.POINTS == 100
    for target, name in ((module, "unrelated"), (types.ModuleType("external"), "MAX_LIMIT"), ({}, "MAX_X")):
        with expected_error(ValueError, match="資源上限"):
            patcher.setattr(target, name, 1)

    fixtures = tmp_path / "fixtures"
    fixtures.mkdir()
    governance = (
        "from tests.test_native_spreadsheets import approve, create, database, login, payload, submit, view\n"
        "from tests.test_native_spreadsheets import table_client as table_client\n"
    )
    mixed = {
        "test_native_grid": "from packages.backend.src.spreadsheet import Workbook, digest\n",
        "test_native_rules": "from packages.backend.src.spreadsheet import Workbook\n" + governance,
        "test_native_sheets": (
            "from packages.backend.src import native_evidence\n"
            "from packages.backend.src.spreadsheet import Workbook\n" + governance
        ),
        "test_native_capacity": (
            "from packages.backend.src.spreadsheet import Sheet, Value, Workbook\n"
            "from tests.test_native_spreadsheets import create, database, login\n"
            "from tests.test_native_spreadsheets import table_client as table_client\n"
        ),
        "test_native_travel_journey": (
            "from packages.tools.ci.native_travel_receipt import expected\n"
            "from tests.test_native_spreadsheets import approve, create, database, login\n"
            "from tests.test_native_spreadsheets import table_client as table_client\n"
        ),
    }
    for name, headers in mixed.items():
        path = fixtures / (name + ".py")
        excluded = {key for key in runner.EXCLUDED if key.startswith(name + ".")}
        body = "def test_pure():\n    assert 2 + 3 == 5\n" + "".join(
            f"def {entry.rsplit('.', 1)[-1]}():\n    raise AssertionError('integration only')\n"
            for entry in sorted(excluded)
        )
        path.write_text(headers + body)
        with patch.dict(sys.modules):
            adapted, skipped = runner.fixture_module(name, expected_error, fixtures)
            assert skipped == excluded and adapted.test_pure() is None
            assert all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded)
        path.write_text(body)
        with expected_error(ValueError, match="import"):
            runner.fixture_module(name, expected_error, fixtures)
    travel = fixtures / "test_native_travel_journey.py"
    travel.write_text(mixed["test_native_travel_journey"].split("\n", 1)[1] + "def test_pure(): pass")
    with expected_error(ValueError, match="期待fixture"):
        runner.fixture_module("test_native_travel_journey", expected_error, fixtures)
    root = tmp_path / "product"
    root.mkdir()
    code = root / "example.py"
    code.write_text("MAX_VALUE = 2\n")
    limit = root / "spreadsheet_limits.py"
    limit.write_text("def capacity():\n    return 3\n")
    fixture = fixtures / "example_case.py"
    fixture.write_text(
        "import pytest\n"
        "from packages.frontend.src.web_app import example\n"
        "from packages.model.src.spreadsheet_limits import capacity\n"
        "def test_modify(monkeypatch):\n"
        "    monkeypatch.setattr(example, 'MAX_VALUE', 7)\n"
        "    assert example.MAX_VALUE == 7\n"
        "def test_restored():\n"
        "    assert example.MAX_VALUE == 2 and capacity() == 3\n"
        "def test_negative():\n"
        "    with pytest.raises(ValueError, match='negative'):\n"
        "        raise ValueError('negative')\n"
    )
    monkeypatch.setattr(runner, "MODULES", ("example_case",))
    monkeypatch.setattr(runner, "EXCLUDED", {})
    monkeypatch.setattr(runner, "PURE", ("example.py", "spreadsheet_limits.py"))
    monkeypatch.setattr(runner, "BRANCHLESS", ("spreadsheet_limits.py",))
    asset = root / "fixture.json"
    asset.write_text("{}")
    monkeypatch.setattr(runner, "FIXTURE_ASSETS", ("fixture.json",))
    with patch.dict(sys.modules), patch.object(sys, "path", list(sys.path)):
        observations = runner.execute(root, fixtures)
    assert [row["id"] for row in observations] == [
        "example_case.test_modify",
        "example_case.test_restored",
        "example_case.test_negative",
    ]
    assert [row["rejections"] for row in observations] == [[], [], ["ValueError"]]
    original = fixture.read_text()
    for bad, message in (
        ("def test_missing(other): pass", "未対応"),
        ("def test_failure(expected_error):\n    with expected_error(ValueError): pass", "期待した例外"),
        (
            "def test_wrong(expected_error):\n    with expected_error(ValueError, match='else'):\n        raise ValueError('bad')",
            "例外文言",
        ),
    ):
        fixture.write_text(bad)
        with patch.dict(sys.modules), patch.object(sys, "path", list(sys.path)):
            with expected_error((ValueError, AssertionError), match=message):
                runner.execute(root, fixtures)
    fixture.write_text(original)
    with patch.object(runner, "EXCLUDED", {"example_case.test_absent": "not present"}):
        with patch.dict(sys.modules), patch.object(sys, "path", list(sys.path)):
            with expected_error(ValueError, match="対象外"):
                runner.execute(root, fixtures)

    # Recorder is a unit boundary: fixed execution positions exercise the host
    # adapter and receipt format without claiming actual Pyodide measurements.
    source_names = ["example.py", "spreadsheet_limits.py"]
    (tmp_path / "inventory.json").write_text(json.dumps(source_names))
    normalizer = Path("packages/tools/testing/frontend_coverage_boot.py").resolve()
    import shutil

    shutil.copyfile(normalizer, tmp_path / normalizer.name)
    monkeypatch.chdir(tmp_path)

    def redirected(value):
        path = Path(value)
        if path.is_absolute() and not path.is_relative_to(tmp_path):
            return tmp_path / path.relative_to("/")
        return path

    monkeypatch.setattr(runner, "Path", redirected)
    # Patch path construction does not replace the product inventory or normalizer.
    measured_paths = [str(root / name) for name in source_names]
    bad_inventory = False
    bad_arcs = False
    calls = []

    class Data:
        def measured_files(self):
            return measured_paths[:-1] if bad_inventory else measured_paths

        def arcs(self, name):
            return [(1, 2)] if name in measured_paths else []

        def has_arcs(self):
            return not bad_arcs

        def touch_files(self, values):
            assert values == measured_paths
            calls.append("touch")

    class Recorder:
        def __init__(self, **kwargs):
            assert kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False}

        def start(self):
            calls.append("start")

        def stop(self):
            calls.append("stop")

        def get_data(self):
            return Data()

        def _analyze(self, path):
            assert path in measured_paths
            return SimpleNamespace(
                statements={1}, excluded=set(), branch_stats=lambda: {}, arc_possibilities=lambda: []
            )

        def json_report(self, outfile):
            assert outfile == "/unit-coverage.json"
            row = {
                "executed_lines": [1, 99],
                "summary": {"num_statements": 1, "covered_lines": 1, "num_branches": 0, "covered_branches": 0},
                "missing_lines": [],
                "executed_branches": [],
                "missing_branches": [],
            }
            (tmp_path / "unit-coverage.json").write_text(
                json.dumps({"files": {name: row for name in source_names}})
            )

    monkeypatch.setenv("COVERAGE_CORE", "pytrace")
    monkeypatch.setattr(coverage, "Coverage", Recorder)
    with patch.dict(sys.modules), patch.object(sys, "path", list(sys.path)):
        report = json.loads(runner.run())
    assert report["platform"] == sys.platform and report["trace_core"] == "pytrace"
    assert set(report["source_hashes"]) == set(source_names)
    assert report["source_hashes"]["example.py"] == hashlib.sha256(code.read_bytes()).hexdigest()
    assert report["measured_before_touch"] == sorted(source_names) and report["pure_sources"] == sorted(
        source_names
    )
    assert report["observations"] == observations
    assert report["coverage"]["files"]["example.py"]["executed_lines"] == [1]
    assert calls == ["start", "stop", "touch"]
    for kind in ("inventory", "arcs"):
        bad_inventory, bad_arcs = kind == "inventory", kind == "arcs"
        with patch.dict(sys.modules), patch.object(sys, "path", list(sys.path)):
            with expected_error(ValueError, match="実行在庫"):
                runner.run()
    (tmp_path / "inventory.json").write_text(json.dumps(["example.py"]))
    with expected_error(ValueError, match="配布在庫"):
        runner.run()


def test_native_data_model_package_import_contract(tmp_path):
    """実CPythonのパッケージimportと実行環境固有の分岐を同一正本で計測し、Wasmとは合算しない。"""
    import ast
    import hashlib
    import json
    import os
    import subprocess
    import sys
    from pathlib import Path

    source = Path("packages/frontend/src/web_app/native_data_model.py").resolve()
    checksum = hashlib.sha256(source.read_bytes()).hexdigest()
    tree = ast.parse(source.read_text())
    condition = tree.body[1]
    exports = tree.body[2]
    expected = {
        "chart_engine": "spreadsheet_chart",
        "data_engine": "spreadsheet_data_table",
        "layout_engine": "spreadsheet_layout",
        "limit_engine": "spreadsheet_limits",
        "pivot_engine": "spreadsheet_pivot",
        "rule_engine": "spreadsheet_rules",
        "workbook_engine": "spreadsheet_workbook",
    }
    # This module is an environment adapter, not a product branch that is
    # executable in both environments. Fail when its binding inventory grows
    # or other executable work is introduced, rather than shrinking coverage.
    assert len(tree.body) == 3 and isinstance(condition, ast.If) and isinstance(exports, ast.Assign)
    assert isinstance(condition.test, ast.Name) and condition.test.id == "__package__"
    assert len(condition.body) == len(condition.orelse) == len(expected)
    assert all(isinstance(node, ast.ImportFrom) and node.module == "packages.model.src" for node in condition.body)
    assert all(isinstance(node, ast.Import) for node in condition.orelse)
    assert all(len(node.names) == 1 for node in condition.body + condition.orelse)
    for body in (condition.body, condition.orelse):
        assert {node.names[0].asname: node.names[0].name for node in body} == expected
    assert [item.id for item in exports.targets if isinstance(item, ast.Name)] == ["__all__"]
    assert isinstance(exports.value, ast.List)
    assert {item.value for item in exports.value.elts if isinstance(item, ast.Constant)} == set(expected)

    receipt = tmp_path / "cpython-import-coverage.json"
    script = """
import hashlib, importlib, json, sys
from pathlib import Path
import coverage
source, receipt = map(Path, sys.argv[1:])
module_name = 'packages.frontend.src.web_app.native_data_model'
assert module_name not in sys.modules
cov = coverage.Coverage(config_file=False, data_file=None, branch=True, include=[str(source)])
cov.start()
module = importlib.import_module(module_name)
cov.stop()
assert Path(module.__file__).resolve() == source
aliases = {name: getattr(module, name) for name in module.__all__}
assert all(value is importlib.import_module(value.__name__) for value in aliases.values())
cov.json_report(outfile=str(receipt))
print(json.dumps({'runtime': sys.implementation.name, 'version': sys.version,
                  'coverage_version': coverage.__version__, 'package': module.__package__,
                  'sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                  'imports': {name: value.__name__ for name, value in aliases.items()}}))
"""
    environment = {key: value for key, value in os.environ.items() if key != "COVERAGE_PROCESS_START"}
    result = subprocess.run(  # noqa: S603 # 固定のPython実行ファイルと検査スクリプトを引数配列で起動するため
        [sys.executable, "-c", script, str(source), str(receipt)],
        check=True,
        capture_output=True,
        text=True,
        env=environment,
        timeout=30,
    )
    identity = json.loads(result.stdout)
    assert identity["runtime"] == "cpython" and identity["version"].startswith("3.")
    assert identity["package"] == "packages.frontend.src.web_app" and identity["sha256"] == checksum
    assert identity["imports"] == {alias: "packages.model.src." + name for alias, name in expected.items()}
    report = json.loads(receipt.read_text())
    assert len(report["files"]) == 1
    path, measured = next(iter(report["files"].items()))
    assert Path(path).resolve() == source
    executed = {condition.lineno, exports.lineno, *(node.lineno for node in condition.body)}
    missing = {node.lineno for node in condition.orelse}
    assert set(measured["executed_lines"]) == executed
    assert set(measured["missing_lines"]) == missing and not measured["excluded_lines"]
    assert measured["executed_branches"] == [[condition.lineno, condition.body[0].lineno]]
    assert measured["missing_branches"] == [[condition.lineno, condition.orelse[0].lineno]]
    # The full file denominator stays visible. This test proves the package
    # import route, not a 90/85 pass for the whole file in CPython or Wasm.
    counts = measured["summary"]
    assert (
        (counts["covered_lines"], counts["num_statements"]) == (len(executed), len(executed | missing)) == (9, 16)
    )
    assert (counts["covered_branches"], counts["num_branches"]) == (1, 2)
    (tmp_path / "cpython-import-identity.json").write_text(
        json.dumps(identity, ensure_ascii=False, indent=2) + "\n"
    )
