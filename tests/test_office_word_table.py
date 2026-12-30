"""文字列と区別したWord表の構造と複数ページの印刷結果。"""

from base64 import b64encode
from io import BytesIO

from docx import Document
from pypdf import PdfReader

from packages.model.src import office_table_text as text
from packages.model.src import office_word as w
from packages.model.src import office_word_table as tb
from packages.model.src.office_create import document
from packages.model.src.office_pdf import render
from packages.model.src.office_references import fields
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, form_policy, png, roundtrip


def small():
    return edit(opened(document([(0, "文頭")]), "docx"), "wordTable", 1, "名\t数量\t月\n営業\t3\t5\n管理\t11\t4")


def contents(doc, index=0):
    return [[cell.text for cell in r.cells] for r in Document(BytesIO(doc.pkg.raw)).tables[index].rows]


def manipulate(doc, region, key, **options):
    return edit(doc, "tableStructure", "1/" + region, action=key, **options)


def test_office_476_1_grid(client, expected_error):
    """Word表の行列を挿入・移動・削除し、結合と分割、表の連結、入れ子と文字列への変換で失う書式・位置を事前に確かめられる。"""
    d = small()
    start = contents(d)
    d = manipulate(d, "B2", "insertColumn", after=1)
    d = manipulate(d, "B1", "insertRow", after=1)
    d = edit(d, "tableText", "1/C2", "追加")
    d = manipulate(d, "A2", "moveRow", to=4)
    d = manipulate(d, "C4", "moveColumn", to=1)
    assert contents(d)[3][0] == "追加"
    d = manipulate(d, "A4", "deleteColumn")
    d = manipulate(d, "A4", "deleteRow")
    assert contents(d) == start
    d = manipulate(d, "A2:B3", "merge")
    assert contents(d)[1][0] == contents(d)[2][1] == "営業\n3\n管理\n11"
    for region, kind in (("B2:C2", "merge"), ("A3", "separate"), ("A2", "divide"), ("A1", "unmerge")):
        with expected_error(ValueError):
            manipulate(opened(d.pkg.raw, "docx"), region, kind)
    loss = text.dry_run(d, "1", {"mode": "plain"}, preview=True)
    with expected_error(ValueError, match="構造"):
        text.dry_run(d, "1:2", {"mode": "grid"}, preview=True)
    with expected_error(ValueError, match="文字のある"):
        text.dry_run(opened(document([(0, "")]), "docx"), "1", {"mode": "grid"}, preview=True)
    assert "B3 結合" in loss["source"] and loss["omitted"] >= 4
    d = manipulate(d, "B3", "unmerge")
    d = manipulate(d, "B1", "divide", rows=2, cols=2)
    grid = tb.Grid(d, d.tables[0])
    assert len(grid.rows) == len(grid.cols) == 4 and grid.rect[grid.pick("A1")] == [0, 0, 1, 0]
    d = manipulate(small(), "A3", "separate")
    assert contents(d) == start[:2] and contents(d, 1) == start[2:]
    d = manipulate(d, "A1", "join")
    assert contents(d) == start
    d = edit(d, "wordTable", "1/A3", "経路,新幹線", separator="comma")
    assert d.view("1:")["wordTables"][1]["nested"]
    with expected_error(ValueError, match="入れ子"):
        text.dry_run(d, "1", {"mode": "plain"}, preview=True)
    api = Client(client)
    api.load(small().pkg.raw, "docx")
    for mode, target in (("plain", "1"), ("grid", "2:4")):
        opts = {"mode": mode}
        change = dict(kind="convertTable", target=target, options=opts)
        info = api.run("analyze", change=change)["analysis"]
        assert "Wordの表" in info["source"] and "営業\t3\t5" in info["source"]
        api.change("convertTable", target, code=422, options=opts)
        done = api.change("convertTable", target, options=opts | {"cells": info["cells"]})["view"]
        assert done["tables"] == int(mode == "grid")
    assert done["wordTables"][0]["rows"][1]["cells"][0]["value"] == "営業"
    with expected_error(ValueError, match="列数"):
        edit(small(), "wordTable", 1, "甲\t乙\n丙")
    for rows, cols in ((0, 1), (1, 64), (999, 30)):
        with expected_error(ValueError):
            tb.dimensions(rows, cols)


