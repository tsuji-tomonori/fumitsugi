"""構造化参照、合計行、抽出と複数セルの変更を独立に読み直す。"""

from decimal import Decimal
from io import BytesIO

from openpyxl import load_workbook

from packages.model.src.office_create import workbook
from packages.model.src.office_workspace import book_analysis, opened
from tests.office_fixtures import Client, edit, export, modify, roundtrip, sales_row, table_sample, travel


def small(data):
    return opened(workbook({"表": data}), "xlsx")


def matrix(book, area):
    return book.projection(next(iter(book.sheets)), area)


def test_office_465_1_structured_table(client, expected_error):
    """テーブルの作成・改名・列名変更・明細の追記と削除で、集計行、計算列、当該行、見出し、データ、総計と別シートの参照を更新できる。"""
    book = table_sample()
    assert matrix(book, "E5") == [[6500]]
    filtered = sales_row(book)
    assert "table" in roundtrip(client, filtered)["commands"]
    assert matrix(filtered, "A1:A6") == [["部署"], ["営業"], ["営業"], ["営業"], ["合計"]]
    assert matrix(filtered, "E6") == [[4000]]
    assert filtered.projection("提出用", "B1:B3") == [[7000], [4000], [3000]]
    result = edit(filtered, "filter", "旅費明細", filter="all")
    assert matrix(result, "E6") == [[7000]]
    assert "旅費明細[[#This Row],[個数]]" in result.formulas["明細", "E5"]
    native = load_workbook(BytesIO(result.pkg.raw)).active
    table = native.tables["旅費明細"]
    assert table.ref == "A1:E6" and table.autoFilter.ref == "A1:E5"
    assert table.tableColumns[4].calculatedColumnFormula.text == result.formulas["明細", "E5"]
    assert table.totalsRowCount == 1 and table.tableColumns[4].totalsRowFunction == "sum"
    assert native["E6"].value == "=SUBTOTAL(109,旅費明細[金額])"
    assert str(native.data_validations.dataValidation[0].sqref) == "C2:C5"
    assert native.print_area == "'明細'!$A$1:$E$5"
    assert native["E5"].number_format == "#,##0"
    assert native["C4"].comment.text == "原本だけのメモ"
    assert result.formulas["提出用", "B1"] == "SUM(明細!E2:E5)"
    for formula, expected in (
        ("旅費明細[[#Headers],[金額]]", "金額"),
        ("旅費明細[[#Totals],[金額]]", 7000),
        ("SUM(旅費明細[[#Data],[個数]])", 7),
        ("SUM(旅費明細[[#All],[金額]])", 14000),
        ("SUM(旅費明細[金額])", 7000),
    ):
        other = edit(opened(result.pkg.raw, "xlsx"), "cell", "F1", "=" + formula, "提出用", type="formula")
        assert other.projection("提出用", "F1") == [[expected]]
    reverted = edit(result, "table", "旅費明細", action="delete")
    assert matrix(reverted, "E5") == [[6500]]
    reverted = edit(reverted, "table", "旅費明細", action="noTotal")
    assert reverted.tables["旅費明細"][-1] == 0 and reverted.tables["旅費明細"][1] == "A1:E4"
    assert ("明細", "E5") not in reverted.values
    basic = small([["日数", "単価", "支給額"], [2, 1000], [3, 2000], [4, 3000]])
    basic = edit(basic, "newTable", "A1:C3", "日当")
    basic = edit(basic, "table", "日当", "A1:C4", action="resize")
    basic = edit(basic, "table", "日当", "TableStyleDark10", action="style")
    basic = edit(basic, "table", "日当", "=日当[@日数]*[@単価]", action="formula", column=3)
    basic = edit(basic, "cell", "F1", "=SUM(日当[支給額])", type="formula")
    basic = edit(basic, "table", "日当", "金額", action="column", column=3)
    basic = edit(basic, "table", "日当", "支給", action="rename")
    assert basic.formulas["表", "F1"] == "SUM(支給[金額])" and matrix(basic, "F1") == [[20000]]
    assert load_workbook(BytesIO(basic.pkg.raw)).active.tables["支給"].tableStyleInfo.name == "TableStyleDark10"
    with expected_error(ValueError, match="テーブル名"):
        edit(basic, "table", "未定", action="delete")
    for name, area, why in (
        ("A1", "A1:C2", "予約"),
        ("支給", "D1:D2", "使用"),
        ("別名", "A1:C2", "重な"),
        ("別名", "D1:F1", "明細"),
        ("別名", "B5:C8", "文字列"),
    ):
        with expected_error(ValueError, match=why):
            edit(opened(basic.pkg.raw, "xlsx"), "newTable", area, name)
    for action, new, reason in (
        ("style", "未知", "組み込み"),
        ("column", "単価", "使用"),
        ("column", "[abc]", "列名"),
        ("resize", "B1:C5", "最終行"),
        ("append", "a\tb\tc\td", "1行ずつ"),
        ("noTotal", "", "集計行がありません"),
    ):
        with expected_error(ValueError, match=reason):
            edit(opened(basic.pkg.raw, "xlsx"), "table", "支給", new, action=action)
    with expected_error(ValueError, match="重複"):
        edit(small([["a", "A"], [1, 2]]), "newTable", "A1:B2", "重複表")
    with expected_error(ValueError, match="結合"):
        edit(edit(small([["a", "b"], [1]]), "merge", "A2:B2", action="merge"), "newTable", "A1:B2", "表題")
    with expected_error(ValueError, match="失う|テーブル"):
        edit(basic, "merge", "A2:B2", action="merge")
    sample = edit(opened(travel(), "xlsx"), "table", "Travel", "営業\t5月\t2\t500", action="append")
    assert matrix(sample, "E5") == [[1000]]
    assert edit(sample, "table", "Travel", action="delete").projection("提出用", "B1") == [[6500]]


