"""41関数の候補正本と実計算を独立期待値で照合する。"""

import copy

from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src.spreadsheet_formula import equivalent, recalculate
from packages.model.src.spreadsheet_functions import FUNCTIONS

DOC = "c" * 32


def sample():
    g = Grid(new_table(DOC, "関数", 8, 8))
    for r, c, value, kind in (
        (1, 0, "営業", "text"),
        (2, 0, "営業", "text"),
        (3, 0, "総務", "text"),
        (2, 1, "x", "text"),
        (1, 2, "1", "number"),
        (2, 2, "2", "number"),
        (3, 2, "3", "number"),
        (1, 3, "一", "text"),
        (2, 3, "二", "text"),
        (3, 3, "三", "text"),
        (1, 4, "1000", "number"),
        (2, 4, "2500", "number"),
        (3, 4, "700", "number"),
    ):
        g.select(r, c)
        g.write(value, kind=kind)
    g.sheet["rows"][2]["hidden"] = True
    g.sheet.update(calculation_version=1, calculation_at="2026-12-24T15:00:00Z", calculation_zone="Asia/Tokyo")
    return g.sheet


def calculate(sheet, text):
    changed = copy.deepcopy(sheet)
    changed["cells"].append(
        {
            "row": changed["rows"][-1]["id"],
            "column": changed["columns"][-1]["id"],
            "input": {"kind": "blank", "value": None},
            "formula": text,
        }
    )
    changed, notes, _ = recalculate(changed)
    return changed["cells"][-1]["result"], notes


def expectation(value):
    if isinstance(value, str) and value.startswith("#"):
        return {"kind": "error", "value": value}
    if type(value) is bool:
        return {"kind": "boolean", "value": value}
    if type(value) in (int, float):
        return {"kind": "number", "value": value}
    if isinstance(value, tuple):
        return {"kind": value[0], "value": value[1]}
    return {"kind": "text", "value": value}


