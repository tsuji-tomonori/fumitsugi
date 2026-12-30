"""書式、条件、入力とロックを別ライブラリで確かめる。"""

from io import BytesIO

from lxml import etree as xml
from openpyxl import load_workbook
from openpyxl.styles import Protection
from openpyxl.workbook.protection import WorkbookProtection

from packages.model.src.office_book import display
from packages.model.src.office_create import workbook
from packages.model.src.office_functions import number, string
from packages.model.src.office_styles import rgb
from packages.model.src.office_workspace import opened
from tests.office_fixtures import edit, export, modify, roundtrip, travel


def read(model, area="A1"):
    return model.view(next(iter(model.sheets)), area)["rows"]


def test_office_464_1_number_and_cell_styles(client, expected_error):
    """正負・ゼロ・文字の書式、通貨、和暦、分数、指数、テーマ色と濃淡、基準書式、斜線、結合、縦書き・折返し・縮小を選択範囲で変更できる。"""
    base = opened(workbook({"明細": [[1000, -1000, 0, "金額"], [11]]}), "xlsx")
    fmt = '¥#,##0;[Red](¥#,##0);"なし";"注記 "@'
    styled = edit(
        base,
        "format",
        "A1:D1",
        fmt,
        name="游ゴシック",
        sz=11,
        b=1,
        i=1,
        color="003355",
        fill="DDEEFF",
        border="double",
        line="107D74",
        diagonal="up",
        textRotation=255,
        horizontal="center",
        wrapText=1,
        shrinkToFit=1,
        base=0,
        hidden=1,
        locked=0,
    )
    assert "format" in roundtrip(client, styled)["commands"]
    native = load_workbook(BytesIO(styled.pkg.raw)).active
    assert native["A1"].font.name == "游ゴシック" and native["A1"].font.b and native["A1"].font.i
    fonts = styled.pkg.trees["xl/styles.xml"].find("{*}fonts")
    assert [xml.QName(n).localname for n in fonts[1]] == ["b", "i", "sz", "color", "name"]
    assert native["B1"].font.color.rgb == "FF003355"
    assert native["C1"].number_format == fmt and native["A2"].number_format == "General"
    assert native["D1"].alignment.textRotation == 255 and native["A1"].alignment.wrapText
    assert native["D1"].alignment.shrinkToFit and native["D1"].alignment.horizontal == "center"
    assert native["A1"].border.diagonalUp and native["A1"].border.bottom.style == "double"
    assert native["A1"].protection.hidden and not native["A1"].protection.locked
    visible = read(styled, "A1:D1")[0]
    assert [cell["text"] for cell in visible] == ["¥1,000", "(¥1,000)", "なし", "注記 金額"]
    assert visible[1]["style"]["color"] == "#FF0000"
    assert visible[0]["style"] == dict(
        color="#003355", fill="#DDEEFF", b=True, i=True, wrap=True, shrink=True, vertical=True, diagonal="up"
    )
    themed = edit(
        opened(travel(), "xlsx"),
        "format",
        "C2:D2",
        "#,##0",
        fill="theme4",
        color="theme1",
        tint=".25",
        diagonal="down",
    )
    cells = read(themed, "C2:D2")[0]
    assert all(c["style"]["diagonal"] == "down" and len(c["style"]["fill"]) == 7 for c in cells)
    native = load_workbook(BytesIO(themed.pkg.raw)).active
    assert native["D2"].fill.fgColor.tint == 0.25 and native["D2"].fill.fgColor.theme == 4
    assert native["D2"].style_id == native["C2"].style_id
    assert native["D3"].fill.fgColor.type == "rgb"
    assert rgb(styled, xml.fromstring(b'<color theme="1"/>')) == ""
    assert rgb(styled, xml.fromstring(b'<color rgb="x"/>')) == ""
    assert rgb(styled, xml.fromstring(b'<color indexed="1"/>')) == ""
    formatted = edit(styled, "format", "A1:B1", "General", diagonal="none", textRotation=90, wrapText=0, b=0)
    assert read(formatted)[0][0]["text"] == "1000"
    assert display(number("1.25"), "# ?/?", False) == "1 1/4"
    assert display(number(2), "# ?/?", False) == "2"
    assert display(number(1200), "0.00E+00", False) == "1.20E+03"
    assert display(number("0.125"), "0.0%", False) == "12.5%"
    assert display(number(43586), "ggge年m月d日", False) == "令和1年5月1日"
    assert display(string("x"), "0;0;0;@", False) == "x"
    assert display(number(0), "0;0;;", False) == ""
    assert display(number(1234), "0." + "0" * 35, False) == "1234"
    assert display(number(30000000), "yyyy-mm-dd", False) == "####"
    merged = edit(formatted, "merge", "A2:B3", action="merge")
    assert "A2:B3" in load_workbook(BytesIO(merged.pkg.raw)).active.merged_cells
    with expected_error(ValueError, match="左上"):
        edit(merged, "cell", "B3", 3, type="number")
    with expected_error(ValueError, match="重なり"):
        edit(merged, "merge", "B3:C3", action="merge")
    merged = edit(merged, "merge", "D2:D5", action="merge")
    merged = edit(merged, "merge", "A2:B3", action="split")
    unmerged = edit(merged, "merge", "D2:D5", action="split")
    assert not load_workbook(BytesIO(unmerged.pkg.raw)).active.merged_cells.ranges
    for area, op, reason in (("A1", "merge", "複数"), ("A1:D1", "merge", "失う"), ("A8:C9", "split", "解除")):
        with expected_error(ValueError, match=reason):
            edit(opened(unmerged.pkg.raw, "xlsx"), "merge", area, action=op)
    for pattern, options, why in (
        ("0;0;0;0;0", {}, "4区分"),
        ("0", {"fill": "red"}, "RGB"),
        ("0", {"color": "theme9", "tint": "-2"}, "数値"),
        ("0", {"sz": "invalid"}, "数値"),
        ("0", {"diagonal": "other"}, "候補"),
    ):
        with expected_error(ValueError, match=why):
            edit(opened(unmerged.pkg.raw, "xlsx"), "format", "C2", pattern, **options)


