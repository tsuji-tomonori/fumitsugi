"""同じ入力で式の値、型、参照、エラーと編集前の保持を照合する。"""

import json
from datetime import date
from decimal import Decimal
from io import BytesIO
from pathlib import Path

from openpyxl import load_workbook

from packages.model.src.office_arrays import native_formula
from packages.model.src.office_book import as_value, date_display, input_value, typed
from packages.model.src.office_catalog import functions
from packages.model.src.office_create import blank, workbook
from packages.model.src.office_formula import BLANK, Expression, rewrite, tokens
from packages.model.src.office_functions import array, cartesian, from_serial, number, string, to_serial
from packages.model.src.office_workspace import opened
from packages.model.src.spreadsheet_formula import FormulaLimit, FormulaProblem
from packages.model.src.spreadsheet_functions import FUNCTIONS as OLD
from tests.office_examples import DATA, FUNCTIONS, OPERATORS, calculator, equivalent, evaluate
from tests.office_fixtures import Client, edit, modify, roundtrip

SHEET = "xl/worksheets/sheet1.xml"
MAIN = "xl/workbook.xml"


def test_office_462_1_semantics(client, expected_error):
    """Excelの演算順序、空欄と空文字、数値文字列、真偽値、有効桁、比較、丸めとエラーの伝播を同じ入力で照合できる。"""
    calc = calculator()
    for expression, expected in OPERATORS.items():
        assert equivalent(evaluate(calc, expression), expected), expression
    assert calc.compute("A4") == BLANK and calc.compute('""') == ("text", "")
    assert calc.compute("A1:A2+{4,5}")[1]["matrix"] == [[number(5), number(6)], [number(6), number(7)]]
    assert calc.compute("TRUE&FALSE&3.40&A4") == string("TRUEFALSE3.4")
    assert calc.compute("2%+1") == number("1.02")
    assert evaluate(calc, "{1,2}+{1,2,3}") == "#N/A"
    assert evaluate(calc, "COUNT(#DIV/0!)") == 0
    calc.variables["PENDING"] = None
    with expected_error(FormulaLimit, match="集計に使う式"):
        calc.compute("SUM(PENDING)")
    assert evaluate(calc, 'IFERROR("r"+1,8)') == 8
    assert evaluate(calc, "0^-1") == "#NUM!"
    assert evaluate(calc, "2^10001") == "#NUM!"
    assert evaluate(calc, "1E309") == "#NUM!"
    for token in ("#N/A", "#VALUE!", "#REF!", "#NUM!", "#NAME?", "#DIV/0!", "#NULL!"):
        assert evaluate(calc, "1+" + token) == token
    assert as_value(number("1E-23")) == "1E-23"
    assert calc.string(("number", 5)) == "5"
    assert calc.numeric(BLANK) == 0
    with expected_error(FormulaProblem, match="型"):
        calc.numeric(("date", "2022-02-02"))
    for input_text, kind, reason in (("1,000", "number", "数値"), ("A", "boolean", "TRUE"), ("1", "other", "型")):
        with expected_error(ValueError, match=reason):
            input_value(input_text, kind)
    assert input_value("FALSE", "boolean") == ("boolean", False)
    assert input_value("1", "boolean") == ("boolean", True)
    with expected_error(FormulaProblem, match="文字数"):
        string("a" * 32768)
    with expected_error(FormulaProblem, match="数値"):
        number("NaN")
    with expected_error(FormulaLimit, match="上限"):
        cartesian(200, 110)
    with expected_error(FormulaLimit, match="配列"):
        array([[number(1)], [number(1), number(2)]])
    raw = workbook({"計算": [[1]]})
    protected = edit(opened(raw, "xlsx"), "cell", "B1", "=IFERROR(A1/0,TRUE)", type="formula")
    assert "recalculate" in roundtrip(client, protected)["commands"]
    assert load_workbook(BytesIO(protected.pkg.raw), data_only=True).active["B1"].value is True
    assert protected.view("計算", "B1")["rows"][0][0]["text"] == "TRUE"


