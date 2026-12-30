"""シートの表示、定義名と編集範囲の保持を再読込後に検査する。"""

from io import BytesIO

from openpyxl import load_workbook

from packages.model.src.office_create import workbook
from packages.model.src.office_workspace import book_analysis, opened, project, status
from tests.office_fixtures import Client, edit, files, roundtrip, travel
from tests.office_workbooks import grouped, named, with_ruby


def test_office_461_1_whole_book(client):
    """範囲の配布とブック全体の編集を使い分け、シート順、表示状態、タブ色、固定位置、列幅、行高とアウトラインを保持できる。"""
    raw = grouped()
    book = opened(raw, "xlsx")
    assert book.hidden_position(("集計", "A1")) and book.hidden_position(("明細", "I3"))
    assert book.hidden_position(("明細", "A7")) and not book.hidden_position(("明細", "J3"))
    result = edit(book, "cell", "C4", 4, type="number")
    assert "sheet" in roundtrip(client, result)["commands"]
    edited = load_workbook(BytesIO(result.pkg.raw))
    assert edited.sheetnames == ["明細", "集計", "提出用"] and edited.active.title == "提出用"
    assert edited["集計"].sheet_state == "veryHidden"
    assert edited["明細"].freeze_panes == "A2"
    assert edited["明細"].column_dimensions["A"].width == 18
    assert edited["明細"].row_dimensions[1].height == 21
    assert edited["明細"].row_dimensions[5].outlineLevel == 2
    assert edited["明細"].column_dimensions["G"].hidden is True
    assert (
        edited["明細"].sheet_properties.tabColor == load_workbook(BytesIO(raw))["明細"].sheet_properties.tabColor
    )
    assert edited["明細"]["C4"].value == 4 and edited["明細"]["E4"].value == "=C4*D4"
    assert edited["明細"]["C4"].comment.text == "原本だけのメモ"
    assert len(edited["提出用"]._charts) == 1
    assert list(load_workbook(BytesIO(result.pkg.raw), data_only=True)["提出用"].values) == [
        ("合計", 7000),
        ("営業", 4000),
        ("開発", 3000),
    ]
    assert files(raw)["xl/styles.xml"] == files(result.pkg.raw)["xl/styles.xml"]
    selected, _ = project(result, "提出用", "A1:B1")
    assert load_workbook(BytesIO(selected)).sheetnames == ["公開範囲"]


def test_office_461_2_references(client, expected_error):
    """移動・改名・複製・削除前に参照元を確認し、空白や引用符を含む名前、内部リンクと、同名のブック定義・シート定義を区別できる。"""
    book = named()
    assert "define" in roundtrip(client, book)["commands"]
    info = book_analysis(book, "東京 駅", dict(kind="sheetImpact", target="東京 駅"))
    assert info["references"] == 5 and "名簿 ・ D1" in info["source"] and "旅費" in info["source"]
    book = edit(book, "sheet", "東京 駅", "東京'新 駅", action="rename")
    assert book.projection("東京'新 駅", "A2") == [[5]]
    assert book.projection("名簿", "A1:C2") == [[5, "東京 駅!", "'東京 駅'!A1+1"], [10, None, None]]
    native = load_workbook(BytesIO(book.pkg.raw))
    assert native["名簿"]["D1"].hyperlink.location == "'東京''新 駅'!C1"
    assert native["名簿"]["A1"].value == "='東京''新 駅'!A1"
    book = edit(book, "sheet", "東京'新 駅", 2, action="move")
    assert list(book.sheets) == ["名簿", "東京'新 駅"]
    assert status(book, None, None)["view"]["sheet"] == "東京'新 駅"
    book = edit(book, "sheet", "東京'新 駅", "写し", action="copy")
    book = edit(book, "cell", "A1", "7", "写し", type="number")
    assert book.names["写し", "旅費"] == "'写し'!$A$1"
    assert book.projection("写し", "A1:C2") == [[7, "'東京 駅'!A1", 8], [7, None, None]]
    assert book.projection("名簿", "A1:A2") == [[5], [10]]
    book = edit(book, "sheet", "写し", action="delete")
    assert "写し" not in book.sheets and ("写し", "旅費") not in book.names
    for state in ("hidden", "veryHidden", "visible"):
        book = edit(book, "sheet", "名簿", action=state)
        assert ("名簿" in book.hidden_sheets) == (state != "visible")
    book = edit(book, "sheet", "名簿", "北海道", action="add")
    assert list(book.sheets) == ["名簿", "北海道", "東京'新 駅"]
    for title, action, entry, why in (
        ("名簿", "add", "名簿", "同名"),
        ("名簿", "rename", "'駅", "予約"),
        ("名簿", "move", 5, "整数"),
        ("未定", "delete", "", "選んで"),
        ("東京'新 駅", "delete", "", "参照"),
        ("名簿", "不明", "", "操作"),
    ):
        with expected_error(ValueError, match=why):
            edit(opened(book.pkg.raw, "xlsx"), "sheet", title, entry, action=action)
    with expected_error(ValueError, match="1枚以上"):
        edit(opened(workbook({"表": []}), "xlsx"), "sheet", "表", action="hidden")
    with expected_error(ValueError, match="関連部品"):
        edit(opened(travel(), "xlsx"), "sheet", "明細", "複製", action="copy")
    with expected_error(ValueError, match="重ならない"):
        edit(book, "define", "A2", "=1", scope="book")
    with expected_error(ValueError, match="名前がありません"):
        edit(book, "define", "存在しない", scope="book")
    with expected_error(ValueError, match="シート"):
        book_analysis(book, "名簿", dict(kind="sheetImpact", target="その他"))
    with expected_error(ValueError, match="確認する操作"):
        book_analysis(book, "名簿", dict(kind="別の機能"))
    base = opened(workbook({"表": [[1]]}), "xlsx")
    update = edit(edit(base, "define", "入力", "=2", scope="book"), "define", "入力", "=3", scope="book")
    assert update.names[None, "入力"] == "3"
    assert not edit(update, "define", "入力", scope="book").names


def test_office_461_3_rich_cells(client):
    """共有文字列の部分書式・ふりがなと空白・書式だけのセルを残し、全シート取得の権限がない編集者には公開範囲の配布を案内する。"""
    raw = with_ruby()
    path = "xl/sharedStrings.xml"
    changed = edit(opened(raw, "xlsx"), "cell", "C1", 5, type="number")
    assert changed.projection("本文", "A1:D1") == [["東京", None, 5, None]]
    assert changed.pkg.files[path] == files(raw)[path]
    assert changed.cells["本文", "D1"].get("s") is None and changed.cells["本文", "B1"].get("s") == "0"
    rich = load_workbook(BytesIO(changed.pkg.raw), rich_text=True)["本文"]["A1"].value
    assert rich[0].font.b is True and str(rich) == "東京"
    flow = Client(client)
    assert flow.load(raw)["generation"] == 1
    flow.actor("writer")
    assert "配布用" in flow.run("editable", 403)["detail"]
    change = dict(kind="sheetImpact", target="本文")
    assert flow.run("analyze", sheet="本文", change=change)["analysis"]["references"] == 0
    renamed = flow.change("sheet", "本文", "本文1", sheet="本文", options={"action": "rename"})
    assert renamed["view"]["sheet"] == "本文1"
    assert flow.prepare("本文1", "A1")["generation"] == 2