def test_function_catalog_complete_normal_boundary_invalid():
    """41件それぞれの正常・境界・異常を独立の期待値で照合する。"""
    cases = {
        "SUM": [("SUM(E2:E4)", 4200), ("SUM(B2)", 0), ("SUM()", "#VALUE!")],
        "AVERAGE": [("AVERAGE(E2:E4)", 1400), ("AVERAGE(E2)", 1000), ("AVERAGE(B2)", "#DIV/0!")],
        "MIN": [("MIN(E2:E4)", 700), ("MIN(E2)", 1000), ("MIN(B2)", "#VALUE!")],
        "MAX": [("MAX(E2:E4)", 2500), ("MAX(E2)", 1000), ("MAX(B2)", "#VALUE!")],
        "COUNT": [("COUNT(E2:E4)", 3), ("COUNT(B2)", 0), ("COUNT()", "#VALUE!")],
        "COUNTA": [("COUNTA(A2:A4)", 3), ("COUNTA(B2)", 0), ("COUNTA()", "#VALUE!")],
        "COUNTBLANK": [("COUNTBLANK(B2:B4)", 2), ('COUNTBLANK("")', 1), ("COUNTBLANK(A2,A3)", "#VALUE!")],
        "ROUND": [("ROUND(1.25,1)", 1.3), ("ROUND(-1.25,1)", -1.3), ("ROUND(2,16)", "#VALUE!")],
        "ROUNDUP": [("ROUNDUP(1.21,1)", 1.3), ("ROUNDUP(-1.21,1)", -1.3), ('ROUNDUP("a",1)', "#VALUE!")],
        "ROUNDDOWN": [("ROUNDDOWN(1.29,1)", 1.2), ("ROUNDDOWN(-1.29,1)", -1.2), ("ROUNDDOWN(1,-16)", "#VALUE!")],
        "ABS": [("ABS(-2)", 2), ("ABS(0)", 0), ('ABS("a")', "#VALUE!")],
        "SUBTOTAL": [
            ("SUBTOTAL(9,E2:E4)", 4200),
            ("SUBTOTAL(109,E2:E4)", 1700),
            ("SUBTOTAL(12,E2:E4)", "#VALUE!"),
        ],
        "IF": [("IF(TRUE,2,1/0)", 2), ("IF(FALSE,2)", False), ('IF("x",1,2)', "#VALUE!")],
        "IFS": [("IFS(FALSE,1/0,TRUE,5)", 5), ("IFS(FALSE,1)", "#N/A"), ("IFS(TRUE,1,FALSE)", "#VALUE!")],
        "IFERROR": [("IFERROR(1/0,7)", 7), ("IFERROR(7,1/0)", 7), ("IFERROR(1/0)", "#VALUE!")],
        "AND": [("AND(TRUE,1)", True), ("AND(TRUE,B2)", False), ('AND("x",TRUE)', "#VALUE!")],
        "OR": [("OR(FALSE,TRUE)", True), ("OR(FALSE,0)", False), ("OR()", "#VALUE!")],
        "NOT": [("NOT(FALSE)", True), ("NOT(B2)", True), ("NOT(TRUE,FALSE)", "#VALUE!")],
        "SUMIF": [
            ('SUMIF(A2:A4,"営業",E2:E4)', 3500),
            ('SUMIF(A2:A4,"未登録",E2:E4)', 0),
            ('SUMIF(A2:A4,"営業",E2:E3)', "#VALUE!"),
        ],
        "SUMIFS": [
            ('SUMIFS(E2:E4,A2:A4,"営業")', 3500),
            ('SUMIFS(E2:E4,A2:A4,"営業",E2:E4,">2000")', 2500),
            ('SUMIFS(E2:E4,A2:A4,"営業",E2:E4)', "#VALUE!"),
        ],
        "COUNTIF": [
            ('COUNTIF(A2:A4,"営業")', 2),
            ('COUNTIF(A2:A4,"営*")', 2),
            ("COUNTIF(A2:A4,E2:E4)", "#VALUE!"),
        ],
        "COUNTIFS": [
            ('COUNTIFS(A2:A4,"営業",E2:E4,">1000")', 1),
            ('COUNTIFS(B2:B4,"")', 2),
            ('COUNTIFS(A2:A4,"営業",E2:E4)', "#VALUE!"),
        ],
        "AVERAGEIF": [
            ('AVERAGEIF(A2:A4,"営業",E2:E4)', 1750),
            ('AVERAGEIF(A2:A4,"未登録",E2:E4)', "#DIV/0!"),
            ('AVERAGEIF(A2:A4,"営業",E2:E3)', "#VALUE!"),
        ],
        "AVERAGEIFS": [
            ('AVERAGEIFS(E2:E4,A2:A4,"営業")', 1750),
            ('AVERAGEIFS(E2:E4,A2:A4,"営業",E2:E4,">1000")', 2500),
            ('AVERAGEIFS(E2:E4,A2:A4,"営業",E2:E4)', "#VALUE!"),
        ],
        "XLOOKUP": [
            ('XLOOKUP("営業",A2:A4,E2:E4)', 1000),
            ('XLOOKUP("未登録",A2:A4,E2:E4,"なし")', "なし"),
            ('XLOOKUP("営業",A2:A4,E2:E3)', "#VALUE!"),
        ],
        "VLOOKUP": [
            ('VLOOKUP("営業",A2:E4,5,FALSE)', 1000),
            ("VLOOKUP(2.5,C2:D4,2,TRUE)", "二"),
            ('VLOOKUP("営業",A2:E4,6,FALSE)', "#VALUE!"),
        ],
        "INDEX": [("INDEX(A2:E4,2,5)", 2500), ("INDEX(E2,1)", 1000), ("INDEX(E2:E4,0)", "#VALUE!")],
        "MATCH": [('MATCH("総務",A2:A4,0)', 3), ('MATCH("営*",A2:A4,0)', 1), ('MATCH("未登録",A2:A4,0)', "#N/A")],
        "LEFT": [('LEFT("日本語",2)', "日本"), ('LEFT("日本語",0)', ""), ('LEFT("日本語",-1)', "#VALUE!")],
        "RIGHT": [('RIGHT("日本語",2)', "本語"), ('RIGHT("日本語",0)', ""), ('RIGHT("日本語",-1)', "#VALUE!")],
        "MID": [('MID("日本語",2,1)', "本"), ('MID("日本語",5,2)', ""), ('MID("日本語",0,1)', "#VALUE!")],
        "LEN": [('LEN("日本語")', 3), ('LEN("😀")', 1), ('LEN("a","b")', "#VALUE!")],
        "TRIM": [('TRIM(" A  B ")', "A B"), ('TRIM("  ")', ""), ('TRIM("a","b")', "#VALUE!")],
        "CONCAT": [('CONCAT("A","B")', "AB"), ("CONCAT(D2:D4)", "一二三"), ("CONCAT()", "#VALUE!")],
        "TEXT": [
            ('TEXT(0.125,"0.0%")', "12.5%"),
            ('TEXT(DATE(2024,2,29),"yyyy-mm-dd")', "2024-02-29"),
            ('TEXT(1,"unknown")', "#VALUE!"),
        ],
        "DATE": [
            ("DATE(2024,2,29)", ("date", "2024-02-29")),
            ("DATE(1,1,1)", ("date", "0001-01-01")),
            ("DATE(2023,2,29)", "#VALUE!"),
        ],
        "YEAR": [
            ("YEAR(DATE(2024,2,29))", 2024),
            ("YEAR(DATE(9999,12,31))", 9999),
            ('YEAR("2024-02-29")', "#VALUE!"),
        ],
        "MONTH": [
            ("MONTH(DATE(2024,2,29))", 2),
            ("MONTH(DATE(2024,12,31))", 12),
            ('MONTH("2024-02-29")', "#VALUE!"),
        ],
        "DAY": [("DAY(DATE(2024,2,29))", 29), ("DAY(DATE(2024,1,1))", 1), ('DAY("2024-02-29")', "#VALUE!")],
        "TODAY": [("TODAY()", ("date", "2026-12-25")), ("YEAR(TODAY())", 2026), ("TODAY(1)", "#VALUE!")],
        "NOW": [("NOW()", ("datetime", "2026-12-25T00:00:00")), ("DAY(NOW())", 25), ("NOW(1)", "#VALUE!")],
    }
    assert len(FUNCTIONS) == 41 and set(FUNCTIONS) == set(cases)
    source = sample()
    for name, triples in cases.items():
        assert len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2]
        for formula, value in triples:
            actual, _ = calculate(source, "=" + formula)
            assert actual == expectation(value), formula


