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

    # 期限fixtureは通常の純資源patchを広げず、時計と元処理の事後観測だけを許す。
    import time

    formula = types.ModuleType("spreadsheet_formula")
    book = types.ModuleType("spreadsheet_workbook")
    formula.monotonic = time.monotonic

    class Calculator:
        def __init__(self):
            self.memo = {}
            self.calls = 0

        def remember_simple(self, entry, result):
            self.calls += 1
            self.memo[entry] = result
            return result

        def calculate(self):
            self.calls += 1
            self.memo["result"] = 30
            return self.memo

    class SheetCalculator(Calculator):
        pass

    formula.Calculator = Calculator
    book.SheetCalculator = SheetCalculator
    tick = [100.0]

    def clock():
        return tick[0]

    original_clock = time.monotonic
    original_remember = Calculator.remember_simple
    original_calculate = SheetCalculator.calculate
    with patch.dict(sys.modules, {"spreadsheet_formula": formula, "spreadsheet_workbook": book}):
        deadline = runner.Patch(runner.Patch.DEADLINE)
        deadline.set_deadline_clock(formula, tick)
        assert formula.monotonic() == 100.0
        for invalid in (True, "105", -1, float("inf"), float("nan"), 10**1000):
            tick[0] = invalid
            with expected_error(ValueError, match="時刻が不正"):
                formula.monotonic()
        tick.clear()
        with expected_error(ValueError, match="時刻が不正"):
            formula.monotonic()
        tick.append(100.0)
        for obj, name, value in (
            (time, "monotonic", clock),
            (types.ModuleType("spreadsheet_formula"), "monotonic", clock),
            (formula, "monotonic", lambda: 105.0),
            (Calculator, "remember_simple", lambda *args: None),
            (SheetCalculator, "calculate", lambda *args: {"fake": 1}),
        ):
            with expected_error(ValueError, match="資源上限"):
                deadline.setattr(obj, name, value)
        for patcher, obj, value in (
            (runner.Patch("other.fixture"), formula, tick),
            (runner.Patch(runner.Patch.DEADLINE), time, tick),
            (runner.Patch(runner.Patch.DEADLINE), types.ModuleType("spreadsheet_formula"), tick),
            (runner.Patch(runner.Patch.DEADLINE), formula, [float("inf")]),
            (deadline, formula, [100.0]),
        ):
            with expected_error(ValueError, match="期限検査"):
                patcher.set_deadline_clock(obj, value)
        for obj, name, state, limit in (
            (Calculator, "calculate", tick, 105.0),
            (Calculator, "remember_simple", "not a clock", 105.0),
            (SheetCalculator, "calculate", tick, 100.0),
            (SheetCalculator, "calculate", tick, float("inf")),
        ):
            with expected_error(ValueError, match="期限"):
                deadline.observe_deadline_after(obj, name, state, limit)
        with expected_error(ValueError, match="期限観測"):
            runner.Patch("other.fixture").observe_deadline_after(Calculator, "remember_simple", tick, 105.0)
        with deadline.context() as scoped:
            scoped.observe_deadline_after(Calculator, "remember_simple", tick, 105.0)
            calc = Calculator()
            assert calc.remember_simple("A1", 17) == 17 and calc.memo == {"A1": 17} and calc.calls == 1
            assert formula.monotonic() == 105.0
        assert Calculator.remember_simple is original_remember
        tick[0] = 100.0
        with deadline.context() as scoped:
            scoped.observe_deadline_after(SheetCalculator, "calculate", tick, 105.0)
            calc = SheetCalculator()
            assert calc.calculate() == {"result": 30} and calc.calls == 1
            assert formula.monotonic() == 105.0
        assert "calculate" not in vars(SheetCalculator) and SheetCalculator.calculate is original_calculate
        tick[0] = 100.0
        with expected_error(AssertionError, match="実行回数"):
            with deadline.context() as scoped:
                scoped.observe_deadline_after(Calculator, "remember_simple", tick, 105.0)
        assert Calculator.remember_simple is original_remember
        deadline.restore()
        assert formula.monotonic is original_clock and time.monotonic is original_clock
        # UI-241の規則個体では元evaluateの戻値と例外をそのまま維持する。
        rule_module = types.ModuleType("spreadsheet_rules")

        class RuleCalculator:
            def __init__(self):
                self.calls = 0

            def evaluate(self, node):
                self.calls += 1
                if node == "error":
                    raise ZeroDivisionError("元の規則評価")
                if node == "nested":
                    return self.evaluate("value") + 1
                return 8

        rule_module.RuleCalculator = RuleCalculator
        with patch.dict(sys.modules, {"spreadsheet_rules": rule_module}):
            tick[0] = 100.0
            rule_patch = runner.Patch(runner.Patch.RULE_DEADLINE)
            rule_patch.set_deadline_clock(formula, tick)
            calc = RuleCalculator()
            with rule_patch.context() as scoped:
                scoped.observe_rule_deadline_after(calc, tick, 105.0)
                assert calc.evaluate("nested") == 9 and calc.calls == 2 and formula.monotonic() == 105.0
            assert "evaluate" not in vars(calc)
            tick[0] = 100.0
            with rule_patch.context() as scoped:
                scoped.observe_rule_deadline_after(calc, tick, 105.0)
                with expected_error(ZeroDivisionError, match="元の規則評価"):
                    calc.evaluate("error")
                assert calc.calls == 3 and formula.monotonic() == 105.0
            assert "evaluate" not in vars(calc)
            tick[0] = 100.0
            for obj, state in ((Calculator(), tick), (calc, [100.0])):
                with expected_error(ValueError, match="期限観測"):
                    rule_patch.observe_rule_deadline_after(obj, state, 105.0)
            with expected_error(ValueError, match="期限観測"):
                runner.Patch(runner.Patch.DEADLINE).observe_rule_deadline_after(calc, tick, 105.0)
            with expected_error(ValueError, match="資源上限"):
                rule_patch.setattr(calc, "evaluate", lambda *args: 0)
            rule_patch.restore()
            assert formula.monotonic is original_clock and time.monotonic is original_clock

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
import hashlib, importlib, json, sys, re
from contextlib import contextmanager
from pathlib import Path
import coverage
source, receipt = map(Path, sys.argv[1:])
module_name = 'packages.frontend.src.web_app.native_data_model'
assert module_name not in sys.modules
cov = coverage.Coverage(config_file=False, data_file=None, branch=True, include=[str(source)])
cov.start()
module = importlib.import_module(module_name)
from tests.test_native_capacity import test_native_data_model_business_routes
rejections = []
@contextmanager
def expected_error(error, match=None):
    try:
        yield
    except error as actual:
        assert match is None or re.search(match, str(actual))
        rejections.append(type(actual))
    else:
        raise AssertionError("expected real business rejection")
