"""回帰検査と実機検査で同じ構成の台帳を使う。"""

from io import BytesIO

from lxml import etree as xml
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Protection
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.workbook.protection import WorkbookProtection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.hyperlink import Hyperlink

from packages.model.src import office_template
from packages.model.src.office_create import workbook
from packages.model.src.office_package import SHEET, X, q
from packages.model.src.office_styles import style_sheet
from packages.model.src.office_workspace import book_analysis, opened
from tests.office_fixtures import edit, export, travel

RECIPE = "元,明細\n追加,補足\n結合,組織,番号\n列,部名,金額\n数値,金額\n抽出,金額,>,0\n集計,部名,金額,合計"


def grouped():
    source = load_workbook(BytesIO(travel()))
    source.active = 2
    data = source["明細"]
    data.column_dimensions.group("G", "I", outline_level=1, hidden=True)
    data.row_dimensions.group(5, 7, outline_level=2, hidden=True)
    source["集計"].sheet_state = "veryHidden"
    return export(source)


def named():
    source = Workbook()
    page = source.active
    page.title = "東京 駅"
    page["A1"] = 5
    page["C1"] = "='東京 駅'!A1+1"
    page["B1"].hyperlink = Hyperlink(ref="B1", location="'東京 駅'!A1")
    other = source.create_sheet("名簿")
    other["A1"] = "='東京 駅'!A1"
    other["B1"] = '="東京 駅!"'
    other["C1"] = f"""="{page["C1"].value[1:]}" """
    other["D1"].hyperlink = Hyperlink(ref="D1", location="'東京 駅'!C1")
    data = opened(export(source), "xlsx")
    book = edit(data, "define", "旅費", "=10", scope="book")
    book = edit(book, "define", "旅費", "='東京 駅'!$A$1", scope="sheet")
    book = edit(book, "cell", "A2", "=旅費", type="formula")
    book = edit(book, "cell", "A2", "=旅費", "名簿", type="formula")
    return book


def with_ruby():
    book = opened(workbook({"本文": [["東京", None, 1]], "別紙": [["非公開"]]}), "xlsx")
    style_sheet(book)
    table = xml.fromstring(
        f"""<sst xmlns="{X}" count="1" uniqueCount="1">
        <si><r><rPr><b/></rPr><t>東</t></r><r><t>京</t></r>
        <rPh sb="0" eb="2"><t>トウキョウ</t></rPh><phoneticPr fontId="0"/></si>
        </sst>""".encode()
    )
    path = "xl/sharedStrings.xml"
    pkg = book.pkg
    pkg.attach(pkg.main, path, table, SHEET + "sharedStrings+xml", "sharedStrings")
    cell = book.ensure_cell(("本文", "A1"))
    cell.remove(cell[0])
    cell.set("t", "s")
    xml.SubElement(cell, q(X, "v")).text = "0"
    book.ensure_cell(("本文", "B1")).set("s", "0")
    book.ensure_cell(("本文", "D1"))
    return pkg.save()


def tables():
    book = opened(
        workbook(
            {
                "集計": [
                    ["番号", "金額", None, "番号", "部名"],
                    ["001", "2700", None, "001", "営業"],
                    ["002", "3000", None, "002", "開発"],
                ],
                "追加": [["番号", "金額"], ["001", "300"], ["002", "-100"]],
            }
        ),
        "xlsx",
    )
    book = edit(book, "newTable", "A1:B3", "明細")
    book = edit(book, "newTable", "D1:E3", "組織")
    return edit(book, "newTable", "A1:B3", "補足", sheet="追加")


def preview(book, target, value="", kind="query"):
    return book_analysis(book, "集計", dict(kind=kind, target=target, value=value, options={}))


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


def formatting():
    base = opened(workbook({"明細": [[1000, 2], [1, 3], [2, 4], [3, 5]]}), "xlsx")
    fmt = '¥#,##0;[Red](¥#,##0);"なし";"注記 "@'
    styled = edit(
        base,
        "format",
        "A1",
        fmt,
        name="游ゴシック",
        b=1,
        diagonal="up",
        border="double",
        textRotation=255,
        wrapText=1,
    )
    styled = edit(styled, "conditional", "A2:A4", "=A2>1", rule="expression", priority=1, color="FF0000", stop=1)
    styled = edit(styled, "conditional", "A2:A4", rule="dataBar", priority=2, color="117733")
    styled = edit(styled, "conditional", "B2:B4", rule="colorScale", color="FF0000", low="0000FF")
    styled = edit(styled, "conditional", "B2:B4", rule="iconSet", priority=2, icons="3Arrows")
    styled = edit(styled, "paste", "C1", "=A1*2\t=B1^2\n=A2*2\t=B2^2", mode="formulas")
    styled = edit(styled, "paste", "E1", source="C1:D2", mode="values", transpose=1)
    return edit(styled, "merge", "G1:H1", action="merge")


def calculations():
    from tests.office_examples import DATA

    book = opened(workbook({"計算": DATA}), "xlsx")
    book = edit(book, "cell", "G1", "=SEQUENCE(A3,2,1,2)", type="formula")
    book = edit(book, "cell", "I1", "=SUM(G1#)", type="formula")
    book = edit(book, "cell", "J1", "=LET(n,10,n+1)", type="formula")
    return edit(book, "cell", "J2", "=LAMBDA(y,y*2)(5)", type="formula")


def secondary(source):
    from tests.office_fixtures import modify

    current = edit(opened(workbook({"台帳": [[12]]}), "xlsx"), "cell", "B1", "=A1*2", type="formula")
    manual = modify(current.pkg.raw, "xl/workbook.xml", b"<calcPr ", b'<calcPr calcMode="manual" ')
    base = opened(*office_template.instantiate(opened(source, "xltx").pkg))
    renamed = edit(named(), "sheet", "東京 駅", "東京'新 駅", action="rename")
    source = tables()
    target = "H1:I5"
    return {
        "manual": edit(opened(manual, "xlsx"), "recalculate", "B1"),
        "grouped": edit(opened(grouped(), "xlsx"), "cell", "C4", 4, type="number"),
        "named": edit(renamed, "sheet", "東京'新 駅", 2, action="move"),
        "rich": edit(opened(with_ruby(), "xlsx"), "cell", "C1", 5, type="number"),
        "rules": formatting(),
        "template": edit(base, "cell", "B1", 4, type="number"),
        "local": edit(source, "query", target, RECIPE, cells=preview(source, target, RECIPE)["cells"]),
        "dynamic": calculations(),
    }
