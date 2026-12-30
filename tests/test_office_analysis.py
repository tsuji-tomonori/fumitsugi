"""シナリオ・感度表の入力復元と、ひな型から派生した版を比較する。"""

import base64
from io import BytesIO

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Protection
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.workbook.protection import WorkbookProtection
from openpyxl.worksheet.datavalidation import DataValidation

from packages.model.src.office_create import workbook
from packages.model.src.office_workspace import book_analysis, opened
from tests.office_fixtures import Client, analysis_book, edit, files, modify, roundtrip


def test_office_470_1_analysis(client, expected_error):
    """数量4で2,000円を求め、標準と増加のシナリオを往復して1変数・2変数の感度表で入力を維持し、無解・計算回数超過なら保存しない。"""
    book = analysis_book()
    assert "scenario" in roundtrip(client, book)["commands"]
    assert book.projection("売上", "A1:A3") == [[500], [3], [1500]]
    assert book.projection("売上", "E2:F3") == [[1500, 2100], [2000, 2800]]
    assert book.projection("売上", "I2:I3") == [[1500], [2000]]
    assert book.projection("売上", "E7:F7") == [[1500, 2100]]
    native = load_workbook(BytesIO(book.pkg.raw)).active
    assert [x.name for x in native.scenarios.scenario] == ["標準", "増加"]
    assert native["E2"].value.dt2D and native["E2"].value.r1 == "A1" and native["E2"].value.r2 == "A2"
    assert native["E7"].value.dtr == "1" and native["I2"].value.dtr == "0"
    book = edit(book, "scenario", "増加", action="restore")
    assert book.projection("売上", "A2:A3") == [[4], [2000]] and book.projection("売上", "F7") == [[2800]]
    book = edit(book, "cell", "A1", 600, type="number")
    assert book.projection("売上", "I3") == [[2400]]
    book = edit(book, "scenario", "増加", action="delete")
    for kind, target, value, opts in (
        ("scenario", "増加", "", {"action": "restore"}),
        ("scenario", "標準", "A2", {"action": "save"}),
        ("scenario", "異常", "A1,A1", {"action": "save"}),
        ("goal", "A3", 1000, {"input": "A2", "limit": "1"}),
        ("goal", "A1", 1000, {"input": "A2"}),
        ("goal", "A3", 1000, {"input": "A3"}),
        ("sensitivity", "A1", "A3", {"row": "A1", "rowValues": "1,2"}),
        ("sensitivity", "A9", "A3", {}),
        ("sensitivity", "A9", "A1", {}),
        ("cell", "E3", 10, {"type": "number"}),
    ):
        with expected_error(ValueError):
            edit(opened(book.pkg.raw, "xlsx"), kind, target, value, **opts)
    book = edit(book, "cell", "A4", "=A2^2", type="formula")
    prior = book.pkg.raw
    with expected_error(ValueError, match="収束"):
        edit(book, "goal", "A4", -1, input="A2")
    assert book.pkg.raw == prior and book.projection("売上", "A4") == [[16]]
    with expected_error(ValueError, match="危険"):
        opened(modify(prior, "xl/worksheets/sheet1.xml", b"A2^2", b"SOLVERSOLVE()"), "xlsx")


def test_office_470_2_formula_diagnostics(client, expected_error):
    """シートをまたいで数式表示、段階評価、参照元・先とウォッチを切り替え、循環・エラーを検出して解決するまで前の保存値を保つ。"""
    book = analysis_book()
    assert "diagnose" in roundtrip(client, book)["commands"]

    def check(model, sheet, target):
        return book_analysis(model, sheet, {"kind": "diagnose", "target": target})["source"]

    text = check(book, "売上", "A3")
    assert all(
        s in text
        for s in ("売上!A1", "売上!A2", "確認!A1", "=A1*A2", "* → 1500", "ウォッチ　確認!A1　1600", "標準")
    )
    assert "+ → 1600" in check(book, "確認", "A1")
    book = edit(book, "watch", "A1", sheet="確認", action="delete")
    assert "ウォッチ　確認" not in check(book, "売上", "A3")
    with expected_error(ValueError, match="ウォッチ"):
        edit(book, "watch", "A3", action="add")
    bad = opened(workbook({"表": [[10, 20]]}), "xlsx")
    bad = edit(bad, "cell", "C1", "=A1+B1", type="formula")
    for expression, expected in ((b"C1", "循環"), (b"A1/0", "#DIV/0!")):
        raw = modify(bad.pkg.raw, "xl/worksheets/sheet1.xml", b"A1+B1", expression)
        problem = opened(raw, "xlsx")
        assert expected in check(problem, "表", "C1")
        assert problem.values["表", "C1"] == ("number", 30)
        with expected_error(ValueError, match="完了"):
            edit(problem, "recalculate", "-")
        assert problem.pkg.raw == raw
    variant = modify(book.pkg.raw, "xl/worksheets/sheet1.xml", b'r1="A1"', b'r1="A3"')
    broken = opened(variant, "xlsx")
    with expected_error(ValueError, match="データテーブル"):
        edit(broken, "recalculate", "-")
    assert broken.pkg.raw == variant


def template():
    w = Workbook()
    s = w.active
    s.title = "旅費"
    s.append([500, 3, "=A1*B1"])
    w.defined_names.add(DefinedName("数量", attr_text="'旅費'!$B$1"))
    s.print_area = "A1:C1"
    s.page_setup.orientation = "landscape"
    validation = DataValidation(type="whole", operator="greaterThan", formula1="0")
    validation.add("B1")
    s.add_data_validation(validation)
    s["B1"].protection = Protection(locked=False)
    s.protection.sheet = True
    w.security = WorkbookProtection(lockStructure=True)
    w.template = True
    buffer = BytesIO()
    w.save(buffer)
    return buffer.getvalue()


def test_office_470_3_template(client):
    """同じxltxから2文書に独立したブックを作り、名前・入力規則・保護・式・印刷設定と原本の不変性を照合する。"""
    raw = template()
    c, d = Client(client), Client(client)
    for session in (c, d):
        session.load(raw, "xltx")
        assert session.run("editable")["file"]["name"].endswith(".xlsx")
        copy = base64.b64decode(session.run("editable")["file"]["data"])
        assert all(files(copy)[k] == v for k, v in files(raw).items() if k != "[Content_Types].xml")
    c.cell("B1", 4, "旅費")
    c.change("cell", "A1", 99, "旅費", 422, options={"type": "number"})
    for flow, n in ((c, 4), (d, 3)):
        current = base64.b64decode(flow.run("editable")["file"]["data"])
        result = load_workbook(BytesIO(current))
        assert not result.template and result.security.lockStructure
        assert result.defined_names["数量"].attr_text == "'旅費'!$B$1"
        tab = result.active
        assert tab["B1"].value == n and tab["C1"].value == "=A1*B1" and not tab["B1"].protection.locked
        assert tab.page_setup.orientation == "landscape" and "$A$1:$C$1" in tab.print_area
        assert tab.protection.sheet and tab.data_validations.count == 1
        assert base64.b64decode(flow.run("original")["file"]["data"]) == raw
