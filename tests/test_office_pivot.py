"""ピボットをExcelと独立した読み手から見て、明細とキャッシュの対応を検査する。"""

from decimal import Decimal
from io import BytesIO

from lxml import etree as xml
from openpyxl import load_workbook

from packages.model.src.office_create import child, workbook
from packages.model.src.office_formula import BLANK, number
from packages.model.src.office_package import local, q
from packages.model.src.office_pivot import information, totals
from packages.model.src.office_workspace import book_analysis, changed, opened, project
from tests.office_fixtures import edit, files, modify, pivot_book, roundtrip


def grid(book, area):
    return book.projection("集計", area)


def pivot(book, **opts):
    return changed(
        book, "集計", dict(kind="pivot", target="1", value="", options={k: str(v) for k, v in opts.items()})
    )


def altered(book, kind, value="", **opts):
    return edit(book, "pivotFilter", 1, value, "集計", action=kind, **opts)


def copy(book):
    return opened(book.pkg.raw, "xlsx")


def test_office_466_1_pivots(client, expected_error):
    """同じテーブルを参照する二つの集計を一つのキャッシュで更新し、元範囲・行列・小計・総計・集計方法・並びと展開状態を編集できる。"""
    p = pivot_book()
    assert grid(p, "B4:B6") == [[3500], [3000], [6500]]
    assert grid(p, "B13:B15") == [[5000], [1500], [6500]]
    p = edit(p, "cell", "C4", 4, type="number")
    assert "newPivot" in roundtrip(client, p)["commands"]
    native = load_workbook(BytesIO(p.pkg.raw))["集計"]
    assert native["B4"].value == 4000 and native["B15"].value == 7000
    assert len(native._pivots) == 2 and {t.cacheId for t in native._pivots} == {1}
    assert all(t.cache.cacheSource.worksheetSource.name == "Travel" for t in native._pivots)
    assert len([k for k in files(p.pkg.raw) if "/pivotCacheDefinition" in k and k.endswith("xml")]) == 1
    for method, amount in (
        ("sum", 4000),
        ("count", 2),
        ("countNums", 2),
        ("average", 2000),
        ("max", 2000),
        ("min", 2000),
        ("product", 4000000),
    ):
        assert grid(pivot(copy(p), aggregate=method), "B4") == [[amount]]
    assert totals([BLANK], "sum") == BLANK and totals([BLANK], "count") == number(0)
    with expected_error(ValueError, match="集計方法"):
        totals([number(1)], "bad")
    for opts in (dict(row=0), dict(row=-1), dict(row="1,1"), dict(row=1, col=1), dict(row=1, col="2,3")):
        with expected_error(ValueError, match="軸|列は"):
            pivot(copy(p), **opts)
    shown = pivot(p, row="1,2", sort="descending", subtotal=1, label="金額")
    assert grid(shown, "A4:B6") == [["開発", 3000], ["4月", 3000], ["営業", 4000]]
    shown = pivot(shown, expanded=0, sort="ascending", rowGrandTotals=0)
    assert grid(shown, "A4:B6") == [["営業", 4000], ["開発", 3000], [None, None]]
    shown = pivot(shown, expanded=1, subtotal=0, rowGrandTotals=1)
    assert grid(shown, "B4:B6") == [[None], [2000], [2000]]
    shown = pivot(shown, row=1, col=2, subtotal=1)
    assert grid(shown, "B5:D7") == [[2000, 2000, 4000], [3000, None, 3000], [5000, 2000, 7000]]
    shown = pivot(shown, row=2, col=1, colGrandTotals=0)
    assert grid(shown, "A5:D5") == [["4月", 2000, 3000, None]]
    shown = pivot(shown, row=1, col=0, value=3, label="人数", area="A1:E3", source="明細")
    assert grid(shown, "B4:B6") == [[2], [1], [3]]
    shown = pivot(shown, area="Travel")
    assert grid(shown, "B6") == [[7]]
    for area in ("F1:G2", "A1:D4"):
        with expected_error(ValueError, match="見出し|項目数"):
            pivot(copy(p), area=area, source="明細")
    base = opened(workbook({"明細": [["分類", "数"], ["甲", 1]], "集計": [["既存"]]}), "xlsx")
    args = dict(
        kind="newPivot", target="A1", value="", options=dict(source="明細", area="A1:B2", row="1", value="2")
    )
    with expected_error(ValueError, match="空の集計先"):
        changed(base, "集計", args)
    args["target"] = "D1"
    other = changed(base, "集計", args)
    assert grid(other, "D2:E2") == [["甲", 1]]
    args["options"]["value"] = "1"
    with expected_error(ValueError, match="異なる列"):
        changed(other, "集計", args)


