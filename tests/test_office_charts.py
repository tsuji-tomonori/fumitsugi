"""Excelの非画像グラフ、系列とアンカーの構造を照合する。"""

from base64 import b64encode
from io import BytesIO

from lxml import etree as xml
from openpyxl import load_workbook

from packages.model.src.office_chart import KINDS, chart_at, illustrations
from packages.model.src.office_create import child, workbook
from packages.model.src.office_drawing import reference_values
from packages.model.src.office_package import local, q
from packages.model.src.office_workspace import inspect, opened, project, status
from tests.office_fixtures import chart_book, edit, files, modify, pivot_book, png, roundtrip, travel


def sample():
    return opened(workbook({"表": [["間隔", "人数", "人数B"], [1, 10, 20], [2, 15, 25], [3, 20, 30]]}), "xlsx")


def saved_titles(chart, expected_error):
    from packages.model.src.office_opc import A
    from tests.office_fixtures import package

    pieces = files(chart.pkg.raw)
    name = chart_at(chart, "集計", 12)
    root = xml.fromstring(pieces[name])
    title = root.find("{*}chart/{*}title")
    title.find("{*}tx").clear()
    data = child(title.find("{*}tx"), "txData")
    child(data, "v").text = "利用件数"
    paragraph = xml.SubElement(child(title, "txPr"), q(A, "p"))
    for label in ("利用", "件数"):
        run = child(paragraph, "r")
        child(run, "rPr", b="1")
        child(run, "t").text = label

    def read():
        return opened(package(pieces | {name: xml.tostring(root)}), "xlsx")

    book = read()
    assert illustrations(book, "集計")[11]["title"] == "利用件数"
    revised = edit(book, "chart", 12, "訪問件数")
    assert illustrations(revised, "集計")[11]["title"] == "訪問件数"
    result = revised.pkg.trees[name].find("{*}chart/{*}title")
    assert result.findtext("{*}tx/{*}txData/{*}v") == "訪問件数"
    assert "".join(result.find("{*}txPr").itertext()) == "訪問件数"
    assert result.find(".//{*}rPr").get("b") == "1"
    child(data, "f").text = "'集計'!$B$1"
    with expected_error(ValueError, match="参照元"):
        edit(read(), "chart", 12, "合計")


def saved_fill(chart, expected_error):
    from packages.model.src.office_opc import A
    from tests.office_fixtures import package

    pieces = files(chart.pkg.raw)
    name = chart_at(chart, "集計", 1)
    root = xml.fromstring(pieces[name])
    series = root.find(".//{*}ser")
    code = "{6F2FDCE9-48DA-4B69-8628-5D25D57E5C99}"
    ext = child(child(series, "extLst"), "ext", uri=code)
    fill = xml.SubElement(
        ext, q("http://schemas.microsoft.com/office/drawing/2007/8/2/chart", "invertSolidFillFmt")
    )
    solid = xml.SubElement(child(fill, "spPr"), q(A, "solidFill"))
    color = child(solid, "srgbClr", val="A055FF")
    raw = xml.tostring(root)
    book = opened(package(pieces | {name: raw}), "xlsx")
    assert not book.pkg.unknown
    edited = edit(book, "chart", 1, "月別")
    assert edited.pkg.trees[name].find(".//{*}invertSolidFillFmt//{*}srgbClr").get("val") == "A055FF"
    for before, after in [
        (b"A055FF", b"123"),
        (b'A055FF"', b'A055FF" other="1"'),
        (b"2007/8/2/chart", b"2007/8/2/drawing"),
        (b"invertSolidFillFmt", b"customFormat"),
        (b"6F2FDCE9", b"6F2FDCE0"),
    ]:
        invalid = opened(package(pieces | {name: raw.replace(before, after)}), "xlsx")
        assert invalid.pkg.unknown
        with expected_error(ValueError, match="未検証"):
            edit(invalid, "chart", 1, "変更")
    color.text = "変更"
    assert opened(package(pieces | {name: xml.tostring(root)}), "xlsx").pkg.unknown
    color.text = None
    fill.set("type", "other")
    assert opened(package(pieces | {name: xml.tostring(root)}), "xlsx").pkg.unknown
    root.append(ext)
    assert opened(package(pieces | {name: xml.tostring(root)}), "xlsx").pkg.unknown