def test_office_462_2_dates(client, expected_error):
    """1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる。"""
    from tests.office_arguments import DATES, INPUTS

    measured = json.loads(Path("tests/office_evidence/arguments.json").read_text())["observations"]
    cases = measured["desktop"]
    assert len(DATES) == 166 and date_display(Decimal(0), "yyyy-mm-dd", False) == "1900-01-00"
    assert len([c for c in measured["checks"] if c["issue"] == 462 and c["success"]]) == 2
    for mode in ("1900", "1904"):
        calc = calculator()
        calc.since1904 = mode == "1904"
        for formula in DATES:
            assert equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]), formula

    assert [from_serial(n, False) for n in (59, 60, 61)] == ["1900-02-28", "1900-02-29", "1900-03-01"]
    assert [from_serial(n, True) for n in (59, 60, 61)] == ["1904-02-29", "1904-03-01", "1904-03-02"]
    assert to_serial(date(1904, 1, 1), True) == 0
    assert to_serial(date(1900, 3, 1), False) == 61
    assert date_display(Decimal("1.5"), "[h]:mm:ss", False) == "36:00:00"
    assert date_display(Decimal("0.5"), "hh:mm:ss", False) == "12:00:00"
    assert date_display(Decimal("61.5"), "yyyy-mm-dd hh:mm:ss", False) == "1900-03-01 12:00:00"
    assert date_display(Decimal(43586), "ggge年m月d日", False) == "令和1年5月1日"
    assert date_display(Decimal(32516), "ggge年m月d日", False) == "平成1年1月8日"
    with expected_error(ValueError, match="16桁"):
        input_value("1234567890123456", "number")
    key = "0001234567890123456789"
    raw = modify(blank("xlsx"), MAIN, b"<sheets>", b'<workbookPr date1904="1"/><sheets>')
    edited = edit(opened(raw, "xlsx"), "cell", "A1", key, type="text")
    assert "format" in roundtrip(client, edited)["commands"]
    assert edited.since1904 and edited.values["Sheet1", "A1"] == string(key)
    assert edited.calc.compute("DATE(1904,1,1)") == number(0)
    assert load_workbook(BytesIO(edited.pkg.raw)).active["A1"].value == key
    for input_type, text, pair in (
        ("s", "0", ("text", "共有")),
        ("d", "2026-01-01", ("date", "2026-01-01")),
        ("b", "true", ("boolean", True)),
        ("e", "#REF!", ("error", "#REF!")),
        ("str", "", ("text", "")),
    ):
        from lxml import etree as xml

        assert typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair
    for xml_literal in ('<c t="s"><v>47</v></c>', '<c t="n"><v>nan</v></c>', '<c t="n"><v>a</v></c>'):
        with expected_error(ValueError, match="セル"):
            typed(xml.fromstring(xml_literal), [])


def test_office_462_3_calculation_lock(client, expected_error):
    """手動計算・揮発性関数・循環・反復計算と保存値を区別し、古い計算結果の申請を防いで再計算を明示的に確定できる。"""
    raw = workbook({"台帳": [[12, 25]]})
    formula = modify(raw, SHEET, b"<v>25", b"<f>A1*2</f><v>25")
    book = opened(formula, "xlsx")
    assert book.view("台帳", "B1")["rows"][0][0]["text"] == "24" and book.values["台帳", "B1"] == number(25)
    with expected_error(ValueError, match="保存値"):
        book.projection("台帳", "B1")
    deferred = modify(formula, MAIN, b"<calcPr ", b'<calcPr calcMode="manual" ')
    manual = opened(deferred, "xlsx")
    assert "recalculate" in roundtrip(client, manual)["commands"]
    before = manual.view("台帳", "B1")["rows"][0][0]
    assert before["text"] == "25" and "手動" in before["problem"]
    with expected_error(ValueError, match="手動"):
        edit(manual, "cell", "A1", "3", type="number")
    with expected_error(ValueError, match="未計算"):
        manual.projection("台帳", "B1")
    updated = edit(manual, "recalculate", "A1")
    assert updated.manual and updated.projection("台帳", "B1") == [[24]]
    next_value = edit(updated, "cell", "A1", 11, type="number", recalculate="yes")
    assert next_value.projection("台帳", "B1") == [[22]]
    for expression in ("NOW()", "TODAY()", "A1+B1", "_xlfn.UNKNOWN(1)"):
        payload = modify(formula, SHEET, b"A1*2", expression.encode())
        blocked = opened(payload, "xlsx")
        assert blocked.view("台帳", "B1")["rows"][0][0]["problem"]
        with expected_error(ValueError, match="計算が完了"):
            edit(blocked, "recalculate", "A1")
        assert blocked.pkg.raw == payload
    iterative = opened(modify(formula, MAIN, b"<calcPr ", b'<calcPr iterate="1" '), "xlsx")
    with expected_error(ValueError, match="反復"):
        edit(iterative, "recalculate", "B1")
    with expected_error(ValueError, match="シート"):
        edit(book, "cell", "A1", 3, sheet="無", type="number")
    with expected_error(ValueError, match="未対応"):
        edit(book, "unknown", "A1")