def selectors():
    book = pivot_book(True)
    pkg = book.pkg
    cache = pkg.edit(pkg.targets(pkg.main, "pivotCacheDefinition")[0])
    ns = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"
    ext = child(child(cache, "extLst"), "ext", uri="{725AE2AE-9491-48be-B2B4-4EB974FC3084}")
    xml.SubElement(ext, q(ns, "pivotCacheDefinition"), pivotCacheId="25")
    for kind, header in (("slicer", "部署"), ("timeline", "日付")):
        if kind == "timeline":
            ns = "http://schemas.microsoft.com/office/spreadsheetml/2010/11/main"
        tree = xml.Element(q(ns, kind + "CacheDefinition"), nsmap={None: ns}, name=kind, sourceName=header)
        link = child(tree, "pivotTables")
        for name in ("集計1", "集計2"):
            child(link, "pivotTable", name=name, tabId=2)
        if kind == "slicer":
            items = child(child(child(tree, "data"), "tabular", pivotCacheId=25), "items", count=2)
            child(items, "i", x=0, s=1)
            child(items, "i", x=1, s=1)
        else:
            state = child(tree, "state", pivotCacheId=25)
            child(state, "bounds", startDate="2026-01-01T00:00:00", endDate="2027-01-01T00:00:00")
        pkg.attach(
            pkg.main,
            "xl/" + kind + "Caches/" + kind + "Cache1.xml",
            tree,
            "application/vnd.ms-excel." + kind + "Cache+xml",
            "http://schemas.microsoft.com/office/2007/relationships/" + kind + "Cache",
        )
    return opened(pkg.save(), "xlsx")


def test_office_466_2_pivot_filters(client, expected_error):
    """年月と整数でグループ化し、比率・累計・式・表示形式・レポート抽出・スライサー・タイムラインと連動先を変更し、可視明細を確認できる。"""
    book = pivot_book(True)
    for method, total in (("percentOfTotal", 1), ("percentOfCol", 1), ("percentOfRow", 1), ("runTotal", 6500)):
        report = pivot(copy(book), show=method, numberFormat="0.00%")
        assert grid(report, "B6") == [[total]]
        if method == "runTotal":
            assert grid(report, "B4:B5") == [[3500], [6500]]
        if method == "percentOfTotal":
            assert grid(report, "B4") == [[Decimal(3500) / Decimal(6500)]]
            assert report.format_code(("集計", "B4")) == "0.00%"
    months = altered(copy(book), "months", column=6)
    assert "pivotFilter" in roundtrip(client, months)["commands"]
    assert grid(months, "A4:B7") == [["2026年", 6500], ["4月", 5000], ["5月", 1500], ["総計", 6500]]
    months = edit(months, "cell", "F4", 46508, type="number")
    assert grid(months, "A6:B6") == [["2027年", 1500]]
    with expected_error(ValueError, match="既に"):
        altered(months, "months", column=6)
    nums = altered(copy(book), "number", "1,4,2", column=3)
    assert grid(nums, "A4:B5") == [["1-2", 5000], ["3-4", 1500]]
    for bad in ("1,4,0", "4,1,2", "0,2,1.1"):
        with expected_error(ValueError, match="整数"):
            altered(copy(book), "number", bad, column=3)
    calculated = altered(copy(book), "calculated", "=金額*0.1", label="消費税")
    assert grid(calculated, "B6") == [[650]]
    assert grid(altered(calculated, "calculated", "=金額*0.08", label="消費税"), "B6") == [[520]]
    for bad in ("=A1", "=SUM(金額)", "=2", "=未定義"):
        with expected_error(ValueError, match="計算フィールド"):
            altered(copy(book), "calculated", bad, label="税額")
    by_month = altered(copy(book), "page", "4月", column=2)
    assert grid(by_month, "A1:B1") == [["月", "4月"]] and grid(by_month, "B6") == [[5000]]
    assert grid(altered(by_month, "page", "", column=2), "B6") == [[6500]]
    assert grid(altered(copy(book), "page", "3", column=3), "B5") == [[1500]]
    for col, item in ((1, "営業"), (2, "6月")):
        with expected_error(ValueError, match="項目|レポート"):
            altered(copy(book), "page", item, column=col)
    selection = selectors()
    detail = book_analysis(
        selection, "集計", dict(kind="pivotInfo", target="1", options={"column": "1", "item": "営業"})
    )
    assert "連動先 集計1、集計2" in detail["source"] and detail["shown"] == 2
    chosen = altered(selection, "slicer", "営業", column=1)
    assert grid(chosen, "B5") == [[3500]] and grid(chosen, "B15") == [[3500]]
    chosen = altered(chosen, "timeline", "2026-04-01,2026-04-30", column=6, links="集計2")
    assert grid(chosen, "B5") == [[3500]] and grid(chosen, "B14") == [[2000]]
    chosen = altered(chosen, "slicer", "開発", column=1, links="集計1")
    assert grid(chosen, "B5") == [[3000]] and grid(chosen, "B14") == [[5000]]
    chosen = altered(chosen, "timeline", "", column=6)
    assert grid(chosen, "B15") == [[6500]]
    for action, col, text, links in (
        ("timeline", 6, "2026-05-01,2026-04-01", ""),
        ("slicer", 1, "", "集計9"),
        ("slicer", 1, "役員", ""),
        ("timeline", 4, "", ""),
    ):
        with expected_error(ValueError, match="タイムライン|スライサー|連動先"):
            altered(copy(chosen), action, text, column=col, links=links)


