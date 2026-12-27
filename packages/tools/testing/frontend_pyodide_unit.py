"""配布Pythonの純処理を同じWasm上で検査する。画面操作・CPythonの単体とは別計測。"""

import ast
import hashlib
import inspect
import json
import math
import os
import re
import sys
import types
from contextlib import contextmanager
from pathlib import Path

# backendモデルとの結合を含むCPython検査はWasm純処理に含めない。
EXCLUDED = {
    "test_spreadsheet_data_table.test_native_named_table_name_contract": "バックエンドSheetの明細名保存契約を含む結合試験。純Grid境界は test_native_named_table_name_pure_contract で実行。",
    "test_native_grid.test_native_grid_protects_references_and_format": "バックエンドWorkbookの正規化を含む結合試験",
    "test_native_grid.test_native_border190_complete_edge_acceptance": "実ブラウザーの辺描画・承認画面の資材を照合する結合検査。純Grid本文は pyodide_native_border190_complete_edge_acceptance で独立Wasm実行。",
    "test_native_grid.test_native_merge191_managed_formula": "実ブラウザーの管理数式結合・承認・原本復元の資材を照合する結合検査。純本文・期待拒否は pyodide_native_merge191_managed_formula で独立Wasm実行。",
    "test_native_grid.test_native_borders_render_and_rollback": "バックエンドWorkbookの正規化を含む結合試験",
    "test_native_grid.test_native_format_preserves_typed_values": "バックエンドStyle/Valueの正規化を含む結合試験",
    "test_native_rules.test_native_rules_http_reject_warn_and_explicit_unlock": "実HTTPとDB・添付資材の結合試験",
    "test_native_rules.test_native_rule_workbook_schema_roundtrip": "バックエンドWorkbookの正規化を含む結合試験",
    "test_native_sheets.test_native_sheet_cross_pivot_chart_and_hidden_evidence": "バックエンドWorkbookと索引・引用の結合試験",
    "test_native_sheets.test_native_sheet_http_version_and_refusal": "実HTTPとDB・版別資材の結合試験",
    "test_native_capacity.test_native_capacity_backend_schema_and_storage": "バックエンドSheet/WorkbookのJSON schema・正規化byte上限の結合試験",
    "test_native_capacity.test_native_capacity_backend_cells_unicode_limit": "バックエンドSheet/Valueの型・セル数・Unicode境界の結合試験",
    "test_native_capacity.test_native_capacity_idempotent_personal_retry": "HTTP要求再送とDB・世代・認可の結合試験",
    "test_native_grid.test_native_grid189_accessibility_scroll_acceptance": "実ブラウザーのAX・スクロール・編集・列取消資材を照合する。Wasm単体ではなくnativeブラウザーで実行。",
    "test_native_grid.test_native_grid189_keyboard_axis_acceptance": "実ブラウザー資材・3画面幅の照合を含む結合検査。純Grid本文を pyodide_native_grid189_keyboard_axis_acceptance で同じ実処理として実行。",
    "test_native_capacity.test_personal_draft_response_consistency": "実HTTP・DB・添付原本・Workbook正規化・再送の結合試験。純応答照合は pyodide_personal_draft_response_consistency で独立実行。",
    "test_native_travel_journey.test_native_travel_independent_expectations": "製品を実行しない独立証跡検査器の試験",
    "test_native_travel_journey.test_native_travel_receipt_mutants": "製品を実行しない証跡検査器の欠陥注入試験",
    "test_native_travel_journey.test_native_travel_receipt_missing_and_device": "製品を実行しない証跡検査器と端末分類の検査",
    "test_native_travel_journey.test_native_travel_http_version_and_citation": "実HTTPとDB・版・引用の結合試験",
}
MODULES = (
    "test_native_table_editor",
    "test_native_grid",
    "test_spreadsheet_formula",
    "test_spreadsheet_functions",
    "test_spreadsheet_data_table",
    "test_spreadsheet_pivot",
    "test_spreadsheet_chart",
    "test_native_rules",
    "test_native_sheets",
    "test_spreadsheet_import",
    "test_spreadsheet_export",
    "test_native_capacity",
    "test_native_travel_journey",
)
FIXTURE_ASSETS = (
    "tests/e2e/native_import_fixture.json",
    "tests/e2e/native_export_fixture.json",
    "tests/e2e/native_perf_fixture.json",
    "tests/e2e/native_perf_contract.json",
    "tests/e2e/native_travel_fixture.json",
    "packages/tools/ci/native_travel_receipt.py",
)
PURE = (
    "editor.py",
    "native_batch.py",
    "native_borders.py",
    "native_data_model.py",
    "native_format.py",
    "native_formula.py",
    "native_grid.py",
    "native_merges.py",
    "native_tables.py",
    "spreadsheet_chart.py",
    "spreadsheet_data_table.py",
    "spreadsheet_display.py",
    "spreadsheet_export.py",
    "spreadsheet_formula.py",
    "spreadsheet_functions.py",
    "spreadsheet_import.py",
    "spreadsheet_layout.py",
    "spreadsheet_limits.py",
    "spreadsheet_pivot.py",
    "spreadsheet_rules.py",
    "spreadsheet_workbook.py",
)


