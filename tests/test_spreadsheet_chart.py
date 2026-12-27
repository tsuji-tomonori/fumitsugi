"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""

import copy

from packages.frontend.src.web_app.native_tables import change_chart, chart_marker, collect, marker
from packages.model.src import spreadsheet_chart as charts
from packages.model.src import spreadsheet_pivot as pivot
from tests.test_spreadsheet_data_table import condition
from tests.test_spreadsheet_pivot import fixture


def chart_fixture():
    grid, cfg = fixture()
    grid.save_pivot(cfg)
    doc = grid.table["id"].split("/")[0]
    book = {
        "format_version": 1,
        "document": doc,
        "tables": [grid.table],
        "placements": [{"section": 1, "table": grid.table["id"]}],
    }
    fields = charts.fields(
        book, {"table": grid.table["id"], "sheet": grid.sheet["id"], "pivot": cfg["id"], "scope": "all"}
    )
    conf = {
        "id": doc + "/chart1",
        "table": grid.table["id"],
        "sheet": grid.sheet["id"],
        "range": None,
        "named": None,
        "pivot": cfg["id"],
        "kind": "bar",
        "orientation": "columns",
        "scope": "all",
        "category": fields[0][0],
        "series": [
            {
                "field": fields[1][0],
                "name": "部署別合計",
                "color": "#2458b8",
                "stroke": "solid",
                "marker": "circle",
            }
        ],
        "title": "売上",
        "alt": "部署別の売上",
        "x_label": "部署",
        "y_label": "金額",
        "unit": "円",
        "x_min": None,
        "x_max": None,
        "y_min": None,
        "y_max": None,
        "legend": True,
        "labels": True,
        "width": 640,
        "height": 360,
    }
    return grid, book, conf, cfg


def test_chart_pivot_filter_updates_exact_series_and_drawn_points():
    """部署別の棒は3,500円・3,000円から4,000円・3,000円に更新される。部署名をそのまま表示し、保存済みの系列も開ける。"""
    grid, book, conf, cfg = chart_fixture()
    old = copy.deepcopy(book)
    first = charts.observation(book, conf)
    assert [r["values"] for r in first["items"]] == [[3500], [3000]]
    by_product = copy.deepcopy(book)
    sheet = by_product["tables"][0]["sheets"][0]
    pivot_view = sheet["pivot_views"][0]
    pivot_view["columns"] = [{"column": sheet["columns"][1]["id"], "group": "value", "direction": "asc"}]
    pivot_view["column_depth"] = 1
    field = "p:text:A / 合計 E 金額"
    assert (field, "A / 合計 E 金額") in charts.fields(by_product, conf)
    by_a = conf | {"series": [conf["series"][0] | {"field": field}]}
    assert charts.compute(by_product, by_a)["items"][0]["values"] == [1000]
    assert [label for tag, _, label in first["geometry"]["shapes"] if tag == "rect"] == [
        "部署別合計 / 営業: 3500 円",
        "部署別合計 / 総務: 3000 円",
    ]
    grid.select(1, 3)
    grid.write("1500", kind="number")
    book["tables"][0] = grid.table
    second = charts.observation(book, conf)
    assert [r["values"] for r in second["items"]] == [[4000], [3000]]
    assert first["geometry"] != second["geometry"]
    assert [r["values"] for r in charts.observation(old, conf)["items"]] == [[3500], [3000]]
    grid.filter_named(cfg["table"], condition(grid, "contains", text="営"))
    book["tables"][0] = grid.table
    assert len(charts.compute(book, conf)["items"]) == 2
    assert len(charts.compute(book, conf | {"scope": "visible"})["items"]) == 1
    grid.filter_named(cfg["table"], condition(grid, "contains", text="不明"))
    book["tables"][0] = grid.table
    assert "ありません" in charts.observation(book, conf | {"scope": "visible"})["error"]