def test_office_476_2_borders(client, expected_error):
    """表スタイルと回り込み、固定・自動・均等な列幅、行高、セルの配置と余白・文字方向・辺別の線種、色、網掛けを個別に変更できる。"""
    d = edit(
        small(),
        "tableStyle",
        "1",
        widths="25,35,45",
        style="TableGrid",
        layout="fixed",
        wrap="around",
        space=1,
        x=2,
        y=3,
    )
    assert "tableStyle" in roundtrip(client, d)["commands"]
    d = edit(
        d,
        "tableStyle",
        "1/A1:C1",
        headers=1,
        split=0,
        height=9,
        rule="exact",
        align="right",
        valign="bottom",
        direction="tbRl",
        padding="1,2,3,4",
        fill="FFF0AC",
        line="double",
        edges="bottom",
        weight=12,
        color="197654",
    )
    d = edit(d, "tableStyle", "1/A1", edges="left", line="dotted", weight=4, color="131313")
    native = Document(BytesIO(d.pkg.raw)).tables[0]
    assert [round(c.width.mm) for c in native.columns] == [25, 35, 45]
    assert not native.autofit and round(native.rows[0].height.mm) == 9
    t = d.tables[0]
    assert (
        w.attr(t.find("{*}tblPr/{*}tblStyle")) == "TableGrid"
        and w.attr(t.find("{*}tblPr/{*}tblpPr"), "tblpY") == "170"
    )
    row = t.find("{*}tr")
    assert w.on(row.find("{*}trPr/{*}tblHeader")) and w.on(row.find("{*}trPr/{*}cantSplit"))
    tc = row.find("{*}tc")
    assert tb.val(tc, "vAlign") == "bottom" and tb.val(tc, "textDirection") == "tbRl"
    assert w.attr(tc.find("{*}tcPr/{*}tcMar/{*}left"), "w") == "227"
    assert w.attr(tc.find("{*}tcPr/{*}shd"), "fill") == "FFF0AC"
    group = tc.find("{*}tcPr/{*}tcBorders")
    assert w.attr(group.find("{*}left")) == "dotted" and w.attr(group.find("{*}bottom")) == "double"
    assert w.attr(group.find("{*}bottom"), "sz") == "12" and w.attr(group.find("{*}bottom"), "color") == "197654"
    assert "回り込み" in d.paper("-")["source"] and "縦書き" in d.paper("-")["source"]
    d = edit(d, "tableStyle", "1", equal=1, layout="autofit", wrap="none", style="-", split=1, headers=0)
    native = Document(BytesIO(d.pkg.raw)).tables[0]
    assert native.autofit and all(round(c.width.mm) == 35 for c in native.columns)
    assert d.tables[0].find(".//{*}tblpPr") is None and d.tables[0].find(".//{*}cantSplit") is None
    for opts in (
        dict(style="未登録"),
        dict(widths="25,25"),
        dict(padding="1"),
        dict(fill="x"),
        dict(edges="outer"),
        dict(weight=144),
    ):
        with expected_error(ValueError):
            edit(opened(d.pkg.raw, "docx"), "tableStyle", "1", **opts)


def test_office_476_3_repeated_headers(client, expected_error):
    """見出し2行と縦横結合を3ページで繰り返し、行の分割可否、入れ子・段落、並べ替えと行追加後の計算フィールドを保持する。"""
    d = form_policy()
    assert "printPreview" in roundtrip(client, d)["commands"]
    assert len(d.tables) == 2 and len(d.tables[0].findall("{*}tr")) == 28
    assert fields(d)[0].display == "325"
    plan = d.paper("-")
    pdf = PdfReader(BytesIO(render(plan["pages"])))
    assert len(pdf.pages) == 3
    assert [len(p["tableRows"]) for p in plan["pages"]] == [10, 11, 8]
    for i, (page, number) in enumerate(zip(pdf.pages, (1, 10, 20), strict=True)):
        words = page.extract_text()
        assert all(term in words for term in ("部署", "申請金額", "数量", "単価", f"営業{number:02}"))
        assert plan["pages"][i]["tableRows"][0][2] == bool(i)
    assert "新幹線" in pdf.pages[0].extract_text() and "325" in pdf.pages[-1].extract_text()
    assert "一部" in d.paper("2:8")["source"]
    caption = next(i for i, s in d.lines.items() if s == "新幹線")
    picture = edit(d, "picture", caption, b64encode(png()).decode(), width=8, alt="切符")
    assert len(picture.paper("-")["pages"][0]["images"]) == 1
    d = opened(d.pkg.raw, "docx")
    d = manipulate(d, "A28", "insertRow")
    d = edit(d, "tableText", "1/B28", "5")
    d = edit(d, "tableText", "1/B29", action="refresh")
    assert fields(d)[0].display == "330" and contents(d)[0][0] == contents(d)[1][0] == "部署"
    for where, mode, reason in [
        ("B28", "formula", "空の段落"),
        ("B28", "refresh", "一つ"),
        ("B29", "set", "図やフィールド"),
    ]:
        with expected_error(ValueError, match=reason):
            edit(opened(d.pkg.raw, "docx"), "tableText", "1/" + where, "=SUM(ABOVE)", action=mode)
    previous = tb.Grid(d, d.tables[0])
    with expected_error(ValueError, match="同士"):
        text.solve(previous, previous.pick("B28"), "=SUM(BELOW)")
    with expected_error(ValueError, match="連続する数値"):
        text.solve(previous, previous.pick("A1"), "=SUM(LEFT)")
    assert not text.describe(d, {1})
    d = edit(d, "tableText", "1/B28", "補足", action="append")
    assert contents(d)[27][1] == "5\n補足"
    for region, key in (("B3:B4", "sort"), ("C3", "deleteColumn")):
        with expected_error(ValueError):
            manipulate(opened(d.pkg.raw, "docx"), region, key)
    with expected_error(ValueError, match="縦結合"):
        edit(d, "tableStyle", "1", headers=1)
    d = edit(small(), "tableStyle", "1", headers=1)
    d = manipulate(d, "B2:B3", "sort", numeric=1, desc=1)
    assert contents(d)[1][0] == "管理"
    d = manipulate(d, "A2:A3", "sort")
    assert contents(d)[1][0] == "営業"
    for expr, wanted in (
        ("=AVERAGE(ABOVE)", "7"),
        ("=COUNT(ABOVE)", "2"),
        ("=MIN(ABOVE)", "3"),
        ("=MAX(ABOVE)", "11"),
    ):
        grid = tb.Grid(d, d.tables[0])
        assert text.solve(grid, grid.pick("B1"), expr.replace("ABOVE", "BELOW")) == wanted
    with expected_error(ValueError, match="SUM"):
        text.solve(grid, grid.pick("B1"), "=外部参照")
    d = edit(d, "tableText", "1/C3", "長文" * 300)
    assert len(d.paper("-")["pages"]) > 1
    with expected_error(ValueError, match="改ページ"):
        edit(d, "tableStyle", "1", split=0).paper("-")