BRANCHLESS = ("spreadsheet_limits.py",)


def validate_branchless(source):
    """分岐のない上限定数正本だけを、分岐を持つ通常ソースと区別する。"""
    allowed = (
        ast.Module,
        ast.Expr,
        ast.Constant,
        ast.Assign,
        ast.Name,
        ast.Store,
        ast.Load,
        ast.FunctionDef,
        ast.arguments,
        ast.Return,
        ast.Dict,
    )
    if any(not isinstance(node, allowed) for node in ast.walk(ast.parse(source))):
        raise ValueError("分岐なし正本の構文が変わりました。")


def digest(data):
    return hashlib.sha256(data).hexdigest()


class FixtureImports(ast.NodeTransformer):
    """テスト本文は維持し、配布のトップレベルmodule名と例外観測器へだけ接続する。"""

    def visit_Import(self, node):
        if [name.name for name in node.names] == ["pytest"]:
            if node.names[0].asname:
                raise ValueError("想定外のpytest別名")
            return None
        return node

    def visit_ImportFrom(self, node):
        module = node.module or ""
        if module.startswith("packages.backend"):
            raise ValueError("純処理にバックエンド依存")
        for prefix in ("packages.frontend.src.web_app", "packages.model.src"):
            if module == prefix:
                return ast.copy_location(ast.Import(names=node.names), node)
            if module.startswith(prefix + "."):
                node.module = module.removeprefix(prefix + ".")
                return node
        return node

    def visit_Attribute(self, node):
        if isinstance(node.value, ast.Name) and node.value.id == "pytest":
            if node.attr != "raises":
                raise ValueError("未対応のpytest fixture")
            return ast.copy_location(ast.Name(id="expected_error", ctx=ast.Load()), node)
        return self.generic_visit(node)


