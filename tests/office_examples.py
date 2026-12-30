"""Excelの実測と文継で共用する固定入力、式、独立した期待値。"""

from math import isclose

from packages.model.src.office_book import as_value
from packages.model.src.office_create import workbook
from packages.model.src.office_formula import scalar
from packages.model.src.office_workspace import opened
from packages.model.src.spreadsheet_formula import FormulaProblem

DATA = [[1, 10, "営業", "00123", -100], [2, 20, "開発", True, 60], [3, 30, "営業", None, 60]]
OPERATORS = {
    "2^3^2": 64,
    "-2^2": 4,
    "-(2^2)": -4,
    "2^-2": 0.25,
    "2^3%": 1.0210121257071934,
    "12%*200": 24,
    "A4+1": 1,
    "A4=0": True,
    'A4=""': True,
    '""=0': False,
    '""+1': "#VALUE!",
    '"2"+3': 5,
    "TRUE+5": 6,
    "FALSE+1": 1,
    '"A"="a"': True,
    '1<"1"': True,
    "1=TRUE": False,
    "D2+1": 2,
    'D1&"-a"': "00123-a",
    "D1+1": 124,
    "D3=FALSE": True,
    '"a"<>""': True,
    "A1<=B1": True,
    "A2>=B1": False,
    "2>1": True,
    "2^-1": 0.5,
    "1/0": "#DIV/0!",
    "0^0": "#NUM!",
    "(-1)^0.5": "#NUM!",
    "1+#REF!": "#REF!",
    "#N/A+1": "#N/A",
    "1/0+2": "#DIV/0!",
    "100000000000000+1": 100000000000001,
    "ROUND(2.675,2)": 2.68,
    "ROUND(-2.5,0)": -3,
    'SUM("2",TRUE,4)': 7,
    "SUM(D1:D3)": 0,
    'COUNT("1",TRUE)': 2,
    "MIN(A4:A5)": 0,
    "MAX(A4:A5)": 0,
}
FUNCTIONS = {
    "SUM(A1:A3)": 6,
    "AVERAGE(B1:B3)": 20,
    "MIN(B1:B3)": 10,
    "MAX(B1:B3)": 30,
    "COUNT(D1:D3)": 0,
    "COUNTA(D1:D3)": 2,
    "COUNTBLANK(D1:D3)": 1,
    "ROUND(3.14,1)": 3.1,
    "ROUNDUP(-3.11,1)": -3.2,
    "ROUNDDOWN(-4.99,1)": -4.9,
    "ABS(-5)": 5,
    "SUBTOTAL(9,A1:A3)": 6,
    "IF(A1>0,10,1/0)": 10,
    "IF(FALSE,10)": False,
    'IFS(A1<0,"負",A1>0,"正")': "正",
    'IFERROR(1/0,"代替")': "代替",
    "AND(TRUE,FALSE)": False,
    "OR(FALSE,TRUE)": True,
    "NOT(FALSE)": True,
    'SUMIF(C1:C3,"営業",B1:B3)': 40,
    'SUMIFS(B1:B3,A1:A3,">1",C1:C3,"営業")': 30,
    'COUNTIF(C1:C3,"営*")': 2,
    'COUNTIFS(C1:C3,"営業",B1:B3,">20")': 1,
    'AVERAGEIF(C1:C3,"営業",B1:B3)': 20,
    'AVERAGEIFS(B1:B3,C1:C3,"営業")': 20,
    'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)': 30,
    'XLOOKUP("無",C1:C3,B1:B3,99)': 99,
    "VLOOKUP(2,A1:B3,2,FALSE)": 20,
    "VLOOKUP(2.1,A1:B3,2)": 20,
    "INDEX(A1:B3,2,2)": 20,
    "MATCH(2.5,A1:A3)": 2,
    "MATCH(2,A1:A3,0)": 2,
    'LEFT("申請")': "申",
    'RIGHT("規程")': "程",
    'MID("営業日",2,2)': "業日",
    'LEN("営業日")': 3,
    'TRIM("  A  B  ")': "A B",
    'CONCAT(C1,"部")': "営業部",
    'TEXT(1245,"#,##0")': "1,245",
    "DATE(1900,3,1)": 61,
    "YEAR(59)": 1900,
    "MONTH(60)": 2,
    "DAY(60)": 29,
    "SUMPRODUCT(A1:A3,B1:B3)": 140,
    'MAXIFS(B1:B3,C1:C3,"営業")': 30,
    'MINIFS(B1:B3,C1:C3,"営業")': 10,
    'XMATCH("営業",C1:C3,0,-1)': 3,
    "IFNA(#N/A,1)": 1,
    'TEXTJOIN("・",TRUE,C1:C3)': "営業・開発・営業",
    'TEXTSPLIT("営業,開発",",")': "営業",
    'TEXTBEFORE("出張:東京",":")': "出張",
    'TEXTAFTER("出張:東京",":")': "東京",
    'SUBSTITUTE("営業日","営業","休")': "休日",
    'FIND("日","営業日")': 3,
    "EOMONTH(DATE(2024,1,1),1)": 45351,
    "WORKDAY(DATE(2024,1,5),1)": 45299,
    "NETWORKDAYS(DATE(2024,1,1),DATE(2024,1,7))": 5,
    "MEDIAN(B1:B3)": 20,
    "STDEV.S(B1:B3)": 10,
    "PMT(0,10,5000)": -500,
    "NPV(0.1,110,121)": 200,
    "IRR(E1:E3)": 0.1306623862918075,
}
CASES = OPERATORS | FUNCTIONS


def evaluate(calc, formula):
    try:
        result = scalar(calc.compute(formula))
    except FormulaProblem as exc:
        return exc.code
    return float(result[1]) if result[0] == "number" else result[1] if result[0] == "boolean" else as_value(result)


def equivalent(actual, expected):
    if isinstance(expected, (int, float)) and not isinstance(expected, bool):
        return type(actual) in (float, int) and isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12)
    return type(expected) is type(actual) and actual == expected


def calculator():
    return opened(workbook({"計算": DATA}), "xlsx").calc