def verify_excel_references(expected_error):
    raw = workbook({"計算": DATA})
    book = opened(raw, "xlsx")
    expressions = [
        "VLOOKUP(2,{1,100;2,150;2,180;3,200},2)",
        "INDEX(A1:B3,,2)",
        "SUM(INDEX(A1:B3,,2))",
        'SUMIF(C1:C3,"営業",B1)',
        'AVERAGEIF(A1:A3,">1",B1:B2)',
        "COUNTIF(D1:D3,123)",
        'TEXT(5,"00000")',
        'TEXT(60,"yyyy/mm/dd")',
        "ROUND(-25.45,-1.5)",
        "IFERROR(A4,1)",
        'IFERROR(A4,1)=""',
    ]
    for i, formula in enumerate(expressions, 1):
        book.put(("計算", f"F{i}"), "=" + formula, "formula")
    book = opened(book.pkg.save(), "xlsx")
    book.update()
    for cost, amount, total, average in [(30, 40, 60, 25), (50, 60, 80, 35)]:
        if cost != 30:
            book = edit(book, "cell", "B3", cost, type="number")
        cached = load_workbook(BytesIO(book.pkg.save()), data_only=True).active
        assert [cached[f"F{i}"].value for i in range(1, len(expressions) + 1)] == [
            180,
            20,
            total,
            amount,
            average,
            1,
            "00005",
            "1900/02/29",
            -30,
            0,
            True,
        ]
    calc = calculator()
    assert evaluate(calc, 'SUMIF(C1:C3,"営業",B1048576)') == "#REF!"
    calc.definitions[(None, "金額")] = "B1:B3"
    assert evaluate(calc, 'SUMIF(C1:C3,"営業",金額)') == 40
    assert evaluate(calc, "ROUNDUP(10,-309)") == "#NUM!"
    assert evaluate(calc, "ROUNDDOWN(10,-309)") == 0
    with expected_error(FormulaLimit, match="並び順"):
        calc.compute("VLOOKUP(3,{1,20;3,80;2,40},2)")