def test_office_465_2_filters(client, expected_error):
    """値・色・年月日・上位下位・空白で絞り、手動非表示との違いを守りながら、複数列の並べ替え、重複削除と区切り位置を確認できる。"""
    raw = load_workbook(BytesIO(travel()))
    raw.active.row_dimensions[3].hidden = True
    book = opened(export(raw), "xlsx")
    assert "filter" in roundtrip(client, book)["commands"]
    book = edit(book, "cell", "G1", "=SUBTOTAL(9,E2:E4)", type="formula")
    book = edit(book, "cell", "G2", "=SUBTOTAL(109,E2:E4)", type="formula")
    assert matrix(book, "G1:G2") == [[6500], [3500]]
    sales = edit(book, "filter", "Travel", "営業", filter="value")
    assert matrix(sales, "G1:G2") == [[3500], [3500]]
    assert sales.filtered == {("明細", 3)}
    clear = edit(sales, "filter", "Travel", filter="clear")
    assert clear.hidden == {("明細", 3)} and not clear.filtered
    assert matrix(clear, "G1:G2") == [[6500], [3500]]
    mixed = small([["年", "金額"], ["未記入", 0], [45400, 2], [45401, 3]])
    selected = edit(mixed, "filter", "A1:B6", "2024", filter="date", column=1)
    assert selected.filtered == {("表", 2), ("表", 5), ("表", 6)}
    assert matrix(selected, "B2:B6") == [[2], [3]]
    top = edit(small([["金額"], [5], [60], [20], [80]]), "filter", "A1:A5", 2, filter="top")
    sheet = "xl/worksheets/sheet1.xml"
    percent = modify(top.pkg.raw, sheet, b'val="2"', b'percent="1" val="50"')
    assert opened(percent, "xlsx").filtered == {("表", 2), ("表", 4)}
    unsupported = opened(modify(percent, sheet, b"top10", b"dynamicFilter"), "xlsx")
    assert unsupported.pkg.unknown and any("抽出条件" in r["reason"] for r in unsupported.pkg.findings)
    grid = [["月", "値", "備考"], [45292, 10, "甲"], [45323, 40, None], [45351, 20, "乙"], [45352, 15, "甲"]]
    for mode, idx, value, wanted in (
        ("date", 1, "2024-02", [40, 20]),
        ("date", 1, "2024-01-01", [10]),
        ("top", 2, 2, [40, 20]),
        ("bottom", 2, 2, [10, 15]),
        ("blank", 3, "", [40]),
        ("value", 3, "甲,乙", [10, 20, 15]),
        ("color", 2, "FFCC88", [10, 40]),
    ):
        data = edit(small(grid), "format", "B2:B3", fill="FFCC88")
        result = edit(data, "filter", "A1:C5", value, filter=mode, column=idx)
        assert [row[0] for row in matrix(result, "B2:B5")] == wanted, mode
        assert load_workbook(BytesIO(result.pkg.raw)).active.auto_filter.ref == "A1:C5"
        if mode == "color":
            with expected_error(ValueError, match="解除"):
                edit(result, "filter", "A1:D5", value, filter=mode, column=idx)
    sorted_book = edit(opened(travel(), "xlsx"), "sort", "Travel", "1,-3")
    assert matrix(sorted_book, "A2:A4") == [["営業"], ["営業"], ["開発"]]
    assert matrix(sorted_book, "C2:C4") == [[3], [2], [1]]
    assert matrix(sorted_book, "E2:E4") == [[1500], [2000], [3000]]
    assert sorted_book.formulas["明細", "E2"] == "C2*D2"
    unique = edit(sorted_book, "sort", "Travel", "1", unique=1)
    assert matrix(unique, "C2:C3") == [[3], [1]]
    assert unique.tables["Travel"][1] == "A1:E3"
    with expected_error(ValueError, match="重複削除"):
        edit(small([["a"], ["b"]]), "sort", "A1:A2", "1", visible=1, unique=1)
    data = small([['"東京,品川",001'], ["横浜,002"]])
    opts = {"delimiter": ",", "destination": "B1"}
    preview = book_analysis(data, "表", dict(kind="split", target="A1:A2", options=opts))
    assert preview["cells"] == 4 and "東京,品川\t001" in preview["source"]
    with expected_error(ValueError, match="再確認"):
        edit(data, "split", "A1:A2", cells=2, **opts)
    result = edit(data, "split", "A1:A2", cells=4, **opts)
    assert matrix(result, "B1:C2") == [["東京,品川", "001"], ["横浜", "002"]]
    with expected_error(ValueError, match="入力済み"):
        edit(result, "split", "A1:A2", cells=4, **opts)
    with expected_error(ValueError, match="1列"):
        edit(data, "split", "A1:B1", cells=2, **opts)


