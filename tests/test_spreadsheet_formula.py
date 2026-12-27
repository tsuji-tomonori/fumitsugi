"""数式の実行を同一正本で検証し、表示キャッシュを信頼して保存しない。"""

import copy
from decimal import Decimal

from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src.spreadsheet_formula import (
    Calculator,
    FormulaLimit,
    FormulaProblem,
    Parser,
    copied_formula,
    equivalent,
    moved_formula,
    recalculate,
    result_value,
    structural_formula,
)

DOC = "a" * 32


def grid():
    return Grid(new_table(DOC, "式", 8, 8))


def test_formula_evaluation_types_errors_resources(expected_error):
    """許可演算・型・独立エラー・構文・資源上限・結合参照の評価を確認する。"""
    cases = (
        ("=2+3*4", "number", 14),
        ("=(2+3)*4", "number", 20),
        ("=2^3^2", "number", 512),
        ("=-2^2", "number", 4),
        ("=+2-3", "number", -1),
        ("=25%*8", "number", 2),
        ("=1.25/2", "number", 0.625),
        ("=1e2+3", "number", 103),
        ('="001"&"a""b"', "text", '001a"b'),
        ("=TRUE&FALSE&1", "text", "TRUEFALSE1"),
        ("=TRUE", "boolean", True),
        ("=FALSE", "boolean", False),
        ("=2=2", "boolean", True),
        ("=2<>2", "boolean", False),
        ("=2<3", "boolean", True),
        ("=3>=3", "boolean", True),
        ("=2<=3", "boolean", True),
        ("=3>2", "boolean", True),
        ('="a"<"b"', "boolean", True),
        ("=1/0", "error", "#DIV/0!"),
        ("=TRUE+1", "error", "#VALUE!"),
        ('=1="1"', "error", "#VALUE!"),
        ("=TRUE>FALSE", "error", "#VALUE!"),
        ("=IMPORTDATA(1)", "error", "#NAME?"),
        ("=__import__(1)", "error", "#NAME?"),
        ("=1+", "error", "#PARSE!"),
        ("=1 2", "error", "#PARSE!"),
        ("=(1+2", "error", "#PARSE!"),
        ("=1)", "error", "#PARSE!"),
        ("=1[0]", "error", "#PARSE!"),
        ("=A1:2", "error", "#PARSE!"),
        ("=#REF!", "error", "#REF!"),
        ("=Z100", "error", "#REF!"),
        ("=10^101", "error", "#NUM!"),
        ("=2^0.5", "error", "#NUM!"),
        ("=0^-1", "error", "#NUM!"),
        ("=1e999", "error", "#NUM!"),
        ("=1000000000000000+1", "error", "#NUM!"),
        ("=1e-999", "error", "#NUM!"),
        ("=AVERAGE(A1)", "error", "#DIV/0!"),
        ("=MIN(A1)", "error", "#VALUE!"),
        ("=COUNT(A1)", "number", 0),
        ("=SUM(A1)", "number", 0),
        ("=A1+2", "number", 2),
        ("=A1", "blank", None),
        ('=A1&"a"', "text", "a"),
        ("=A1:A2", "error", "#VALUE!"),
        ('=A1:A2&"a"', "error", "#VALUE!"),
        ("=A1:A2+1", "error", "#VALUE!"),
        ("=A1:A2=A1:A2", "error", "#VALUE!"),
        ("=A1<A2", "error", "#VALUE!"),
    )
    for formula, kind, value in cases:
        workbook = grid()
        workbook.select(4, 4)
        workbook.write(formula, kind="formula")
        assert workbook.cell()["result"] == {"kind": kind, "value": value}, formula
        assert equivalent(workbook.sheet), formula
    workbook = grid()
    workbook.write("2", True)
    workbook.select(1, 0)
    workbook.write("4", True)
    workbook.select(2, 0)
    workbook.write("x")
    for formula, expected in (
        ("=SUM(A1:A3)", 6),
        ("=MIN(A1:A3)", 2),
        ("=MAX(A1:A3)", 4),
        ("=AVERAGE(A1:A3)", 3),
        ("=COUNT(A1:A3)", 2),
        ("=SUM(A1;A2)", None),
    ):
        workbook.select(4, 4)
        workbook.write(formula, kind="formula")
        if expected is None:
            assert workbook.cell()["result"]["kind"] == "error"
        else:
            assert workbook.cell()["result"]["value"] == expected
    unchanged = copy.deepcopy(workbook.sheet)
    for long in ("=" + "1" * 2000, "=" + "1+" * 260 + "1", "=" + "(" * 50 + "1" + ")" * 50, "=" + "1+" * 90 + "1"):
        with expected_error(FormulaLimit):
            workbook.write(long, kind="formula")
        assert workbook.sheet == unchanged
    with expected_error(FormulaProblem):
        Parser("not-formula").parse()
    with expected_error(FormulaLimit):
        result_value("text", "x" * 8001)
    with expected_error(FormulaProblem):
        result_value("number", Decimal("NaN"))
    # 結合セルを範囲から参照した場合、同じanchorを二重集計しない。
    workbook = grid()
    workbook.write("3", True)
    workbook.select(1, 1, extend=True)
    workbook.merge("rectangle", False)
    workbook.select(2, 0)
    workbook.write("=SUM(A1:B2)", kind="formula")
    assert workbook.cell()["result"]["value"] == 3
    workbook.select(2, 1)
    workbook.write("=B2", kind="formula")
    assert workbook.cell()["result"]["value"] == 3