def test_office_463_1_function_index(client, expected_error):
    """既存41関数と追加の積和・条件付き集計・検索・文字・日付・統計・財務関数を引数の省略・検索方向・重複・集計先の範囲とともに検査し、未検証の候補を区別できる。"""
    verify_excel_references(expected_error)
    rows = {row["name"]: row for row in functions()}
    assert {row["name"] for row in Client(client).run("create", format="xlsx")["functions"]} == rows.keys()
    exercised = {f.split("(")[0] for f in FUNCTIONS} | {"TODAY", "NOW"}
    assert len(rows) >= 500 and len(OLD) == 41 and OLD.keys() <= exercised
    from packages.model.src.office_functions import EXCEL_2019_ERRORS
    from packages.model.src.office_workspace import inspect as inspect_book
    from tests import office_arguments as evidence

    batch = json.loads(Path("tests/office_evidence/arguments.json").read_text())["observations"]
    machine = batch["desktop"]
    assert machine["product"] == "HomeBusiness2019Retail" and machine["Excel"]["language"] == 1041
    assert machine["normalOpen"] == [dict(name="arguments.xlsx", mode="xlNormalLoad", alerts=True, readOnly=False)]
    assert batch["sdk"]["validations"] == {"arguments.xlsx": {"count": 0, "locations": []}}
    assert list(evidence.results(machine)) == batch["checks"] and batch["expressions"] == evidence.INPUTS
    assert set(evidence.EDGE) == {f.split("(")[0] for f in FUNCTIONS} and len(evidence.EDGE) == 58
    for mode in ("1900", "1904"):
        measurements = machine["serial" + mode]
        expected = evidence.expected(mode == "1904")
        assert machine["app" + mode] == expected and len(measurements) == len(expected) == 854
        unknown = []
        for f, actual, wanted in zip(evidence.INPUTS, measurements, expected, strict=True):
            if not equivalent(actual, wanted):
                assert actual == "#NAME?", (f, actual, wanted)
                unknown.append(f.partition("(")[0])
        assert set(unknown) == EXCEL_2019_ERRORS and len(unknown) == 31
    message = rows["XLOOKUP"]["note"]
    assert "Excel 2019" in message and "#NAME?" in message and "#463 AC-01" in message
    assert "#463 AC-02" in rows["UNIQUE"]["note"] and "#463 AC-03" in rows["LAMBDA"]["note"]
    assert "揮発性" in rows["NOW"]["note"] and "未検証" in rows["MAXIFS"]["note"]
    book = opened(workbook({"計算": DATA}), "xlsx")
    book.put(("計算", "F1"), "=XLOOKUP(2,A1:A3,B1:B3)+XLOOKUP(1,A1:A3,B1:B3)", "formula")
    book.put(("計算", "F2"), '="FILTER(1)"', "formula")
    book.put(("計算", "F3"), "=IF(TRUE,_xlfn.LET(x,4,x+1),0)", "formula")
    book = opened(book.pkg.save(), "xlsx")
    book.update()
    payload = book.pkg.save()
    report = inspect_book(payload, "申請.xlsx")
    warning = [r for r in report["findings"] if "Excel 2019" in r["remedy"]]
    assert [r["position"] for r in warning] == ["計算!F1", "計算!F3"]
    assert [r["reason"] for r in warning] == ["XLOOKUP の旧版での再計算", "LET の旧版での再計算"]
    assert not report["unknown"] and not report["locked"] and book.report()["counts"] == report["counts"]
    assert len(book.report()["findings"]) == len(report["findings"])
    assert load_workbook(BytesIO(payload), data_only=True).active["F1"].value == 30
    book = book.change_value(("計算", "F1"), "15", "number")
    assert not any(r["position"] == "計算!F1" for r in book.report()["findings"])

    assert rows["SUMPRODUCT"]["arguments"] == [1, 255]
    assert not rows["WEBSERVICE"]["arguments"] and "未検証" in rows["WEBSERVICE"]["note"]
    calc = calculator()
    for formula, wanted in FUNCTIONS.items():
        assert equivalent(evaluate(calc, formula), wanted), formula
    extra = {
        "IFNA(1/0,2)": "#DIV/0!",
        "IFNA(5,0)": 5,
        'IFNA(XMATCH("無",C1:C3),10)': 10,
        'XMATCH("営*",C1:C3,2,-1)': 3,
        "XMATCH(3,A1:A3,0,2)": 3,
        "XMATCH(1,{3;2;1},0,-2)": 3,
        "XMATCH(1,A1:A3,0,0)": "#VALUE!",
        'XMATCH("A",C1:C3,2,2)': "#VALUE!",
        "XLOOKUP(2,A1:A3,B1:B3,,0,1)": 20,
        "XLOOKUP(9,A1:A3,B1:B3)": "#N/A",
        "XLOOKUP(3,A1:A3,B1:B2)": "#VALUE!",
        "XLOOKUP(2,A1:A3,B1:B3,1/0)": 20,
        'TEXTAFTER("a::B::c","::",-1)': "c",
        'TEXTBEFORE("a-b-c","-",2)': "a-b",
        'TEXTBEFORE("aaa","X",1,0,0,"なし")': "なし",
        'TEXTAFTER("aaa","A",1,1)': "aa",
        'TEXTAFTER("a","x")': "#N/A",
        'TEXTAFTER("a","x",0)': "#VALUE!",
        'TEXTBEFORE("abc","X",1,0,1)': "abc",
        'TEXTAFTER("a","")': "#VALUE!",
        'TEXTSPLIT("a:b:c",":")': "a",
        'TEXTJOIN("",TRUE,"",1,2)': "12",
        'SUBSTITUTE("a:a:a",":","-",2)': "a:a-a",
        'SUBSTITUTE("a","","b")': "a",
        'SUBSTITUTE("a","a","b",3)': "a",
        'FIND("z","abc",1)': "#VALUE!",
        "EOMONTH(1,1)": 59,
        "NETWORKDAYS(7,1)": -5,
        "WORKDAY(9,-1)": 6,
        "MEDIAN(1,2)": 1.5,
        "STDEV.S(3)": "#DIV/0!",
        'MEDIAN("ab")': "#VALUE!",
        "MAXIFS(A1:A3,B1:B2,1)": "#VALUE!",
        "SUMPRODUCT(A1:A2,A1:A3)": "#VALUE!",
        "PMT(.1,1,100)": -110,
        "PMT(0,0,10)": "#NUM!",
        "PMT(0,2,20,4,1)": -12,
        "NPV(-1,10)": "#DIV/0!",
        "IRR(B1:B3)": "#NUM!",
        "IRR(E1:E3,-1)": "#NUM!",
        "IRR({-1,0,1},0)": 0,
        "SUM()": "#VALUE!",
    }
    for expression, expected in extra.items():
        assert equivalent(evaluate(calc, expression), expected), expression
    for name in ("TODAY", "NOW"):
        with expected_error(FormulaLimit, match="揮発性"):
            calc.compute(name + "()")
    with expected_error(FormulaLimit, match="並び順"):
        calc.compute("XMATCH(2,{2;3;1},0,2)")
    with expected_error(FormulaLimit, match="分割"):
        calc.compute('TEXTSPLIT("a:b",":",,0,1)')


