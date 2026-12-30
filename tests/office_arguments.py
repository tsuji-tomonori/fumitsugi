"""Excelで通常・境界・エラーを区別して照合する引数の組合せ。"""

from packages.model.src.office_book import as_value
from packages.model.src.office_create import workbook
from packages.model.src.office_workspace import opened
from tests import office_argument_variants as variants
from tests import office_desktop as native
from tests.office_examples import DATA, equivalent
from tests.office_oracle import fingerprint

EDGE = {
    "SUM": ("SUM(A4:A8)", "SUM(1/0,1)"),
    "AVERAGE": ("AVERAGE(D1:D3,2)", "AVERAGE(A4:A5)"),
    "MIN": ("MIN(0,A1:A3)", "MIN(1/0)"),
    "MAX": ("MAX(-3,-5)", 'MAX("非数")'),
    "COUNT": ("COUNT(D3,0,FALSE)", "COUNT(1/0)"),
    "COUNTA": ('COUNTA("",0,D3)', "COUNTA(1/0)"),
    "COUNTBLANK": ("COUNTBLANK(A4:A6)", "COUNTBLANK(D1:D3)+1/0"),
    "ROUND": ("ROUND(15,-1)", 'ROUND("無",0)'),
    "ROUNDUP": ("ROUNDUP(-0.01,0)", 'ROUNDUP(1,"無")'),
    "ROUNDDOWN": ("ROUNDDOWN(-15,-1)", "ROUNDDOWN(1/0,0)"),
    "ABS": ("ABS(A4)", 'ABS("無")'),
    "SUBTOTAL": ("SUBTOTAL(109,A1:A3)", "SUBTOTAL(12,A1:A3)"),
    "IF": ("IF(FALSE,1,)", "IF(1/0,2,3)"),
    "IFS": ('IFS(A1=1,"正",TRUE,1/0)', "IFS(FALSE,3)"),
    "IFERROR": ("IFERROR(3,1/0)", "IFERROR(1/0,2/0)"),
    "AND": ("AND(1,0)", "AND(FALSE,1/0)"),
    "OR": ("OR(0,1)", "OR(TRUE,1/0)"),
    "NOT": ("NOT(A4)", 'NOT("無")'),
    "SUMIF": ('SUMIF(A1:A3,"<3")', "SUMIF(A1:A3,1/0)"),
    "SUMIFS": ('SUMIFS(B1:B3,C1:C3,"<>営*")', "SUMIFS(B1:B3,A1:A2,1)"),
    "COUNTIF": ('COUNTIF(C1:C3,"?業")', "COUNTIF(C1:C3,1/0)"),
    "COUNTIFS": ('COUNTIFS(A1:A3,">=3")', 'COUNTIFS(A1:A2,1,C1:C3,"営業")'),
    "AVERAGEIF": ('AVERAGEIF(A1:A3,">1")', 'AVERAGEIF(A1:A3,">8")'),
    "AVERAGEIFS": ('AVERAGEIFS(B1:B3,A1:A3,">=1")', 'AVERAGEIFS(B1:B3,A1:A3,">8")'),
    "XLOOKUP": ('XLOOKUP("営*",C1:C3,B1:B3,,2,-1)', "XLOOKUP(8,A1:A3,B1:B3)"),
    "VLOOKUP": ("VLOOKUP(3,A1:B3,2)", "VLOOKUP(4,A1:B3,2,0)"),
    "INDEX": ("INDEX(A1:A3,3)", "INDEX(A1:B3,4,2)"),
    "MATCH": ("MATCH(2.5,{3;2;1},-1)", "MATCH(5,A1:A3,0)"),
    "LEFT": ('LEFT("旅費",0)', 'LEFT("旅費",-1)'),
    "RIGHT": ('RIGHT("旅費",4)', 'RIGHT("旅費",-1)'),
    "MID": ('MID("旅費",3,2)', 'MID("旅費",0,1)'),
    "LEN": ('LEN("")', "LEN(1/0)"),
    "TRIM": ('TRIM("　表　")', "TRIM(1/0)"),
    "CONCAT": ("CONCAT(C1:C3)", 'CONCAT("値",1/0)'),
    "TEXT": ('TEXT(0,"0.00")', 'TEXT(1/0,"0")'),
    "DATE": ("DATE(1900,2,29)", "DATE(-1,1,1)"),
    "YEAR": ("YEAR(0)", "YEAR(-1)"),
    "MONTH": ("MONTH(0)", "MONTH(-1)"),
    "DAY": ("DAY(0)", "DAY(-1)"),
    "SUMPRODUCT": ("SUMPRODUCT(D1:D3,A1:A3)", "SUMPRODUCT(A1:A3,B1:B2)"),
    "MAXIFS": ("MAXIFS(B1:B3,A1:A3,0)", "MAXIFS(B1:B3,A1:A2,1)"),
    "MINIFS": ("MINIFS(B1:B3,A1:A3,0)", "MINIFS(B1:B3,A1:A2,1)"),
    "XMATCH": ("XMATCH(1,{3;2;1},0,-2)", 'XMATCH("無",C1:C3)'),
    "IFNA": ("IFNA(MATCH(8,A1:A3,0),0)", "IFNA(1/0,0)"),
    "TEXTJOIN": ('TEXTJOIN(":",FALSE,C1,"",C2)', 'TEXTJOIN("",TRUE,"値",1/0)'),
    "TEXTSPLIT": ('TEXTSPLIT("a",",")', 'TEXTSPLIT(1/0,",")'),
    "TEXTBEFORE": ('TEXTBEFORE("a:b:c",":",-1)', 'TEXTBEFORE("a","x")'),
    "TEXTAFTER": ('TEXTAFTER("a:b:c",":",-1)', 'TEXTAFTER("a","x")'),
    "SUBSTITUTE": ('SUBSTITUTE("a:a:a",":","-",2)', 'SUBSTITUTE("a","a","b",0)'),
    "FIND": ('FIND("","経費",3)', 'FIND("費","経費",3)'),
    "EOMONTH": ("EOMONTH(1,1)", "EOMONTH(1,-1)"),
    "WORKDAY": ("WORKDAY(DATE(2024,1,5),1,DATE(2024,1,8))", "WORKDAY(1,-3)"),
    "NETWORKDAYS": ("NETWORKDAYS(DATE(2024,1,7),DATE(2024,1,1),DATE(2024,1,3))", "NETWORKDAYS(-1,1)"),
    "MEDIAN": ("MEDIAN(1,2)", 'MEDIAN("無")'),
    "STDEV.S": ("STDEV.S(1,1)", "STDEV.S(1)"),
    "PMT": ("PMT(-0.01,12,1000,100,1)", "PMT(0,0,10)"),
    "NPV": ("NPV(-0.1,100,200)", "NPV(-1,10)"),
    "IRR": ("IRR({-100,40,40},-0.2)", "IRR(B1:B3)"),
}