def test_office_464_2_validation_and_conditions(client, expected_error):
    """入力時の案内、拒否・警告を編集し、範囲や名前を使う規則と、相対式・重複・上位・色尺度・バー・アイコンの優先順位と停止条件を再現できる。"""
    base = opened(travel(), "xlsx")
    for n in (0, 100, 1.5, "数"):
        with expected_error(ValueError, match="数量の範囲"):
            edit(opened(base.pkg.raw, "xlsx"), "cell", "C4", n, type="text" if n == "数" else "number")
    for n in (1, 99):
        book = edit(opened(base.pkg.raw, "xlsx"), "cell", "C4", n, type="number")
        assert book.projection("明細", "E4") == [[500 * n]]
    assert read(book, "E4")[0][0]["style"]["fill"] == "#FFFF00"
    book = edit(
        book,
        "validation",
        "C2:C4",
        1,
        rule="whole",
        second=99,
        blank=1,
        level="warning",
        prompt="整数を指定",
        promptTitle="数量",
        error="上限超過",
        errorTitle="再確認",
    )
    assert "validation" in roundtrip(client, book)["commands"]
    native = load_workbook(BytesIO(book.pkg.raw)).active.data_validations.dataValidation[0]
    assert native.errorStyle == "warning" and native.formula1 == "1" and native.formula2 == "99"
    assert native.showInputMessage and native.promptTitle == "数量" and native.allowBlank
    assert read(book, "C2")[0][0]["style"]["prompt"] == "整数を指定"
    with expected_error(ValueError, match="警告"):
        edit(opened(book.pkg.raw, "xlsx"), "cell", "C2", 100, type="number")
    book = edit(book, "cell", "C2", 100, type="number", warning="yes")
    assert book.projection("明細", "C2") == [[100]]
    book = edit(book, "cell", "C2", type="blank")
    with expected_error(ValueError, match="重なり"):
        edit(book, "validation", "C1:C3", 1, rule="whole", second=100)
    book = edit(book, "validation", "C2:C4", rule="remove")
    assert not load_workbook(BytesIO(book.pkg.raw)).active.data_validations.dataValidation
    book = opened(workbook({"規則": [[1, 5, "東京"], [2, 6, "大阪"], [2, 7, "名古屋"]]}), "xlsx")
    book = edit(book, "define", "駅", "=$C$1:$C$3", scope="book")
    rules = (
        ("D1", "list", "=駅", {}, "大阪", "札幌", "text"),
        ("E1", "list", "自宅,出張先", {}, "自宅", "社内", "text"),
        ("F1", "date", "DATE(2024,1,1)", dict(operator="greaterThanOrEqual"), 46000, 50, "number"),
        ("G1", "decimal", "1", dict(operator="notBetween", second=5), 0.5, 2, "number"),
        ("H1", "time", "1", dict(operator="lessThan"), 0.25, 2, "number"),
        ("I1", "textLength", "3", dict(operator="lessThanOrEqual"), "東京", "東京都内", "text"),
        ("J1:J3", "custom", "=J1>A1", {}, 3, 2, "number"),
    )
    for area, rule, expr, opts, allowed, denied, kind in rules:
        book = edit(book, "validation", area, expr, rule=rule, **opts)
        ref = area.split(":")[-1]
        with expected_error(ValueError, match="入力規則"):
            edit(opened(book.pkg.raw, "xlsx"), "cell", ref, denied, type=kind)
        book = edit(book, "cell", ref, allowed, type=kind)
        assert str(book.projection("規則", ref)[0][0]) == str(allowed)
    assert read(book, "E1")[0][0]["style"]["suggestions"] == ["自宅", "出張先"]
    book = edit(book, "conditional", "A1:A3", "=A1>1", rule="expression", priority=1, color="FF0000", stop=1)
    book = edit(
        book, "conditional", "A1:A3", 1, rule="cellIs", operator="between", second=2, priority=2, color="0000FF"
    )
    book = edit(book, "conditional", "A1:A3", rule="dataBar", priority=3, color="117733")
    data = read(book, "A1:A3")
    assert data[0][0]["style"]["fill"] == "#0000FF" and data[0][0]["style"]["bar"] == 0
    assert data[1][0]["style"] == {"fill": "#FF0000"}
    assert [
        r.priority
        for block in load_workbook(BytesIO(book.pkg.raw)).active.conditional_formatting
        for r in block.rules
    ] == [1, 2, 3]
    book = edit(book, "conditional", "A1:A3", rule="remove", priority=1)
    assert read(book, "A2")[0][0]["style"]["bar"] == 100
    book = edit(book, "conditional", "B1:B3", rule="colorScale", color="FF0000", low="0000FF")
    book = edit(book, "conditional", "B1:B3", rule="iconSet", priority=2, icons="3Arrows")
    data = read(book, "B1:B3")
    assert [row[0]["style"]["fill"] for row in data] == ["#0000FF", "#800080", "#FF0000"]
    assert [row[0]["style"]["icon"] for row in data] == list("▼◆▲")
    for rule, matches in (
        ("duplicateValues", [False, True, True]),
        ("uniqueValues", [True, False, False]),
        ("top10", [False, True, True]),
    ):
        single = edit(
            opened(workbook({"表": [[1], [2], [2]]}), "xlsx"), "conditional", "A1:A3", 1, rule=rule, color="112233"
        )
        assert [row[0]["style"].get("fill") == "#112233" for row in read(single, "A1:A3")] == matches
    with expected_error(ValueError, match="外部参照"):
        edit(book, "validation", "L1", '=WEBSERVICE("外部")', rule="custom")