def test_office_463_2_dynamic_arrays(client, expected_error):
    """動的配列、配列定数、暗黙の交差、スピル参照と共有式を保持し、展開先の衝突を示して解消後に再展開できる。"""
    raw = workbook({"計算": DATA})
    base = opened(raw, "xlsx")
    expanded = edit(base, "cell", "G1", "=SEQUENCE(A3,2,1,2)", type="formula")
    assert "cell" in roundtrip(client, expanded)["commands"]
    assert expanded.projection("計算", "G1:H3") == [[1, 3], [5, 7], [9, 11]]
    assert expanded.formulas["計算", "G1"] == "_xlfn.SEQUENCE(A3,2,1,2)"
    assert expanded.cells["計算", "G1"].get("cm") == "1"
    with expected_error(ValueError, match="展開先"):
        edit(expanded, "cell", "H2", "10", type="number")
    counted = edit(expanded, "cell", "I1", "=SUM(G1#)", type="formula")
    assert counted.projection("計算", "I1") == [[36]]
    assert counted.formulas["計算", "I1"] == "SUM(_xlfn.ANCHORARRAY(G1))"
    shrunk = edit(counted, "cell", "A3", "1", type="number")
    assert shrunk.projection("計算", "G1:I3") == [[1, 3, 4], [None, None, None], [None, None, None]]
    assert len(shrunk.pkg.targets(shrunk.pkg.main, "sheetMetadata")) == 1
    removed = edit(opened(expanded.pkg.raw, "xlsx"), "cell", "G1", 7, type="number")
    assert removed.projection("計算", "G1:H3") == [[7, None], [None, None], [None, None]]
    before = edit(opened(raw, "xlsx"), "cell", "H2", "確定", type="text")
    with expected_error(ValueError, match="#SPILL! H2"):
        edit(opened(before.pkg.raw, "xlsx"), "cell", "G1", "=SEQUENCE(2,2)", type="formula")
    cleared = edit(before, "cell", "H2", type="blank")
    again = edit(cleared, "cell", "G1", "=SEQUENCE(2,2)", type="formula")
    assert again.projection("計算", "G1:H2") == [[1, 2], [3, 4]]
    examples = {
        "FILTER(A1:B3,A1:A3>1)": [[2, 20], [3, 30]],
        "FILTER(A1:A3,A1:A3>8,99)": [[99]],
        "FILTER({1,2,3;4,5,6},{TRUE,FALSE,TRUE})": [[1, 3], [4, 6]],
        "SORT(A1:B3,2,-1)": [[3, 30], [2, 20], [1, 10]],
        "SORT({3,1,2},1,1,TRUE)": [[1, 2, 3]],
        "SORTBY(B1:B3,A1:A3,-1)": [[30], [20], [10]],
        "UNIQUE(C1:C3)": [["営業"], ["開発"]],
        "UNIQUE(C1:C3,FALSE,TRUE)": [["開発"]],
        "TRANSPOSE(A1:B2)": [[1, 2], [10, 20]],
        "{1,2;3,4}": [[1, 2], [3, 4]],
        'TEXTSPLIT("a::b|c:d",":","|",TRUE)': [["a", "b"], ["c", "d"]],
        "@A1:A3": [[1]],
        "SINGLE(A1:A3)": [[1]],
    }
    for expr, expected in examples.items():
        sample = edit(opened(raw, "xlsx"), "cell", "G1", "=" + expr, type="formula")
        actual = sample.projection("計算", "G1:I3")
        assert [r[: len(expected[0])] for r in actual[: len(expected)]] == expected, expr
    calc = calculator()
    for expr in ("SORT(A1:A3,4)", "SORTBY(A1:A3,A1:A2)", "SEQUENCE(0)", "FILTER(A1:A3,A1:A2)", "@A1:B2"):
        assert evaluate(calc, expr) == "#VALUE!"
    assert evaluate(calc, "A1#") == "#REF!"
    assert evaluate(calc, "@2") == 2
    assert evaluate(calc, "FILTER(A1:A3,A1:A3>4)") == "#CALC!"
    with expected_error(FormulaLimit, match="展開先"):
        calc.compute("SEQUENCE(500,100)")
    with expected_error(ValueError, match="交差"):
        native_formula("1+@A1:A3")
    with expected_error(ValueError, match="交差"):
        native_formula("@A1:A3+2")
    assert native_formula("'明細'!A1#")[0] == "_xlfn.ANCHORARRAY('明細'!A1)"
    base = workbook({"共有": [[1, 2], [3, 6]]})
    shared = modify(base, SHEET, b"<v>2", b'<f t="shared" ref="B1:B2" si="1">A1*2</f><v>2')
    shared = modify(shared, SHEET, b"<v>6", b'<f t="shared" si="1"/><v>6')
    sheet = edit(opened(shared, "xlsx"), "cell", "A2", 4, type="number")
    assert sheet.formulas["共有", "B2"] == "A2*2" and sheet.projection("共有", "B1:B2") == [[2], [8]]
    assert rewrite("$A1+B$2+$C$3", shift=(2, 3)) == "$A3+E$2+$C$3"
    with expected_error(ValueError, match="共有数式"):
        edit(sheet, "cell", "B2", "5", type="number")