class Patch:
    """固定資源境界と登録された期限fixtureだけを実行し、元の属性構造へ戻す。"""

    DEADLINE = "test_spreadsheet_formula.test_formula_resource_and_boundary_limits"
    RULE_DEADLINE = "test_native_rules.test_native_rule_invalid_combinations_and_formula_fail_closed"
    MISSING = object()

    def __init__(self, fixture=None):
        self.fixture = fixture
        self.values = []
        self.observations = []
        self.clock = None

    @staticmethod
    def valid_tick(tick):
        try:
            valid = type(tick) in (int, float) and math.isfinite(tick) and tick >= 0
        except OverflowError:
            valid = False
        if not valid:
            raise ValueError("期限検査用の時刻が不正です。")
        return tick

    def set_deadline_clock(self, target, tick):
        if (
            self.fixture not in (self.DEADLINE, self.RULE_DEADLINE)
            or target is not sys.modules.get("spreadsheet_formula")
            or target is None
            or self.clock is not None
            or type(tick) is not list
            or len(tick) != 1
        ):
            raise ValueError("期限検査用の登録済み時計が不正です。")
        self.valid_tick(tick[0])
        self.clock = tick

        def checked_clock():
            # 別計算の開始では人工時刻をリセットする。実時刻は変更しない。
            if len(tick) != 1:
                raise ValueError("期限検査用の時刻が不正です。")
            return self.valid_tick(tick[0])

        self._save(target, "monotonic", checked_clock)

    def _save(self, target, name, value):
        # 継承メソッドは元のclassに属性がなかった状態も復元する。
        getattr(target, name)
        self.values.append((target, name, vars(target).get(name, self.MISSING)))
        setattr(target, name, value)

    def setattr(self, target, name, value):
        if not (
            isinstance(target, types.ModuleType)
            and target.__name__ in {Path(name).stem for name in PURE}
            and (name.startswith("MAX_") or target.__name__ == "spreadsheet_chart" and name == "POINTS")
        ):
            raise ValueError("純処理の資源上限以外を書き換えない")
        self._save(target, name, value)

    def observe_deadline_after(self, target, name, tick, deadline):
        formula = sys.modules.get("spreadsheet_formula")
        book = sys.modules.get("spreadsheet_workbook")
        allowed = (
            (getattr(formula, "Calculator", None), "remember_simple"),
            (getattr(book, "SheetCalculator", None), "calculate"),
        )
        if (
            self.fixture != self.DEADLINE
            or not any(target is obj and obj is not None and name == attr for obj, attr in allowed)
            or self.clock is not tick
            or type(tick) is not list
            or len(tick) != 1
            or self.valid_tick(deadline) <= self.valid_tick(tick[0])
        ):
            raise ValueError("期限観測の登録済み入口または時刻が不正です。")
        original = getattr(target, name)
        observed = [0]
        self.observations.append(observed)

        def after(instance, *args, **kwargs):
            result = original(instance, *args, **kwargs)
            if not instance.memo:
                raise AssertionError("期限観測前に実計算結果がありません。")
            observed[0] += 1
            tick[0] = deadline
            return result

        self._save(target, name, after)

    def observe_rule_deadline_after(self, calculator, tick, deadline):
        rules = sys.modules.get("spreadsheet_rules")
        if (
            self.fixture != self.RULE_DEADLINE
            or type(calculator) is not getattr(rules, "RuleCalculator", None)
            or "evaluate" in vars(calculator)
            or self.clock is not tick
            or type(tick) is not list
            or len(tick) != 1
            or self.valid_tick(deadline) <= self.valid_tick(tick[0])
        ):
            raise ValueError("規則の期限観測の登録済み入口または時刻が不正です。")
        original = calculator.evaluate
        observed = [0]
        self.observations.append(observed)
        depth = 0

        def after(*args, **kwargs):
            nonlocal depth
            depth += 1
            try:
                return original(*args, **kwargs)
            finally:
                depth -= 1
                if not depth:
                    observed[0] += 1
                # 元計算の成功・失敗の両方で期限更新。再帰呼出でも従来のfixtureと同じ。
                tick[0] = deadline

        self._save(calculator, "evaluate", after)

    def restore(self):
        for target, name, value in reversed(self.values):
            if value is self.MISSING:
                delattr(target, name)
            else:
                setattr(target, name, value)
        self.values.clear()
        self.clock = None
        observed, self.observations = self.observations, []
        if any(count[0] != 1 for count in observed):
            raise AssertionError("期限観測の元処理の実行回数が不正です。")

    @contextmanager
    def context(self):
        other = Patch(self.fixture)
        other.clock = self.clock
        try:
            yield other
        finally:
            other.restore()