def test_function_extended_lookup_comparisons_subtotal_limits(expected_error, monkeypatch):
    """照合方式、行列形状、ワイルドカード、型・小計・計算時点を追加検査する。"""
    from packages.model.src import spreadsheet_formula as model

    sheet = sample()
    cases = (
        ('XLOOKUP("営業",A2:A4,E2:E4,0,0,-1)', 2500),
        ('XLOOKUP("営*",A2:A4,E2:E4,0,2)', 1000),
        ("XLOOKUP(2.5,C2:C4,E2:E4,0,-1)", 2500),
        ("XLOOKUP(2.5,C2:C4,E2:E4,0,1)", 700),
        ("XLOOKUP(3,C2:C4,E2:E4,1/0)", 700),
        ("IFERROR(0^-1,9)", 9),
        ("XLOOKUP(0,C2:C4,E2:E4)", "#N/A"),
        ("XLOOKUP(1,C2:C4,E2:E4,0,0,0)", "#VALUE!"),
        ("XLOOKUP(1,A2:E4,E2:E4)", "#VALUE!"),
        ("MATCH(2.5,C2:C4,1)", 2),
        ("MATCH(2,C2:C4,-1)", "#VALUE!"),
        ("VLOOKUP(0,C2:D4,2,TRUE)", "#N/A"),
        ('VLOOKUP("営*",A2:E4,5,FALSE)', 1000),
        ('VLOOKUP("未登録",A2:E4,5,FALSE)', "#N/A"),
        ('COUNTIF(E2:E4,">=1000")', 2),
        ('COUNTIF(E2:E4,"<=1000")', 2),
        ('COUNTIF(E2:E4,"<>1000")', 2),
        ('COUNTIF(E2:E4,"<1000")', 1),
        ('COUNTIF(A2:A4,">=営業")', 3),
        ('COUNTIF("a?","a~?")', 1),
        ('COUNTIF("a","*")', 1),
        ('COUNTIF("a","b*")', 0),
        ('COUNTIF(TRUE,"TRUE")', 1),
        ('COUNTIF(A2:A4,"<総務")', 2),
        ("COUNTIF(A2:A4,TRUE)", 0),
        ("COUNTIF(TRUE,TRUE)", 1),
        ('XLOOKUP("営*",A2:A4,E2:E4,0,2,-1)', 2500),
        ('TEXT(DATE(2024,2,29),"hh:mm")', "#VALUE!"),
        ('COUNTIF(DATE(2024,2,29),"2024-02-29")', 1),
        ('COUNTIF(DATE(2024,2,29),"not-date")', 0),
        ('COUNTIF(1,"営業")', 0),
        ("SUBTOTAL(6,C2:C4)", 6),
        ("SUBTOTAL(10,C2:C4)", 1),
        ("SUBTOTAL(11,C2:C4)", 2 / 3),
        ("SUBTOTAL(7,C2:C4)", 1),
        ("SUBTOTAL(8,C2:C4)", (2 / 3) ** 0.5),
        ("SUBTOTAL(7,C2)", "#DIV/0!"),
        ("SUBTOTAL(100,C2:C4)", "#VALUE!"),
        ('TEXT(-1234.5,"¥#,##0.0")', "-¥1,234.5"),
        ('TEXT(NOW(),"hh:mm")', "00:00"),
        ('TEXT("a","0")', "#VALUE!"),
        ('TRIM("a\n b")', "a b"),
    )
    for formula, expected in cases:
        data, _ = calculate(sheet, "=" + formula)
        if formula == "SUBTOTAL(8,C2:C4)":
            assert abs(data["value"] - expected) < 1e-12
        else:
            assert data == expectation(expected), formula
    sheet["cells"].append(
        {
            "row": sheet["rows"][0]["id"],
            "column": sheet["columns"][0]["id"],
            "input": {"kind": "date", "value": "20240229"},
        }
    )
    assert calculate(sheet, '=TEXT(A1,"yyyy-mm-dd")')[0]["value"] == "2024-02-29"
    assert calculate(sheet, "=MATCH(DATE(2024,2,29),A1,0)")[0]["value"] == 1
    for column, raw in ((1, "01:02"), (2, "01:02:00"), (3, "01:03:00")):
        sheet["cells"].append(
            {"row": "r1", "column": sheet["columns"][column]["id"], "input": {"kind": "time", "value": raw}}
        )
    assert calculate(sheet, "=COUNTIF(B1:D1,C1)")[0] == {"kind": "number", "value": 2}
    # 入れ子の小計を二重に数えない。
    target = copy.deepcopy(sheet)
    target["cells"].append(
        {
            "row": target["rows"][4]["id"],
            "column": target["columns"][4]["id"],
            "input": {"kind": "blank", "value": None},
            "formula": "=SUBTOTAL(9,E2:E4)",
        }
    )
    target = recalculate(target)[0]
    assert calculate(target, "=SUBTOTAL(9,E2:E5)")[0]["value"] == 4200
    target["calculation_at"] = "2026-12-24T14:59:59Z"
    assert calculate(target, "=TODAY()")[0]["value"] == "2026-12-24"
    target.pop("calculation_at")
    assert calculate(target, "=NOW()")[0]["value"] == "#VALUE!"
    # 資源制限は代替値に置換せず、未完了を拒否する。
    monkeypatch.setattr(model, "MAX_OPERATIONS", 10)
    with expected_error(model.FormulaLimit):
        calculate(sheet, '=IFERROR(COUNTIF("aaaaaaaaaa","*a*a*a*b"),0)')


def test_function_clock_and_cycle_are_fixed_at_revision(expected_error):
    """計算時点は変更操作で採番し、読み取り・再計算照合では固定する。"""
    g = Grid(new_table(DOC, "時刻", 4, 4))
    g.write("=NOW()", kind="formula")
    instant = g.sheet["calculation_at"]
    value = g.cell()["result"]
    assert g.sheet["calculation_zone"] == "Asia/Tokyo"
    assert equivalent(g.sheet)
    assert recalculate(g.sheet)[0] == g.sheet
    assert g.sheet["calculation_at"] == instant and g.cell()["result"] == value
    g.select(1, 0)
    g.write("=IFERROR(B2,0)", kind="formula")
    g.select(1, 1)
    g.write("=A2", kind="formula")
    assert g.cell(1, 0)["result"]["value"] == "#CYCLE!"
    assert g.cell(1, 1)["result"]["value"] == "#CYCLE!"
    g.write("=IF(FALSE,A2,5)", kind="formula")
    assert g.cell(1, 0)["result"]["value"] == 5
    assert g.cell(1, 1)["result"]["value"] == 5
    assert equivalent(g.sheet)
