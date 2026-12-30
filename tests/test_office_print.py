"""可視範囲からの帳票出力と、セル位置に結びつく情報を検査する。"""

import base64
import re
from io import BytesIO

from openpyxl import load_workbook
from pypdf import PdfReader

from packages.model.src.office_create import workbook
from packages.model.src.office_notes import notes_view
from packages.model.src.office_pdf import render
from packages.model.src.office_print import preview
from packages.model.src.office_workspace import book_analysis, opened
from tests.office_fixtures import Client, edit, notes_book, print_book, roundtrip, travel
from tests.office_workbooks import grouped


def test_office_468_1_page_setup(client, expected_error):
    """シート別に用紙・向き・余白・倍率とページ数・複数範囲・繰り返し見出し・改ページ・中央配置・枠線とページ番号を設定できる。"""
    p = print_book()
    assert "print" in roundtrip(client, p)["commands"]
    native = load_workbook(BytesIO(p.pkg.raw))
    for idx, sheet in enumerate(native):
        assert sheet.page_setup.paperSize == 9
        assert sheet.page_setup.orientation == ("landscape" if idx else "portrait")
        assert sheet.sheet_properties.pageSetUpPr.fitToPage == bool(idx)
        assert sheet.print_title_rows == "$1:$1"
        assert sheet.print_options.horizontalCentered and sheet.print_options.gridLines
        assert round(sheet.page_margins.left * 25.4) == 18
        assert sheet.oddHeader.center.text == "旅費の集計" and sheet.oddFooter.center.text == "&P / &N"
    assert [brk.id for brk in native["縦"].row_breaks.brk] == [21]
    assert native["横"].page_setup.fitToWidth == 1 and native["横"].page_setup.fitToHeight == 1
    p = edit(
        p,
        "print",
        "A1:C3,A4:C5",
        paper="A3",
        orientation="landscape",
        repeatRows="1:1",
        repeatCols="A:A",
        rowBreaks=0,
        colBreaks=2,
        verticalCentered=1,
        startPage=10,
        header="&L費目&C月額&R担当",
    )
    sheet = load_workbook(BytesIO(p.pkg.raw)).active
    assert sheet.print_area == "'縦'!$A$1:$C$3,'縦'!$A$4:$C$5"
    assert sheet.page_setup.firstPageNumber == 10 and sheet.print_title_cols == "$A:$A"
    assert not sheet.row_breaks.brk and sheet.col_breaks.brk[0].id == 2
    plan = preview(p, "縦", "-")
    assert len(plan["pages"]) == 4
    assert all(any(text[-1] == "旅費見出し" for text in page["lines"]) for page in plan["pages"])
    p = edit(p, "print", "-", repeatRows=0, colBreaks=0, scale=150)
    assert len(preview(p, "縦", "-")["pages"]) == 2
    for opts in (
        {"margins": "0,0,0"},
        {"repeatCols": "1:3"},
        {"header": "&G"},
        {"paper": "A2"},
        {"scale": "5"},
        {"scale": "100", "pagesWide": "1"},
    ):
        with expected_error(ValueError):
            edit(opened(p.pkg.raw, "xlsx"), "print", "-", **opts)


def test_office_468_2_notes(client, expected_error):
    """メモ・スレッド・返信と解決状態を別に保ち、行と列の移動や内部リンクを追跡し、削除前に影響を知らせて外部リンクへの接続を拒否する。"""
    p = notes_book()
    assert "note" in roundtrip(client, p)["commands"]
    notes = notes_view(p, "表")
    assert [(n["target"], n["kind"]) for n in notes] == [
        ("D3", "note"),
        ("C2", "thread"),
        ("C2", "reply"),
        ("A1", "link"),
    ]
    assert notes[1]["resolved"] and notes[1]["id"] == notes[2]["parent"] and notes[2]["date"]
    reader = load_workbook(BytesIO(p.pkg.raw)).active
    assert reader["D3"].comment.text == "金額確認" and reader["A1"].hyperlink.location == "'表'!C3"
    for action, ref in (("thread", "C2"), ("note", "C2"), ("thread", "D3"), ("reply", "C2"), ("resolve", "D3")):
        with expected_error(ValueError):
            edit(opened(p.pkg.raw, "xlsx"), "note", ref, "追記", action=action)
    p = edit(p, "note", "C2", action="reopen")
    p = edit(p, "note", "C2", "再検討", action="reply")
    assert not notes_view(p, "表")[1]["resolved"]
    p = edit(p, "note", "D3", "変更後", action="note")
    p = edit(p, "note", "B6", "別のメモ", action="note")
    p = edit(p, "note", "B6", action="remove")
    assert notes_view(p, "表")[0]["text"] == "変更後"
    impact = book_analysis(p, "表", {"kind": "annotationImpact", "target": "C2:D3"})
    assert impact["count"] == 4 and "D3" in impact["source"]
    p = edit(p, "cell", "B5", "=$D$3*2", type="formula")
    p = edit(p, "moveRange", "C2:D3", "G3")
    assert p.formulas["表", "B5"] == "$H$4*2" and p.projection("表", "B5") == [[2400]]
    assert notes_view(p, "表")[-1]["text"] == "'表'!G4"
    with expected_error(ValueError, match="移動先"):
        edit(p, "moveRange", "G3:H4", "A1")
    with expected_error(ValueError, match="外部リンク"):
        edit(p, "link", "A1", "https://example.invalid")
    p = edit(p, "link", "A1")
    assert all(n["kind"] != "link" for n in notes_view(p, "表"))
    table = opened(travel(), "xlsx")
    with expected_error(ValueError, match="C4"):
        edit(table, "table", "Travel", action="delete")
    with expected_error(ValueError, match="テーブル"):
        edit(table, "moveRange", "A1", "G1")
    table = edit(table, "sort", "Travel", "-3")
    assert notes_view(table, "明細")[0]["target"] == "C2"