def fixture_module(name, expected_error, root):
    path = root / (name + ".py")
    original = ast.parse(path.read_text(), filename=str(path))
    skipped = {
        f"{name}.{node.name}"
        for node in original.body
        if isinstance(node, ast.FunctionDef) and f"{name}.{node.name}" in EXCLUDED
    }
    original.body = [
        node
        for node in original.body
        if not (isinstance(node, ast.FunctionDef) and f"{name}.{node.name}" in skipped)
    ]
    # backendとの結合3件を除いたこの一ファイルの既知のimportだけ外す。
    if name == "test_native_grid":
        imports = [
            node
            for node in original.body
            if isinstance(node, ast.ImportFrom)
            and node.module == "packages.backend.src.spreadsheet"
            and [(alias.name, alias.asname) for alias in node.names] == [("Workbook", None), ("digest", None)]
        ]
        if len(imports) != 1:
            raise ValueError("混合fixtureのバックエンドimportが不一致")
        original.body.remove(imports[0])
    if name in {"test_native_rules", "test_native_sheets"}:
        # 実HTTPと正規化はCPythonの結合検査で保持し、独立純処理の本文は変更しない。
        integration = {
            ("packages.backend.src.spreadsheet", (("Workbook", None),)),
            (
                "tests.test_native_spreadsheets",
                (
                    ("approve", None),
                    ("create", None),
                    ("database", None),
                    ("login", None),
                    ("payload", None),
                    ("submit", None),
                    ("view", None),
                ),
            ),
            ("tests.test_native_spreadsheets", (("table_client", "table_client"),)),
        }
        if name == "test_native_sheets":
            integration.add(("packages.backend.src", (("native_evidence", None),)))
        imports = [
            node
            for node in original.body
            if isinstance(node, ast.ImportFrom)
            and (node.module, tuple((alias.name, alias.asname) for alias in node.names)) in integration
        ]
        if (
            len(imports) != len(integration)
            or {(node.module, tuple((alias.name, alias.asname) for alias in node.names)) for node in imports}
            != integration
        ):
            raise ValueError("混合fixtureの入力規則・複数シート結合importが不一致")
        for node in imports:
            original.body.remove(node)
    if name == "test_native_capacity":
        integration = {
            ("packages.backend.src.spreadsheet", (("Sheet", None), ("Value", None), ("Workbook", None))),
            ("tests.test_native_spreadsheets", (("create", None), ("database", None), ("login", None))),
            ("tests.test_native_spreadsheets", (("table_client", "table_client"),)),
        }
        imports = [
            node
            for node in original.body
            if isinstance(node, ast.ImportFrom)
            and (node.module, tuple((alias.name, alias.asname) for alias in node.names)) in integration
        ]
        if (
            len(imports) != len(integration)
            or {(node.module, tuple((alias.name, alias.asname) for alias in node.names)) for node in imports}
            != integration
        ):
            raise ValueError("性能・容量の混合fixtureの結合importが不一致")
        for node in imports:
            original.body.remove(node)
    if name == "test_native_travel_journey":
        integration = {
            (
                "tests.test_native_spreadsheets",
                (("approve", None), ("create", None), ("database", None), ("login", None)),
            ),
            ("tests.test_native_spreadsheets", (("table_client", "table_client"),)),
        }
        imports = [
            node
            for node in original.body
            if isinstance(node, ast.ImportFrom)
            and (node.module, tuple((alias.name, alias.asname) for alias in node.names)) in integration
        ]
        if (
            len(imports) != len(integration)
            or {(node.module, tuple((alias.name, alias.asname) for alias in node.names)) for node in imports}
            != integration
        ):
            raise ValueError("旅費の混合fixtureの結合importが不一致")
        for node in imports:
            original.body.remove(node)
        # The independent calculation oracle is an exact committed fixture
        # asset. It is imported as written, not counted as deployed product.
        oracle = [
            node
            for node in original.body
            if isinstance(node, ast.ImportFrom) and node.module == "packages.tools.ci.native_travel_receipt"
        ]
        if len(oracle) != 1:
            raise ValueError("旅費の独立期待fixtureのimportが不一致")
    adapted = ast.fix_missing_locations(FixtureImports().visit(original))
    module = types.ModuleType("tests." + name)
    module.__dict__["expected_error"] = expected_error
    sys.modules[module.__name__] = module
    exec(compile(adapted, str(path), "exec", optimize=0), module.__dict__)
    return module, skipped