def test_chart_seven_kinds_and_missing_not_zero():
    """七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。"""
    grid, book, conf, cfg = chart_fixture()
    columns = [c["id"] for c in grid.sheet["columns"]]
    base = conf | {
        "pivot": None,
        "named": cfg["table"],
        "category": columns[1],
        "series": [conf["series"][0] | {"field": columns[4]}],
    }
    for kind, tag in (
        ("bar", "rect"),
        ("horizontal", "rect"),
        ("stacked", "rect"),
        ("line", "line"),
        ("pie", "path"),
        ("area", "polygon"),
        ("scatter", "circle"),
    ):
        current = base | {"kind": kind}
        if kind == "scatter":
            current["category"] = columns[3]
        observed = charts.observation(book, current)
        assert not observed["error"]
        assert any(shape[0] == tag for shape in observed["geometry"]["shapes"])
        assert len(observed["items"]) == 3
    grid.select(2, 3)
    grid.write("", kind="text")
    grid.select(3, 3)
    grid.write("0", kind="number")
    book["tables"][0] = grid.table
    current = base | {"series": [conf["series"][0] | {"field": columns[3]}], "kind": "line"}
    points = charts.compute(book, current)["items"]
    assert [r["values"][0] for r in points] == [1000, None, 0]
    assert len([x for x in charts.observation(book, current)["geometry"]["shapes"] if x[0] == "circle"]) == 2
    grid.select(3, 3)
    grid.write("-1", kind="number")
    book["tables"][0] = grid.table
    assert "負値" in charts.observation(book, current | {"kind": "pie"})["error"]
    assert (
        charts.observation(
            book,
            current
            | {
                "kind": "stacked",
                "series": [
                    *current["series"],
                    conf["series"][0]
                    | {"field": columns[4], "name": "金額", "marker": "square", "stroke": "dash"},
                ],
            },
        )["error"]
        is None
    )
    raw = base | {"named": None, "range": pivot.address_range(grid.sheet, (0, 3, 0, 4)), "orientation": "rows"}
    fs = charts.fields(book, raw)
    raw.update(category=fs[0][0], series=[conf["series"][0] | {"field": fs[1][0]}])
    assert charts.compute(book, raw)["warnings"]


def test_chart_body_reference_move_duplicate_delete_preserves_table(expected_error):
    """グラフだけを本文で移動・複製・削除し、表の参照・元セル・コードブロックを保持する。"""
    _, book, conf, _ = chart_fixture()
    book["chart_views"] = [conf]
    original = copy.deepcopy(book["tables"])
    source = "## 最初\n前\n" + marker(book["tables"][0]["id"]) + "\n" + chart_marker(conf["id"]) + "\n## 次\n後"
    sections, packed = collect(source, book, book["document"])
    assert packed["chart_placements"] == [{"section": 1, "chart": conf["id"]}]
    moved, body = change_chart(source, book, conf["id"], "move", len(source))
    _, packed = collect(moved, body, book["document"])
    assert packed["chart_placements"] == [{"section": 2, "chart": conf["id"]}]
    duplicated, body = change_chart(moved, body, conf["id"], "duplicate")
    _, packed = collect(duplicated, body, book["document"])
    assert len(packed["chart_placements"]) == 2
    deleted, body = change_chart(duplicated, body, conf["id"], "delete")
    _, packed = collect(deleted, body, book["document"])
    assert packed["tables"] == original
    assert packed["removed_charts"] == [conf["id"]]
    assert len(packed["chart_views"]) == 1
    with expected_error(ValueError):
        collect(source, book | {"chart_views": []}, book["document"])
    with expected_error(ValueError):
        collect(source + "\n" + chart_marker(conf["id"]), book, book["document"])


def test_chart_settings_and_invalid_resources(expected_error, monkeypatch):
    """色・軸・サイズ・参照・系列数・データなしを検証し、誤った値を図形として表示しない。"""
    grid, book, conf, cfg = chart_fixture()
    for changed in (
        {"kind": "unknown"},
        {"scope": "unknown"},
        {"range": pivot.address_range(grid.sheet, (0, 3, 0, 4))},
        {"title": ""},
        {"alt": "a" * 501},
        {"width": 100},
        {"series": []},
        {"series": [conf["series"][0] | {"name": ""}]},
        {"series": [conf["series"][0] | {"color": "url(x)"}]},
        {"series": conf["series"] * 2},
        {"category": ""},
        {"category": conf["series"][0]["field"]},
        {"x_min": 1},
        {"kind": "pie", "y_min": 1},
        {"y_min": 2, "y_max": 1},
        {"kind": "pie", "series": [*conf["series"], conf["series"][0] | {"field": "other"}]},
    ):
        with expected_error(ValueError):
            charts.validate(conf | changed)
    assert charts.observation(book, conf | {"table": book["document"] + "/missing"})["error"]
    assert charts.observation(book, conf | {"sheet": "missing"})["error"]
    assert charts.observation(book, conf | {"pivot": "missing"})["error"]
    assert charts.observation(book, conf | {"category": "missing"})["error"]
    assert charts.observation(book, conf | {"y_max": 1})["error"]
    with monkeypatch.context() as change:
        change.setattr(charts, "POINTS", 1)
        assert charts.observation(book, conf)["error"]