def test_formula_dependencies_and_reference_operations(expected_error):
    """循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。"""
    g = grid()
    g.select(0, 3)
    g.write("2", True)
    g.select(1, 0)
    g.write("5", True)
    g.select(2, 0)
    g.write("7", True)
    g.select(1, 1)
    g.write("=A2*$D$1", kind="formula")
    assert g.cell()["result"]["value"] == 10
    g.fill_range("down", 1)
    assert g.cell(2, 1)["formula"] == "=A3*$D$1"
    assert g.cell(2, 1)["result"]["value"] == 14
    g.select(0, 3)
    g.write("3", True)
    assert g.cell(1, 1)["result"]["value"] == 15 and g.cell(2, 1)["result"]["value"] == 21
    assert copied_formula("=$A1+A$1+$A$1+A1", (0, 0), (1, 2), g.sheet) == "=$A2+C$1+$A$1+C2"
    assert copied_formula("=A1:B2", (2, 2), (0, 0), g.sheet) == "=#REF!"
    g.select(1, 1)
    data = g.copy_range()
    g.select(3, 1)
    g.paste_range(data, "formulas")
    assert g.cell()["formula"] == "=A4*$D$1"
    g.select(4, 1)
    g.paste_range(data, "values")
    assert g.cell()["input"]["value"] == 15 and not g.cell().get("formula")
    g.select(1, 0)
    origin, data = g.bounds, g.copy_range()
    g.select(1, 2)
    g.paste_range(data, "all", (origin, data))
    assert g.cell(1, 1)["formula"] == "=C2*$D$1" and g.cell(1, 1)["result"]["value"] == 15
    with expected_error(ValueError):
        moved_formula("=SUM(A1:C3)", (1, 1, 1, 1), (4, 4), g.sheet)
    old = copy.deepcopy(g.sheet)
    g.select(0, 0)
    g.structure("row", "insert")
    assert g.cell(2, 1)["formula"] == "=C3*$D$2"
    assert g.cell(2, 1)["result"]["value"] == 15
    assert structural_formula("=X100", old, g.sheet) == "=#REF!"
    g.select(1, 3)
    g.structure("column", "delete")
    assert "#REF!" in g.cell(2, 1)["formula"] and g.cell(2, 1)["result"]["value"] == "#REF!"
    g.undo()
    assert g.cell(2, 1)["result"]["value"] == 15
    g.select(5, 0)
    g.write("=B6", kind="formula")
    g.select(5, 1)
    g.write("=A6", kind="formula")
    _, details, dependencies = recalculate(g.sheet)
    assert details[(5, 0)] == "A6 → B6 → A6"
    assert details[(5, 1)] == "A6 → B6 → A6"
    assert dependencies[(5, 0)] == {(5, 1)}
    assert g.cell(5, 0)["result"]["value"] == "#CYCLE!"
    assert g.cell(2, 1)["result"]["value"] == 15
    g.write("11", True)
    assert g.cell(5, 0)["result"]["value"] == 11
    g.select(5, 1)
    g.clear_range("values")
    assert g.cell(5, 0)["result"]["kind"] == "blank"
    assert g.find_range("C3", "formulas", True)
    source = g.find_range("C3", "formulas", True)
    g.replace_range(source, "C3", "C4", "formulas")
    assert g.cell(2, 1)["formula"] == "=C4*$D$2"
    invalid = copy.deepcopy(g.sheet)
    invalid["cells"][next(i for i, c in enumerate(invalid["cells"]) if c.get("formula"))]["result"] = {
        "kind": "number",
        "value": 999,
    }
    assert not equivalent(invalid)
    # 未検証の旧式に新しい型・結果は暗黙に追加しない。
    legacy = grid()
    legacy.write("1", True)
    legacy.cell().update(formula="=1", result={"kind": "number", "value": 777})
    before = copy.deepcopy(legacy.sheet)
    with expected_error(ValueError):
        legacy.write("=2", kind="formula")
    assert legacy.sheet == before