DATES = [
    "DATE(0,1,0)",
    "DATE(1900,1,0)",
    "DATE(1900,1,-1)",
    "DATE(1899,12,31)",
    "DATE(1900,3,0)",
    "DATE(9999,12,32)",
    "DATE(1900,0,31)",
    "DATE(1900,0,32)",
    "DATE(1900,1,60)",
    "DATE(1900,2,29)",
    "DATE(1900,3,-1)",
    "DATE(1900,-1,62)",
    "DATE(10000,1,1)",
    "YEAR(2958465)",
    "YEAR(2958466)",
    "YEAR(-0.1)",
    "MONTH(0.9)",
    "DAY(0.5)",
    "EOMONTH(0,0)",
    "EOMONTH(0,1)",
    "EOMONTH(60,0)",
    "EOMONTH(59,0)",
    "EOMONTH(61,-1)",
    "EOMONTH(-1,1)",
    "EOMONTH(1,0)",
    "EOMONTH(1,2)",
    "WORKDAY(0,0)",
    "WORKDAY(0,1)",
    "WORKDAY(1,1)",
    "WORKDAY(2,1)",
    "WORKDAY(58,1)",
    "WORKDAY(59,1)",
    "WORKDAY(60,1)",
    "WORKDAY(1,-1)",
    "WORKDAY(5,-4)",
    "WORKDAY(-1,6)",
    "WORKDAY(1,1,-1)",
    "NETWORKDAYS(1,7)",
    "NETWORKDAYS(0,1)",
    "NETWORKDAYS(1,1)",
    "NETWORKDAYS(59,60)",
    "NETWORKDAYS(60,60)",
    "NETWORKDAYS(61,61)",
    "NETWORKDAYS(1,4,-1)",
    "DATE(1904,1,1)",
    "DATE(1904,1,0)",
    "DATE(1904,2,29)",
    "DATE(1900,3,1)",
    "DATE(1904,0,35)",
    "DATE(2023,14,29)",
    "DATE(1904.52,1.9,1.1)",
    "YEAR(0)",
    "MONTH(0)",
    "DAY(0)",
    "YEAR(-1)",
    "YEAR(59)",
    "MONTH(60)",
    "DAY(61)",
    "EOMONTH(0,-1)",
    "EOMONTH(1,1)",
    "EOMONTH(1,-1)",
    "EOMONTH(31.5,0.9)",
    "WORKDAY(0,-1)",
    "WORKDAY(1.7,1.6)",
    "WORKDAY(59,-1)",
    "NETWORKDAYS(0,0)",
    "NETWORKDAYS(0,2)",
    "NETWORKDAYS(1,-1)",
    "NETWORKDAYS(0,5,0)",
    "NETWORKDAYS(60,0)",
    "NETWORKDAYS(1,7,7)",
    "WORKDAY(2958465,1)",
    "NETWORKDAYS(1,0)",
    "DATE(1904,0,1)",
    "DATE(1903,13,1)",
    "DATE(1903,12,70)",
    "DATE(-0.5,1,1)",
    "EOMONTH(1,-2)",
    "EOMONTH(1,-48)",
    "EOMONTH(1,-49)",
    "EOMONTH(-1,3)",
    "EOMONTH(-0.5,1)",
    "YEAR(-0.5)",
    "DAY(2958465.9)",
    "WORKDAY(59,0)",
    "WORKDAY(3.9,0.8)",
    "WORKDAY(1,-0.5)",
    "NETWORKDAYS(0.5,3.5)",
    "WORKDAY(1,2,{2;3})",
    "WORKDAY(1,5,0)",
]
RANGES = [
    "PMT(.02,0,10)",
    "PMT(0,0,0)",
    "PMT(0,0,100,10)",
    "PMT(0,-1,10)",
    "MEDIAN(A4:A5)",
    "MEDIAN(D1)",
    'MEDIAN("1","2")',
    "STDEV.S(TRUE,FALSE)",
    "COUNTIF(A1:A3,#N/A)",
    "SUMIFS(A1:A3,B1:B3,1/0)",
    "AVERAGEIF(A1:A3,1/0)",
    "AVERAGEIFS(A1:A3,B1:B3,1/0)",
    "COUNTIFS(A1:A3,1/0)",
    "MAXIFS(A1:A3,B1:B3,1/0)",
    "MINIFS(A1:A3,B1:B3,1/0)",
    "INDEX(A1:B3,0,2)",
    "INDEX(A1:B3,-1,2)",
    "INDEX(A1:B3,1,3)",
    "VLOOKUP(2,A1:B3,3,0)",
    "VLOOKUP(1,A1:B3,-1)",
    "IF(TRUE,,3)",
    "IF(FALSE,2,A4)",
    "COUNT(1/0,2)",
    "COUNTA(D1:D3,1/0)",
    'COUNTA(0,FALSE,"",D3,1/0)',
    'AVERAGE("1",TRUE)',
    'COUNTA("無")',
    "COUNTA(,1)",
    "SUMPRODUCT({1,2},{2,3})",
    "COUNT(E10:E13)",
    "COUNTA(E10:E13)",
    "COUNTBLANK(E10:E13)",
    'COUNTIF(E10:E13,"#DIV/0!")',
    "COUNTIF(E10:E13,#N/A)",
    "COUNTIF(E10:E13,1/0)",
    'COUNTIF(E10:E13,">=0")',
    "SUMIF(E10:E13,1/0,B1:B4)",
    "SUMIF(E10:E13,#N/A,B1:B4)",
    "SUMIF(A1:A3,3,E10:E12)",
    "SUMIF(A1:A3,1,E10:E12)",
    "SUMIFS(E10:E12,A1:A3,1)",
    "AVERAGEIF(E10:E13,1/0,B1:B4)",
    "COUNTA(E10:E11,1/0,C1)",
    "IFERROR(SUM(E10:E13),0)",
    "SUM(E10:E13)",
    "INDEX(E10:E13,3)",
    "INDEX(E10:E13,1)",
    "INDEX(A1:B3,1,2.5)",
    "VLOOKUP(1,A1:B3,2.5,FALSE)",
    "COUNT(,1)",
    "IF(FALSE,,)",
    "IF(TRUE,A4)",
    'AVERAGEIF(A1:A3,"<0")',
    'STDEV.S("a")',
    "MIN(1/0,TRUE)",
    'MEDIAN(A4,"5")',
    'MEDIAN("5","无")',
    "MEDIAN(D2,5)",
    "STDEV.S(D2,3)",
    "COUNT(,D3,FALSE)",
]
DYNAMIC = [
    "FILTER(A1:A3,A1:A3>1)",
    'FILTER(A1:A3,A1:A3>8,"対象外")',
    "FILTER(A1:A3,A1:A2>0)",
    "SORT(A1:A3,1,-1)",
    "SORT(A1:A3)",
    "SORT(A1:A3,1,0)",
    "SORTBY(A1:A3,B1:B3,-1)",
    "SORTBY(A1:A3,B1:B3)",
    "SORTBY(A1:A3,B1:B2,1)",
    "UNIQUE(C1:C3)",
    "UNIQUE(C1:C3,FALSE,TRUE)",
    "UNIQUE(1/0)",
    "SEQUENCE(3,2,1,2)",
    "SEQUENCE(1)",
    "SEQUENCE(-1)",
    "LET(x,2,x*3)",
    "LET(x,0,x+1)",
    "LET(x,1,x/0)",
    "LAMBDA(x,x*2)(3)",
    "LAMBDA(x,x)(0)",
    "LAMBDA(x,1/x)(0)",
]