def test_office_465_3_clipboard(client, expected_error):
    """Excelから文字・式・書式と結合を区別して貼り付け、演算・空白無視・転置・連続入力・候補と可視セル選択を使い、一括操作を取り消して再実行できる。"""
    book = small([["営業一課", 2], ["営業二課", 3], ["総務", 4], ["営業一課", 5]])
    assert book_analysis(book, "表", dict(kind="suggest", target="A5", value="営業"))["values"] == [
        "営業一課",
        "営業二課",
    ]
    book = edit(book, "paste", "C1", "=B1*2\t=B1^2\n=B2*2\t=B2^2", mode="formulas")
    assert matrix(book, "C1:D2") == [[4, 4], [6, 9]]
    book = edit(book, "format", "C1:D2", "0.00", fill="BA3210")
    book = edit(book, "paste", "C3", source="C1:D2", mode="all")
    assert matrix(book, "C3:D4") == [[8, 16], [10, 25]]
    assert book.formulas["表", "D3"] == "B3^2"
    assert book.format_code(("表", "C4")) == "0.00"
    book = edit(book, "paste", "E1", source="C1:D2", mode="values", transpose=1)
    assert matrix(book, "E1:F2") == [[4, 6], [4, 9]]
    assert ("表", "E1") not in book.formulas and book.format_code(("表", "E1")) == "General"
    book = edit(book, "paste", "E1", source="C1:D2", mode="formats")
    assert matrix(book, "E1:F2") == [[4, 6], [4, 9]] and book.format_code(("表", "E1")) == "0.00"
    for mode, expected in (("add", 6), ("subtract", 2), ("multiply", 8), ("divide", 2)):
        changed = edit(opened(book.pkg.raw, "xlsx"), "paste", "E1", "2\t", mode=mode, skip=1)
        assert matrix(changed, "E1:F1") == [[expected, 6]]
    book = edit(book, "merge", "A5:B5", action="merge")
    book = edit(book, "cell", "A5", "精算", type="text")
    for position, transpose, expected in (("G1", "", "G1:H1"), ("I1", "1", "I1:I2")):
        book = edit(book, "paste", position, mode="all", source="A5:B5", transpose=transpose)
        native = load_workbook(BytesIO(book.pkg.raw)).active
        assert native[position].value == "精算" and expected in native.merged_cells
    with expected_error(ValueError, match="結合範囲"):
        edit(book, "paste", "K1", source="A5", mode="all")
    with expected_error(ValueError, match="コピー元"):
        edit(book, "paste", "J1", "文字", mode="formats")
    with expected_error(ValueError, match="シート"):
        from packages.model.src.office_clipboard import paste

        paste(book, "表", "J1", "", {"source": "A1", "sheet": "存在しない"})
    with expected_error(ValueError, match="引用符"):
        edit(book, "paste", "J1", '"a')
    book = edit(book, "paste", "A7", "001\t1234567890123456\t=1+2\t'123")
    assert matrix(book, "A7:D7") == [["001", "1234567890123456", "=1+2", "123"]]
    html = (
        "<html><style>.xl42 {font-weight:700; font-family:Calibri; font-size:12pt; font-style:italic; background:#00cc88; color:#222222; text-align:center}</style>"
        '<table><tr><th colspan=2 class="xl42">金額</th></tr>'
        '<tr><td x:num="2000">2,000</td><td x:fmla="=A9+10">2010</td></tr></table></html>'
    )
    book = edit(book, "paste", "A8", html, html=1, mode="all")
    assert matrix(book, "A9:B9") == [[2000, 2010]]
    native = load_workbook(BytesIO(book.pkg.raw)).active
    assert native["B9"].value == "=A9+10" and "A8:B8" in native.merged_cells
    assert native["A8"].font.bold and native["A8"].fill.fgColor.rgb.endswith("00CC88")
    assert matrix(edit(book, "paste", "K1", html, html=1, transpose=1), "L1:L2") == [[2000], [2010]]
    for invalid in (
        "<img src='https://example.invalid/a'>",
        "<table/>",
        "<p>文字だけ</p>",
        "<table><tr><td colspan=5000 rowspan=2>x",
    ):
        with expected_error(ValueError):
            edit(book, "paste", "J1", invalid, html=1)
    filtered = edit(opened(travel(), "xlsx"), "filter", "Travel", "営業", filter="value")
    series = edit(filtered, "series", "G2:G4", 5, step="0.25", visible=1)
    assert matrix(series, "G2:G4") == [[5], [Decimal("5.25")]] and ("明細", "G3") not in series.values
    series = edit(series, "paste", "H5", source="G2:G4", visible=1)
    assert matrix(series, "H5:H6") == [[5], [Decimal("5.25")]]
    with expected_error(ValueError, match="表示セル"):
        edit(series, "paste", "A7", source="G3", visible=1)
    api = Client(client)
    api.load(workbook({"表": [[1, 2], [3, 4]]}))

    def grid(response):
        return [[item["text"] for item in row[:2]] for row in response["view"]["rows"][:2]]

    actual = api.change("series", "A1:B2", 10, "表", options={"step": "2"})
    assert grid(actual) == [["10", "12"], ["14", "16"]]
    assert grid(api.run("undo")) == [["1", "2"], ["3", "4"]]
    assert grid(api.run("redo")) == grid(actual)