def test_office_463_3_names_and_lambda(client, expected_error):
    """名前とLET・LAMBDAを展開し、未知の関数、未確定の外部式や再帰上限をゼロや空欄に置き換えず、編集前の式を残せる。"""
    example = workbook({"計算": [[100]]})
    definitions = '<definedNames><definedName name="旅費">計算!$A$1</definedName><definedName name="二倍">_xlfn.LAMBDA(_xlpm.x,_xlpm.x*2)</definedName></definedNames>'
    raw = modify(example, MAIN, b"</sheets>", ("</sheets>" + definitions).encode())
    result = edit(opened(raw, "xlsx"), "cell", "B1", "=LET(n,二倍(旅費),n+1)", type="formula")
    assert "define" in roundtrip(client, result)["commands"]
    assert result.projection("計算", "B1") == [[201]]
    value = edit(result, "cell", "B2", "=LAMBDA(y,y*2)(5)", type="formula")
    assert value.formulas["計算", "B2"] == "_xlfn.LAMBDA(_xlpm.y,_xlpm.y*2)(5)"
    assert value.projection("計算", "B2") == [[10]]
    assert value.calc.compute("計算!旅費") == number(100)
    assert evaluate(value.calc, "LET(a,2,b,a+1,a*b)") == 6
    assert evaluate(value.calc, "LET(5,2,3)") == "#VALUE!"
    assert evaluate(value.calc, "LAMBDA(3,2)") == "#VALUE!"
    assert evaluate(value.calc, "LAMBDA(x,x)()") == "#VALUE!"
    with expected_error(ValueError, match="引数"):
        edit(opened(raw, "xlsx"), "cell", "B2", "=LAMBDA(x,x+1)", type="formula")
    calc = calculator()
    calc.definitions[None, "F"] = "LAMBDA(x,F(x))"
    with expected_error(FormulaLimit, match="再帰"):
        calc.compute("F(3)")
    with expected_error(FormulaLimit, match="計算量"):
        calc.spend(2000001)
    for expr in (
        "_xlfn.MISSING(1)",
        'WEBSERVICE("secret")',
        "A1:[1]",
        "(",
        "1 2",
        "A1:",
        "#",
        "1+" * 900,
        "1" * 8200,
        "(" * 80 + "1" + ")" * 80,
        "'別紙'!2",
        "{}",
        "{1 2}",
    ):
        with expected_error(FormulaLimit):
            calculator().compute(expr)
    assert evaluate(calculator(), "別紙!A1") == "#REF!"
    assert Expression(" 計算!A1:計算!A3 ").parse() == ("range", "計算", "A1:A3")
    assert tokens("'東京''駅'!$A$1")[0][0] == "qualifier"
    with expected_error(ValueError, match="数式は"):
        edit(opened(raw, "xlsx"), "cell", "B1", "1+1", type="formula")