def test_office_464_3_protection(client, expected_error):
    """保護シートのロックされた合計と非表示の式を守り、許されたセル入力だけを反映し、ブック構造・操作制限と文継の認可を区別できる。"""
    source = load_workbook(BytesIO(travel()))
    sheet = source.active
    sheet["C4"].protection = Protection(locked=False)
    sheet["E4"].protection = Protection(locked=True, hidden=True)
    sheet.protection.sheet = True
    sheet.protection.formatCells = True
    sheet.protection.insertRows = True
    sheet.protection.selectLockedCells = True
    sheet.protection.set_password("fixture")
    source.security = WorkbookProtection(lockStructure=True)
    raw = export(source)
    book = opened(raw, "xlsx")
    assert "cell" in roundtrip(client, book)["commands"]
    row = read(book, "C4:E4")[0]
    assert not row[0]["locked"] and row[1]["locked"] and row[2]["locked"]
    assert row[2]["formula"] == "" and row[2]["text"] == "1,500"
    with expected_error(ValueError, match="権限とは別"):
        edit(book, "cell", "E4", 10, type="number")
    with expected_error(ValueError, match="保護"):
        edit(book, "sheet", "明細", "北海道", action="rename")
    with expected_error(ValueError, match="保護"):
        edit(book, "format", "C4", locked=0)
    updated = edit(opened(raw, "xlsx"), "cell", "C4", 4, type="number")
    assert updated.projection("提出用", "B1") == [[7000]]
    restored = load_workbook(BytesIO(updated.pkg.raw))
    assert restored.security.lockStructure and restored.active.protection == sheet.protection
    assert restored.active["E4"].value == "=C4*D4" and restored.active["E4"].protection.hidden
    assert restored.active.protection.password == sheet.protection.password
    unknown = modify(raw, "xl/worksheets/sheet1.xml", b"</worksheet>", b"<protectedRanges/></worksheet>")
    with expected_error(ValueError, match="保護"):
        edit(opened(unknown, "xlsx"), "cell", "C4", "4", type="number")