def test_formula_resource_and_boundary_limits(expected_error, monkeypatch):
    """時間・演算・参照・依存・式数の上限で確定停止し、計算前の結果と入力を保持する。"""
    from packages.model.src import spreadsheet_formula as model

    g = grid()
    g.write("2", True)
    g.select(1, 0)
    g.write("=A1", kind="formula")
    before = copy.deepcopy(g.sheet)
    monkeypatch.setattr(model, "MAX_REFERENCE", 2)
    with expected_error(FormulaLimit):
        g.write("=SUM(A1:C1)", kind="formula")
    assert g.sheet == before
    monkeypatch.setattr(model, "MAX_OPERATIONS", 2)
    with expected_error(FormulaLimit):
        g.write("=1+2+3", kind="formula")
    assert g.sheet == before
    monkeypatch.setattr(model, "MAX_OPERATIONS", 100)
    monkeypatch.setattr(model, "MAX_FORMULAS", 0)
    with expected_error(FormulaLimit):
        Calculator(g.sheet)
    monkeypatch.setattr(model, "MAX_FORMULAS", 1000)
    monkeypatch.setattr(model, "MAX_DEPTH", 1)
    g.select(2, 0)
    with expected_error(FormulaLimit):
        g.write("=A2", kind="formula")
    assert g.sheet == before

    from packages.model.src import spreadsheet_workbook as book

    monkeypatch.setattr(model, "MAX_DEPTH", 48)
    monkeypatch.setattr(model, "MAX_OPERATIONS", 100_000)
    assert model.MAX_SECONDS == 5
    tick = [100.0]
    if hasattr(monkeypatch, "set_deadline_clock"):
        monkeypatch.set_deadline_clock(model, tick)
    else:
        monkeypatch.setattr(model, "monotonic", lambda: tick[0])
    calc = Calculator(g.sheet)
    tick[0] = 104.999
    calc.spend()
    tick[0] = 105.0
    with expected_error(FormulaLimit, match="計算時間"):
        calc.spend()
    with expected_error(FormulaLimit, match="計算時間"):
        calc.lookup((0, 0))
    with expected_error(FormulaLimit, match="計算時間"):
        calc.calculate()

    # 一つ目の式を計算済みでも後続の期限超過時は、元セル・構文/値キャッシュを確定しない。
    tick[0] = 100.0
    candidate = copy.deepcopy(g.sheet)
    source = copy.deepcopy(candidate)
    syntax, values = {}, {}

    def expire_after(patch, target, name):
        if hasattr(patch, "observe_deadline_after"):
            patch.observe_deadline_after(target, name, tick, 105.0)
            return
        original = getattr(target, name)

        def observe(instance, *args, **kwargs):
            result = original(instance, *args, **kwargs)
            assert instance.memo
            tick[0] = 105.0
            return result

        patch.setattr(target, name, observe)

    with monkeypatch.context() as m:
        expire_after(m, Calculator, "remember_simple")
        with expected_error(FormulaLimit, match="計算時間"):
            model.recalculate_owned(candidate, syntax, values)
    assert candidate == source and syntax == {} and values == {}
    tick[0] = 100.0
    recalculated, _, _ = model.recalculate_owned(candidate, syntax, values)
    assert model.equivalent(recalculated) and syntax
    assert source == g.sheet

    # UIの実書込入口でも保存する表の内容とキャッシュを失わず、同じ入力で訂正できる。
    original_table = copy.deepcopy(g.table)
    original_syntax = copy.deepcopy(g._syntax_cache)
    original_values = copy.deepcopy(g._arithmetic_cache)
    g.select(2, 0)
    with monkeypatch.context() as m:
        expire_after(m, Calculator, "remember_simple")
        with expected_error(FormulaLimit, match="計算時間"):
            g.write("=A2+1", kind="formula")
    assert (
        g.table == original_table and g._syntax_cache == original_syntax and g._arithmetic_cache == original_values
    )
    tick[0] = 100.0
    g.write("=A2+1", kind="formula")
    assert g.cell(2, 0)["result"]["value"] == 3

    # 二つのシートは新しい5秒を取り直さない。1枚目だけ完了しても表全体の確定を拒否する。
    cross = grid()
    cross.sheet_rename("元")
    cross.select(0, 0)
    cross.write("=2", kind="formula")
    cross.sheet_add("先", 4, 4)
    cross.select(0, 0)
    cross.write("='元'!A1+1", kind="formula")
    full = copy.deepcopy(cross.table)
    with monkeypatch.context() as m:
        expire_after(m, book.SheetCalculator, "calculate")
        with expected_error(FormulaLimit, match="計算時間"):
            book.recalculate(cross.table)
    assert cross.table == full
    tick[0] = 100.0
    restored, _, _ = book.recalculate(cross.table)
    assert book.equivalent(restored) and restored == full