def test_office_467_1_chart_kinds(client, expected_error):
    """縦横棒・積み上げ・折れ線・面・円・散布図・複合と第2軸・ドーナツ・バブル・ヒストグラム・ウォーターフォールを系列付きで作成し、スパークラインを編集できる。"""
    p = chart_book()
    saved_titles(p, expected_error)
    saved_fill(p, expected_error)
    assert "newChart" in roundtrip(client, p)["commands"]
    raw = p.pkg.raw
    view = status(p, "集計", "A1:B4")["view"]
    charts = view["illustrations"][:13]
    assert [row["chart"] for row in charts] == list(KINDS.values()) and view["charts"] == 13
    assert charts[0]["title"] == "月別の売上" and charts[0]["series"][0]["values"] == ["100", "150", "180", "300"]
    assert charts[10]["series"][0]["sizes"] == ["60", "30", "150", "50"]
    assert charts[11]["series"][0]["ref"] == "'集計'!$B$2:$B$5"
    assert charts[-1]["series"][0]["categories"] == ["1", "2", "3", "4"]
    paths = files(raw)
    for n in ("1", "2"):
        assert all("xl/charts/" + stem + n + ".xml" in paths for stem in ("chartEx", "colors", "style"))
    plain = edit(p, "spark", "A7", "A2:A4", chart="line", color="557708")
    assert len(plain.pkg.trees[plain.sheets["集計"]].findall(".//{*}sparkline")) == 1
    plain = edit(plain, "spark", "A7", chart="delete")
    assert b"sparkline" not in files(plain.pkg.raw)["xl/worksheets/sheet1.xml"]
    reader = load_workbook(BytesIO(plain.pkg.raw)).active
    assert [type(c).__name__ for c in reader._charts] == ["BarChart"] * 4 + [
        "LineChart",
        "AreaChart",
        "PieChart",
        "ScatterChart",
        "BarChart",
        "DoughnutChart",
        "BubbleChart",
    ]
    combo = reader._charts[8]
    assert len(combo._charts) == 2 and combo._charts[1].y_axis.axPos == "r"
    assert reader._charts[3].grouping == "stacked" and reader._charts[3].barDir == "bar"
    for kind, area in (
        ("bubble", "A1:B2"),
        ("combo", "A1:B2"),
        ("pie", "A1:C2"),
        ("histogram", "A1:C4"),
        ("bar", "A1:A2"),
    ):
        with expected_error(ValueError, match="系列|2列|3列"):
            edit(sample(), "newChart", "D1:H5", chart=kind, range=area)
    with expected_error(ValueError, match="参照元"):
        edit(sample(), "newChart", "D1:H5", chart="bar", source="不在", range="A1:B3")
    hist = edit(plain, "chart", 12, "件数", unit=50, values="C2:C4")
    assert illustrations(hist, "集計")[11]["series"][0]["values"] == ["60", "30", "150"]
    with expected_error(ValueError, match="区間幅"):
        edit(hist, "chart", 13, "", unit=5)
    with expected_error(ValueError, match="統計"):
        edit(hist, "chart", 13, "", color="112233")
    with expected_error(ValueError, match="系列がありません"):
        edit(hist, "chart", 12, "", categories="B1:B3")
    with expected_error(ValueError, match="異なります"):
        edit(hist, "chart", 13, "", values="B2:B4")
    with expected_error(ValueError, match="数値"):
        edit(opened(raw, "xlsx"), "chart", 12, "", values="B1:B5")


def test_office_467_2_chart_series(client, expected_error):
    """タイトル・系列・色・軸と単位・凡例・空欄・ラベル・近似曲線・誤差範囲を編集し、明細の追記と再集計で参照式とキャッシュを更新してピボットとの接続を維持できる。"""
    p = chart_book()
    assert "chart" in roundtrip(client, p)["commands"]
    root = p.pkg.trees[chart_at(p, "集計", 1)]

    def option(tag):
        return root.find(".//{*}" + tag).get("val")

    assert option("majorUnit") == "50" and option("min") == "0" and option("max") == "500"
    assert option("trendlineType") == "linear" and option("errValType") == "fixedVal"
    assert option("dispBlanksAs") == "gap" and option("showVal") == "1"
    assert option("srgbClr") == "EF1043" and option("legendPos") == "r"
    p = edit(
        p, "chart", 1, "営業", values="C2:C5", label="部門", error=0, trend="none", legend="none", blank="zero"
    )
    p = edit(p, "cell", "C3", 70, type="number")
    root = p.pkg.trees[chart_at(p, "集計", 1)]
    assert root.findtext(".//{*}ser/{*}tx/{*}v") == "部門"
    assert root.findtext(".//{*}ser/{*}val/{*}numRef/{*}f") == "'集計'!$C$2:$C$5"
    assert root.find(".//{*}val/{*}numRef/{*}numCache")[2].findtext("{*}v") == "70"
    assert all(root.find(".//{*}" + tag) is None for tag in ("legend", "trendline", "errBars"))
    p = edit(p, "chart", 8, "相関", categories="C2:C5", error="1", color="335588")
    p = edit(p, "chart", 11, "規模", bubbleSize="B2:B5")
    with expected_error(ValueError, match="バブル"):
        edit(p, "chart", 1, "", bubbleSize="C1:C4")
    for opt in (dict(error=10), dict(trend="linear")):
        with expected_error(ValueError, match="近似曲線|誤差範囲"):
            edit(p, "chart", 7, "", **opt)
    with expected_error(ValueError, match="長さ"):
        edit(p, "chart", 1, "", values="B2:B3")
    with expected_error(ValueError, match="参照先"):
        reference_values(p, "別!A2:B3")
    other = opened(travel(), "xlsx")
    other = edit(other, "newChart", "F1:L10", "元表", chart="column", range="D1:E4")
    other = edit(other, "table", "Travel", "総務\t5月\t3\t1000", action="append")
    series = illustrations(other, "明細")[0]["series"][0]
    assert series["ref"].endswith("$E$5") and series["values"] == ["2000", "3000", "1500", "3000"]
    book = pivot_book()
    book = edit(book, "newChart", "C2:K10", "部署", "集計", range="A3:B6", chart="column")
    root = book.pkg.edit(chart_at(book, "集計", 1))
    source = xml.Element(q(book.pkg.namespaces["c"], "pivotSource"))
    child(source, "name").text = "[旅費.xlsx]集計!集計1"
    child(source, "fmtId", val=0)
    root.insert(root.index(root.find("{*}chart")), source)
    book = edit(opened(book.pkg.save(), "xlsx"), "cell", "C4", 4, type="number")
    graph = illustrations(book, "集計")[0]
    assert graph["pivot"] and graph["series"][0]["values"] == ["4000", "3000"]
    with expected_error(ValueError, match="集計元"):
        edit(book, "chart", 1, "", "集計", values="C1:C2")
    book = edit(book, "table", "Travel", "総務\t6月\t1\t1000", action="append")
    assert illustrations(book, "集計")[0]["series"][0]["values"] == ["4000", "3000", "1000"]