def test_office_466_3_cache(client, expected_error):
    """明細の追記と削除で共有キャッシュを再構成し、再集計できない保存値を区別して、配布には選んだ集計値だけを残す。"""
    book = pivot_book()
    appended = edit(book, "table", "Travel", "人事\t6月\t2\t350", action="append")
    assert "pivotInfo" in roundtrip(client, appended)["commands"]
    assert grid(appended, "B7") == [[7200]] and grid(appended, "B16") == [[7200]]
    trimmed = edit(appended, "table", "Travel", action="delete")
    assert grid(trimmed, "B6") == [[6500]] and grid(trimmed, "B15") == [[6500]]
    assert all(
        "人事".encode() not in data and "6月".encode() not in data for data in files(trimmed.pkg.raw).values()
    )
    raw, meta = project(trimmed, "集計", "B6")
    assert meta["selected"] == 1 and any("pivotCache" in name for name in meta["excluded_parts"])
    assert load_workbook(BytesIO(raw)).active["A1"].value == 6500
    assert not any("pivot" in name or "営業".encode() in content for name, content in files(raw).items())
    stale = modify(trimmed.pkg.raw, "xl/worksheets/sheet2.xml", b"<v>6500</v>", b"<v>1</v>")
    pending = opened(stale, "xlsx")
    assert "保存済みの値のみ" in information(pending, "集計", 1, {})["status"]
    with expected_error(ValueError, match="再集計"):
        project(pending, "集計", "B6")
    checked = edit(pending, "recalculate", "1")
    assert grid(checked, "B6") == [[6500]] and "一致" in information(checked, "集計", 1, {})["status"]
    blocked = edit(trimmed, "cell", "A7", "配置済み", sheet="集計", type="text")
    with expected_error(ValueError, match="集計先"):
        edit(blocked, "table", "Travel", "人事\t6月\t2\t350", action="append")
    assert grid(opened(blocked.pkg.raw, "xlsx"), "A7") == [["配置済み"]]
    selected = altered(selectors(), "slicer", "営業", column=1)
    selected = edit(selected, "cell", "A2", "開発", type="text")
    with expected_error(ValueError, match="選択"):
        edit(selected, "cell", "A4", "開発", type="text")
    assert sum(local(n) == "pivotCacheDefinition" for n in selected.pkg.trees.values()) == 1