test_native_data_model_business_routes(expected_error)
edit_violation = module.rule_engine.EditViolation
assert issubclass(edit_violation, ValueError) and edit_violation is not ValueError
def verify_rejections(observed):
    assert observed == [edit_violation, ValueError], observed
verify_rejections(rejections)
# Type identity, not the spelling of an exception or its base class.
impostor = type('EditViolation', (ValueError,), {'__module__': module.rule_engine.__name__})
negative_checks = 0
for wrong in ([ValueError, ValueError], [impostor, ValueError], [edit_violation, TypeError],
              [ValueError, edit_violation], [edit_violation]):
    try:
        verify_rejections(wrong)
    except AssertionError:
        negative_checks += 1
    else:
        raise AssertionError("a wrong rejection type or missing rejection was accepted")
cov.stop()
assert Path(module.__file__).resolve() == source
aliases = {name: getattr(module, name) for name in module.__all__}
assert all(value is importlib.import_module(value.__name__) for value in aliases.values())
cov.json_report(outfile=str(receipt))
print(json.dumps({'runtime': sys.implementation.name, 'version': sys.version,
                  'coverage_version': coverage.__version__, 'package': module.__package__,
                  'sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                  'imports': {name: value.__name__ for name, value in aliases.items()},
                  'business_fixture': 'test_native_data_model_business_routes',
                  'business_rejections': [kind.__module__ + '.' + kind.__name__ for kind in rejections],
                  'rejection_type_negatives': negative_checks}))