def text_of(page):
    return re.sub(r"\s+", "", page.extract_text())


def test_office_468_3_print_pdf(client, expected_error):
    """A4縦2ページと横1ページのプレビューとPDFで、改ページ・繰り返し見出し・全明細を確認し、権限を再確認して公開部分だけを取得できる。"""
    schedule = opened(grouped(), "xlsx")
    with expected_error(ValueError, match="再計算"):
        preview(schedule, "明細", "A1:C4")
    schedule = edit(schedule, "recalculate", "-")
    header = preview(schedule, "明細", "A1:C4")["pages"][0]["lines"]
    assert header[1][0] - header[0][0] == 18 * 5.25
    with expected_error(ValueError, match="印刷範囲"):
        preview(schedule, "明細", "I1:I3")
    p = print_book()
    for sheet, n in (("縦", 2), ("横", 1)):
        plan = preview(p, sheet, "-")
        raw = render(plan["pages"])
        pdf = PdfReader(BytesIO(raw))
        assert len(pdf.pages) == n == len(plan["pages"])
        rows = []
        for i, page in enumerate(pdf.pages, 1):
            text = text_of(page)
            assert text.count("旅費見出し") == 1 and f"{i}/{n}" in text
            assert (page.mediabox.width < page.mediabox.height) == (n == 2)
            assert round(page.mediabox.width) == round(plan["pages"][i - 1]["width"])
            rows.extend(int(s) for s in re.findall(r"旅費明細(\d{2})", text))
        assert rows == list(range(1, 41))
        if n == 2:
            assert "旅費明細21" in text_of(pdf.pages[1]) and "旅費明細20" not in text_of(pdf.pages[1])
    for sheet, area in (("不存在", "-"), ("縦", "A1:C20000")):
        with expected_error(ValueError):
            preview(p, sheet, area)
    with expected_error(ValueError, match="小さすぎ"):
        preview(edit(opened(p.pkg.raw, "xlsx"), "print", "-", scale="10"), "縦", "A1")
    over = opened(workbook({"表": [["この長い名称のままでは用紙に収まらない"]]}), "xlsx")
    with expected_error(ValueError, match="小さすぎ"):
        preview(over, "表", "-")
    api = Client(client)
    p = edit(p, "note", "A1", "機密情報", action="note")
    api.load(p.pkg.raw)
    change = {"kind": "printPreview", "target": "-"}
    check = api.run("analyze", change=change, sheet="縦")["analysis"]
    api.run("analyze", 422, change=change, sheet="縦", consent=True)
    change["options"] = {"confirm": check["fingerprint"]}
    file = api.run("analyze", change=change, sheet="縦", consent=True)["analysis"]["file"]
    assert len(PdfReader(BytesIO(base64.b64decode(file["data"]))).pages) == 2
    api.actor("writer")
    api.run("analyze", 403, change=change, sheet="縦", consent=True)
    api.actor("owner")
    api.cell("C2", 999, "縦")
    api.run("analyze", 422, change=change, sheet="縦", consent=True)
    key = api.submit(api.prepare("縦", "A1:C2"))["published"]
    api.actor("reader")
    public = api.run("distribution", revision=key, change=change)["file"]
    assert public["name"] == "配布用.pdf"
    reader = PdfReader(BytesIO(base64.b64decode(public["data"])))
    shown = text_of(reader.pages[0])
    assert "旅費明細01" in shown and "999" in shown and "旅費明細02" not in shown
    assert "機密情報" not in shown and not reader.metadata.author
    api.run("distribution", 404, revision="b" * 32, change=change)