def test_chart_sparse_axis_and_invalid_pivot_output():
    """散布図の欠測X・ゼロ円・単一円・軸外・集計失敗とマーカー形の違いを確認する。"""
    grid, book, conf, cfg = chart_fixture()
    cols = [c["id"] for c in grid.sheet["columns"]]
    base = conf | {
        "pivot": None,
        "named": cfg["table"],
        "category": cols[3],
        "series": [conf["series"][0] | {"field": cols[4], "marker": "square"}],
        "kind": "scatter",
    }
    changed = copy.deepcopy(book)
    g = grid
    g.select(1, 3)
    g.write("不明", kind="text")
    g.select(2, 3)
    g.write("", kind="text")
    changed["tables"][0] = g.table
    result = charts.compute(changed, base)
    assert len(result["items"]) == 1 and result["warnings"]
    assert charts.observation(changed, base)["geometry"]["shapes"]
    assert charts.observation(changed, base | {"x_max": 1})["error"]
    assert charts.observation(changed, base | {"x_min": 3000})["error"]
    direct = base | {
        "kind": "pie",
        "category": cols[1],
        "series": [base["series"][0] | {"field": cols[3]}],
        "labels": False,
    }
    assert any(tag == "circle" for tag, _, _ in charts.observation(changed, direct)["geometry"]["shapes"])
    g.select(3, 3)
    g.write("0", kind="number")
    changed["tables"][0] = g.table
    assert "合計が0" in charts.observation(changed, direct)["error"]
    assert charts.observation(changed, direct | {"kind": "bar"})["error"] is None
    assert charts.caption({"kind": "blank", "value": None}) == "空欄"
    assert charts.caption({"kind": "blank", "value": None, "empty": True}) == "該当なし"
    invalid = copy.deepcopy(book)
    invalid["tables"][0]["sheets"][0]["pivot_views"][0]["destination"]["row"] = invalid["tables"][0]["sheets"][0][
        "rows"
    ][0]["id"]
    assert "集計を更新" in charts.observation(invalid, conf)["error"]


def test_horizontal_chart_long_category_layout_and_export():
    """長い日本語の横棒項目名を描画領域に収め、完全値・元明細・系列色を保持する。"""
    from packages.model.src import spreadsheet_export as export

    grid, book, conf, cfg = chart_fixture()
    label = "長い日本語の品質保証部門選択肢分類名前を確認する"
    grid.select(1, 1)
    grid.write(label, kind="text")
    book["tables"][0] = grid.table
    columns = [c["id"] for c in grid.sheet["columns"]]
    graph = conf | {
        "kind": "horizontal",
        "named": cfg["table"],
        "pivot": None,
        "category": columns[1],
        "series": [conf["series"][0] | {"field": columns[4], "color": "#bc4a1a"}],
    }
    book["chart_views"] = [graph]
    before = copy.deepcopy(book)
    observed = charts.observation(book, graph)
    assert not observed["error"]
    assert [r["label"] for r in observed["items"]] == [label, "C", "B"]
    assert [r["values"] for r in observed["items"]] == [[1000], [3000], [2500]]
    shapes = observed["geometry"]["shapes"]
    [(attrs, display)] = [
        (attrs, text) for tag, attrs, text in shapes if tag == "text" and attrs.get("aria-label") == label
    ]
    assert display.endswith("…") and label.startswith(display[:-1])
    assert int(attrs["x"]) - len(display) * int(attrs["font-size"]) >= 30
    assert any(tag == "text" and text == "B" and "aria-label" not in attrs for tag, attrs, text in shapes)
    assert any(tag == "rect" and attrs["fill"] == "#bc4a1a" and label in text for tag, attrs, text in shapes)
    projected = export.projection(book, grid.table["id"], grid.sheet["id"], "A1:R20", include_charts=True)
    assert len(projected["charts"]) == 1
    assert label.encode() in export.csv_bytes(projected, "utf-8-sig", ",")
    from xml.etree import ElementTree as ET

    root = ET.fromstring(export.svg_bytes(projected["charts"][0]))
    ns = {"s": "http://www.w3.org/2000/svg"}
    assert any(node.get("aria-label") == label for node in root.findall("s:text", ns))
    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))
    assert book == before