"""
    environment = {key: value for key, value in os.environ.items() if key != "COVERAGE_PROCESS_START"}
    result = subprocess.run(  # noqa: S603 # 固定のPython実行ファイルと検査スクリプトを引数配列で起動するため
        [sys.executable, "-c", script, str(source), str(receipt)],
        check=False,
        capture_output=True,
        text=True,
        env=environment,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    identity = json.loads(result.stdout)
    assert identity["runtime"] == "cpython" and identity["version"].startswith("3.")
    assert identity["package"] == "packages.frontend.src.web_app" and identity["sha256"] == checksum
    assert identity["imports"] == {alias: "packages.model.src." + name for alias, name in expected.items()}
    assert identity["business_fixture"] == "test_native_data_model_business_routes"
    assert identity["business_rejections"] == [
        "packages.model.src.spreadsheet_rules.EditViolation",
        "builtins.ValueError",
    ]
    assert identity["rejection_type_negatives"] == 5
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


def test_native_cell_calculation_timer_contract():
    """製品の16msタイマーを実CPython loopで実行し、取消・順序・例外をWasm実UIとは独立に観測する。"""
    import asyncio

    from packages.frontend.src.web_app.native_grid import schedule_cell_calculation

    async def exercise():
        loop = asyncio.get_running_loop()
        calls = []
        completed = loop.create_future()
        reported = loop.create_future()
        stamp = loop.time()
        token, other = object(), object()

        def on_failure(_loop, context):
            reported.set_result(context)

        loop.set_exception_handler(on_failure)
        immediate = schedule_cell_calculation(calls.append, "cancelled-now")
        immediate.cancel()
        later = schedule_cell_calculation(calls.append, "cancelled-later")
        loop.call_soon(calls.append, "other-event")
        loop.call_later(0.005, later.cancel)

        def commit(captured, entered):
            calls.append((captured, entered))
            completed.set_result(loop.time())

        retained = schedule_cell_calculation(commit, token, "123")
        fault = RuntimeError("independent scheduler error")

        def reject(captured):
            assert captured is other
            raise fault

        error_handle = schedule_cell_calculation(reject, other)
        assert calls == [] and retained.when() >= stamp + 0.016 and error_handle.when() >= stamp + 0.016
        when, context = await asyncio.wait_for(asyncio.gather(completed, reported), timeout=2)
        assert calls == ["other-event", (token, "123")]
        assert when >= stamp + 0.015  # Timer resolution may be rounded by the real CPython loop.
        assert immediate.cancelled() and later.cancelled() and not retained.cancelled()
        assert context["exception"] is fault

    previous = None
    try:
        previous = asyncio.get_event_loop()
    except RuntimeError:
        pass
    try:
        asyncio.run(exercise())
        # The old ensure_future also obtained the current event loop when the caller
        # was a synchronous event handler. Exercise that entry before the loop runs.
        loop = asyncio.new_event_loop()
        try:
            asyncio.set_event_loop(loop)
            result = loop.create_future()
            handle = schedule_cell_calculation(result.set_result, "queued-before-run")
            assert not result.done() and not handle.cancelled()
            assert loop.run_until_complete(result) == "queued-before-run"
        finally:
            loop.close()
    finally:
        asyncio.set_event_loop(previous)

    # The actual UI methods run on the same real Python timer and real Grid.
    # Only DOM properties are local witnesses; the full rendered UI remains an E2E condition.
    import ast
    import copy
    from pathlib import Path
    from types import SimpleNamespace

    from packages.frontend.src.web_app.native_data_model import data_engine, rule_engine
    from packages.frontend.src.web_app.native_format import InputValueError
    from packages.frontend.src.web_app.native_formula import engine
    from packages.frontend.src.web_app.native_grid import Grid
    from tests.test_native_capacity import performance_book

    class Node:
        def __init__(self, value=""):
            self.value, self.attrs, self.focused, self.hidden, self.open = value, {}, False, False, True

        def setAttribute(self, key, val):
            self.attrs[key] = val

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    nodes = {
        key: Node()
        for key in (
            "grid-value",
            "grid-value-kind",
            "grid-cell-editor",
            "grid-calculation-cancel",
            "native-grid-dialog",
        )
    }
    nodes["grid-value-kind"].value = "number"
    front = Path("packages/frontend/src/web_app")
    scope = {
        "schedule_cell_calculation": schedule_cell_calculation,
        "node": nodes.__getitem__,
        "InputValueError": InputValueError,
        "engine": engine,
        "rule_engine": rule_engine,
        "data_engine": data_engine,
    }
    state = ast.parse((front / "native_state.py").read_text()).body
    input_error = next(x for x in state if isinstance(x, ast.FunctionDef) and x.name == "input_error")
    methods = {"finish_cell", "calculate", "finish_value", "clear_calculation", "stop_calculation"}
    tree = ast.parse((front / "native_grid_ui.py").read_text())
    errors = next(
        x
        for x in tree.body
        if isinstance(x, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "CALCULATION_SCHEDULE_ERRORS" for t in x.targets)
    )
    klass = next(x for x in tree.body if isinstance(x, ast.ClassDef) and x.name == "Editor")
    selected = [x for x in klass.body if isinstance(x, ast.FunctionDef) and x.name in methods]
    assert {x.name for x in selected} == methods
    exec(
        compile(
            ast.Module(body=[input_error, errors, *selected], type_ignores=[]),
            "native-cell-timer-methods.py",
            "exec",
        ),
        scope,
    )
    original = performance_book(rows=70, columns=8)["tables"][0]
    pristine = copy.deepcopy(original)
    grid = Grid(original)
    grid.select(1, 1)
    before = copy.deepcopy(grid.table)
    messages, refreshed = [], []
    facade = SimpleNamespace(
        grid=grid,
        calculation_pending=None,
        calculation_handle=None,
        message=messages.append,
        refresh_values=lambda prior, active, anchor: refreshed.append((prior, active, anchor)),
    )
    for name in methods:
        setattr(facade, name, scope[name].__get__(facade))
    box = nodes["grid-value"]
    editor = nodes["grid-cell-editor"]
    cancel = nodes["grid-calculation-cancel"]
    assert len(grid.sheet["cells"]) >= 200

    async def exercise_editor():
        unexpected = []
        asyncio.get_running_loop().set_exception_handler(lambda _loop, context: unexpected.append(context))

        async def settled():
            async def wait():
                while facade.calculation_pending is not None:
                    await asyncio.sleep(0.001)

            await asyncio.wait_for(wait(), timeout=2)
            assert facade.calculation_handle is None and "aria-busy" not in editor.attrs and cancel.hidden

        box.value = "not-a-number"
        facade.finish_cell()
        assert editor.attrs["aria-busy"] == "true" and not cancel.hidden
        assert facade.calculation_pending is not None and grid.table == before
        await settled()
        assert box.value == "not-a-number" and box.focused and box.attrs["aria-invalid"] == "true"
        assert not editor.hidden and grid.table == before and not refreshed

        box.value = "99"
        facade.finish_cell()
        old = facade.calculation_handle
        asyncio.get_running_loop().call_soon(facade.stop_calculation)
        await settled()
        # The cancelled callback cannot execute after the original due time.
        await asyncio.sleep(0.025)
        assert old.cancelled() and box.value == "99" and grid.table == before and not refreshed
        assert "中断" in messages[-1] and not editor.hidden

        facade.finish_cell()
        asyncio.get_running_loop().call_soon(setattr, box, "value", "100")
        await settled()
        assert (
            "入力が変わりました" in messages[-1] and box.value == "100" and grid.table == before and not refreshed
        )

        facade.finish_cell()
        await settled()
        assert editor.hidden and "aria-invalid" not in box.attrs and len(refreshed) == 1
        assert grid.cell(1, 1)["input"]["value"] == 100 and grid.cell(1, 2)["result"]["value"] == 200
        corrected = copy.deepcopy(grid.table)
        grid.undo()
        assert grid.table == before
        grid.redo()
        assert grid.table == corrected and original == pristine and not unexpected

    try:
        asyncio.run(exercise_editor())
    finally:
        asyncio.set_event_loop(previous)