def execute(root, fixture_root):
    """各検査を通常のassertと独立期待例外で実行し、欠落を報告する。"""
    observations = []
    rejections = []

    @contextmanager
    def expected_error(error, match=None):
        try:
            yield
        except error as actual:
            if match is not None and not re.search(match, str(actual)):
                raise AssertionError(f"例外文言不一致: {match}") from actual
            rejections.append(type(actual).__name__)
        else:
            raise AssertionError(f"期待した例外が発生しない: {error.__name__}")

    sys.path.insert(0, str(root))
    sys.modules["tests"] = types.ModuleType("tests")
    sys.modules["tests"].__path__ = []
    excluded = set()
    for name in MODULES:
        module, skipped = fixture_module(name, expected_error, fixture_root)
        excluded.update(skipped)
        for test_name, function in vars(module).items():
            if not test_name.startswith(("test_", "pyodide_")):
                continue
            count = len(rejections)
            patch = Patch(name + "." + test_name)
            parameters = {
                name
                for name, parameter in inspect.signature(function).parameters.items()
                if parameter.default is inspect.Parameter.empty
            }
            if not parameters <= {"expected_error", "monkeypatch"}:
                raise ValueError(f"未対応の独立fixture: {test_name}")
            kwargs = {key: {"expected_error": expected_error, "monkeypatch": patch}[key] for key in parameters}
            try:
                function(**kwargs)
            finally:
                patch.restore()
            observations.append(
                {
                    "id": name + "." + test_name,
                    "rejections": rejections[count:],
                    "status": "success",
                }
            )
    if excluded != EXCLUDED.keys():
        raise ValueError("純処理の対象外fixtureが不一致")
    return observations


def run():
    if not __debug__ or sys.flags.optimize:
        raise ValueError("Wasm検査のassertが無効です。")
    os.environ["COVERAGE_CORE"] = "pytrace"
    from coverage import Coverage, __version__

    root = Path("/product")
    fixture_root = Path("/fixtures")
    names = json.loads(Path("/inventory.json").read_text())
    if not set(PURE) <= set(names):
        raise ValueError("純処理の配布在庫が不足")
    for name in BRANCHLESS:
        validate_branchless((root / name).read_bytes())
    sources = [str(root / name) for name in names]
    os.chdir(root)
    recorder = Coverage(branch=True, include=sources, data_file=None, config_file=False)
    # 同じWasm計測器の正規化関数を使う。ブラウザー起動と製品コードは実行しない。
    normalizer = Path("/frontend_coverage_boot.py")
    node = next(
        node
        for node in ast.parse(normalizer.read_text()).body
        if isinstance(node, ast.FunctionDef) and node.name == "normalize_points"
    )
    module = ast.Module(body=[node], type_ignores=[])
    scope = {}
    exec(compile(module, str(normalizer), "exec"), scope)
    recorder.start()
    observations = execute(root, fixture_root)
    recorder.stop()
    data = recorder.get_data()
    measured = sorted(name for name in data.measured_files() if data.arcs(name))
    measured_names = {str(Path(name).relative_to(root)) for name in measured}
    if measured_names != set(PURE) or not data.has_arcs():
        raise ValueError(f"純処理の実行在庫が不一致: {measured_names}")
    data.touch_files(sources)
    recorder.json_report(outfile="/unit-coverage.json")
    report = scope["normalize_points"](recorder, root, json.loads(Path("/unit-coverage.json").read_text()))
    return json.dumps(
        {
            "coverage": report,
            "source_hashes": {name: digest((root / name).read_bytes()) for name in names},
            "measured_before_touch": sorted(measured_names),
            "runtime": sys.version.split()[0],
            "platform": sys.platform,
            "coverage_version": __version__,
            "trace_core": os.environ["COVERAGE_CORE"],
            "pure_sources": sorted(PURE),
            "fixture_hashes": (
                {name: digest((fixture_root / (name + ".py")).read_bytes()) for name in MODULES}
                | {name: digest(Path(name).read_bytes()) for name in FIXTURE_ASSETS}
            ),
            "excluded_fixtures": EXCLUDED,
            "observations": observations,
        }
    )