def test_office_467_3_drawing(client, expected_error):
    """画像・図形とテキストボックスの重なり・移動・固定先・文字・代替テキストを保存し、未対応の図は変換前に確認できる。"""
    from tests.office_fixtures import Client

    p = sample()
    for i, shape in enumerate(("rect", "rightArrow", "ellipse", "textbox"), 1):
        p = edit(
            p, "shape", f"D{i}:F{i + 1}", "内容", shape=shape, alt=shape, line="0011AA", fill="EEFFEE", rotation=10
        )
    p = edit(p, "drawing", 1, "J3:M6", layer="front", anchor="absolute", alt="精算額", text="承認")
    last = illustrations(p, "表")[-1]
    assert last["alt"] == "精算額" and last["text"] == "承認" and last["position"] == "J3:M6"
    assert last["anchor"] == "absolute"
    p = edit(p, "drawing", 4, "", layer="back", anchor="oneCell")
    p = edit(p, "drawing", 1, "", layer="forward")
    assert illustrations(p, "表")[1]["anchor"] == "oneCell"
    p = edit(p, "drawing", 2, "", layer="backward")
    assert illustrations(p, "表")[0]["alt"] == "精算額"
    invalid_images = [
        b"A" * 66,
        png()[:16] + b"\x00" * 8 + png()[24:],
        b"\xff\xd8\xff\xc0\x00\x00" + bytes(18) + b"\xff\xd9",
        b"\xff\xd8\xff\xc0\x00\x11\x08\xff\xff\xff\xff" + bytes(18) + b"\xff\xd9",
        b"\xff\xd8\xff\xe0\x00\x18" + bytes(22) + b"\xff\xd9",
    ]
    for data in ("?", "YmFk", *(b64encode(value).decode() for value in invalid_images)):
        with expected_error(ValueError, match="画像|画素"):
            edit(opened(p.pkg.raw, "xlsx"), "shape", "A1:C4", data, shape="picture", alt="図")
    with expected_error(ValueError, match="図番号"):
        edit(p, "chart", 1)
    sheet = opened(travel(), "xlsx")
    with expected_error(ValueError, match="固定先"):
        edit(sheet, "drawing", 1, "", "提出用", anchor="twoCell")
    unsupported = modify(sheet.pkg.raw, "xl/charts/chart1.xml", b"barChart", b"radarChart")
    info = inspect(unsupported, "合成.xlsx")
    assert info["unknown"] and any("radarChart" in row["reason"] for row in info["findings"])
    api = Client(client)
    api.load(p.pkg.raw)
    image = png()
    source = dict(name="明細.png", data=b64encode(image).decode())
    options = dict(shape="picture", alt="領収書", anchor="oneCell")
    result = api.change("shape", "C1:F9", sheet="表", options=options, source=source)
    assert result["view"]["illustrations"][-1]["image"] == "data:image/png;base64," + source["data"]
    api.change("shape", "C1:F9", sheet="表", options=dict(shape="line"), source=source, code=422)
    with_image = edit(p, "shape", "B1:C2", source["data"], shape="picture", alt="図")
    with expected_error(ValueError, match="単一書式"):
        edit(with_image, "drawing", 5, text="代替")
    raw, _ = project(with_image, "表", "B3")
    assert not any("media" in path or "drawings" in path for path in files(raw))
    assert sum(local(n) == "wsDr" for n in with_image.pkg.trees.values()) == 1