DATES = list(dict.fromkeys(DATES + variants.DATES))
INPUTS = list(
    dict.fromkeys(
        [value for pair in EDGE.values() for value in pair] + RANGES + DATES + DYNAMIC + variants.ADDITIONAL
    )
)
ERROR_CELLS = {"E10": "1/0", "E11": "#N/A", "E12": "5"}


def fixture():
    model = opened(workbook({"計算": DATA}), "xlsx")
    for ref, value in ERROR_CELLS.items():
        model.put(("計算", ref), "=" + value, "formula")
    for i, formula in enumerate(INPUTS):
        model.put(("計算", f"F{4 * i + 1}"), "=" + formula, "formula")
    return model.pkg.save()


def expected(since1904, raw=None):
    book = opened(raw if raw is not None else fixture(), "xlsx")
    book.calc.since1904 = since1904
    book.evaluate(explicit=True)
    results = []
    for i in range(len(INPUTS)):
        item = book.calc.cache[("計算", f"F{4 * i + 1}")]
        if item[0] == "number":
            results.append(float(item[1]))
        elif item[0] == "boolean":
            results.append(item[1])
        else:
            results.append(as_value(item))
    return results


def ac(formula):
    if formula in DYNAMIC:
        return (463, 3) if formula.startswith(("LET(", "LAMBDA(")) else (463, 2)
    return (462, 2) if formula in DATES else (463, 1)


def results(desktop):
    for issue, number, description in [
        (462, 2, "日付の下限・上限・休日と月末"),
        (463, 1, "引数の省略・境界値・範囲内のエラー"),
        (463, 2, "動的配列の起点の結果とエラー"),
        (463, 3, "LET・LAMBDAと引数のエラー"),
    ]:
        for mode in ("1900", "1904"):
            positions = [i for i, f in enumerate(INPUTS) if ac(f) == (issue, number)]
            values = desktop["serial" + mode]
            differences = [i + 1 for i in positions if not equivalent(values[i], desktop["app" + mode][i])]
            passed = len(positions) - len(differences)
            yield dict(
                issue=issue,
                ac=number,
                name=f"{description}（{mode}年方式） {passed}/{len(positions)}式が一致",
                format="xlsx",
                success=not differences,
                tests=len(positions),
                mismatches=differences,
                system=mode,
            )


def arguments(folder):
    path = folder / "arguments.xlsx"
    raw = fixture()
    path.write_bytes(raw)
    p = native.desktop(folder, "office_functions.ps1", ["Test-Arguments", ""], [path.name], [])
    assert len(p["serial1900"]) == len(p["serial1904"]) == len(INPUTS)
    p.update(app1900=expected(False, raw), app1904=expected(True, raw))
    sdk = native.desktop(folder, "office_validate.ps1", [], [path.name], [])
    return dict(
        desktop=p,
        expressions=INPUTS,
        checks=list(results(p)),
        sdk=sdk,
        files={path.name: fingerprint(path.read_bytes())},
    )
