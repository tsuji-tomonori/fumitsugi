"""公開表の出力範囲、実Excel往復、CSV注入防止、画像・印刷の純境界を独立照合する。"""

import copy
import csv
import io
import zipfile
from xml.etree import ElementTree as ET

from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src import spreadsheet_chart as chart_engine
from packages.model.src import spreadsheet_data_table as data_engine
from packages.model.src import spreadsheet_export as exp
from packages.model.src import spreadsheet_import as imp
from tests.test_spreadsheet_chart import chart_fixture

DOC = "a" * 32


def book_fixture():
    g = Grid(new_table(DOC, "出力表", 8, 5))
    g.sheet_rename("可視")
    source = g.sheet["id"]
    for r, c, value, kind in (
        (0, 0, "見出し", "text"),
        (0, 1, "金額", "text"),
        (0, 3, "参照", "text"),
        (1, 0, "=1+2", "text"),
        (1, 1, "4", "number"),
        (2, 0, "秘密行", "text"),
        (2, 1, "777", "number"),
        (1, 2, "秘密列", "text"),
        (3, 0, "改行\nカンマ,あり", "text"),
        (3, 1, "5", "number"),
        (4, 1, "=SUM(B2,B4)", "formula"),
        (1, 3, "=B3", "formula"),
        (3, 3, "=E7", "formula"),
        (6, 4, "99", "number"),
        (5, 0, "結合の原文", "text"),
        (6, 0, "2024-02-29", "date"),
    ):
        g.select(r, c)
        g.write(value, kind=kind)
    g.select(1, 1)
    g.format(
        {
            "font": "serif",
            "foreground": "#334455",
            "background": "#ddeeff",
            "bold": True,
            "number_format": "currency:JPY:2",
        }
    )
    g.borders("bottom", {"line": "double", "width": 3, "color": "#123456"})
    g.sheet_add("別資料", 3, 3)
    other = g.sheet["id"]
    g.select(0, 0)
    g.write("50", kind="number")
    g.sheet_hide(True)
    g.choose_sheet(0)
    g.select(4, 3)
    g.write("='別資料'!A1", kind="formula")
    # 表示制御は入力データとは独立。式の確定値を維持したまま列・行を隠す。
    g.sheet["rows"][2]["hidden"] = True
    g.sheet["columns"][2]["hidden"] = True
    g.sheet["merges"] = [{"first_row": "r6", "last_row": "r6", "first_column": "c1", "last_column": "c2"}]
    g.sheet["columns"][0]["size"] = 117
    g.sheet["rows"][0]["size"] = 24
    return (
        {
            "format_version": 1,
            "document": DOC,
            "tables": [g.table],
            "placements": [{"section": 1, "table": g.table["id"]}],
        },
        g.table["id"],
        source,
        other,
    )


def test_spreadsheet_export_visible_projection_and_formula_scope(expected_error):
    """非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。"""
    b, tid, sid, hidden = book_fixture()
    prior = copy.deepcopy(b)
    p = exp.projection(b, tid, sid, "A1:D7", columns=[0, 1, 3])
    assert p["rows"] == [0, 1, 3, 4, 5, 6] and p["columns"] == [0, 1, 3]
    assert p["cells"][(3, 1)]["formula"] == "=SUM(B2,B3)"
    assert p["cells"][(3, 1)]["input"]["value"] == 9
    for loc, expected in (((1, 2), 777), ((2, 2), 99), ((3, 2), 50)):
        assert p["cells"][loc]["input"]["value"] == expected and "formula" not in p["cells"][loc]
    assert "秘密行" not in str(p) and "秘密列" not in str(p)
    assert p["merges"] == [(4, 4, 0, 1)]
    assert exp.projection(b, tid, sid, "A1:D7", preserve_formulas=False)["cells"][(3, 1)].get("formula") is None
    assert b == prior
    with expected_error(ValueError):
        exp.projection(b, tid, hidden, "A1")
    for area, cols in (
        ("A1:Z2", None),
        ("C1:C2", None),
        ("A1:D2", [3, 0]),
        ("A1:D2", [0, 0]),
        ("A1:D2", [4]),
        ("A1:D2", []),
    ):
        with expected_error(ValueError):
            exp.projection(b, tid, sid, area, cols)
    assert exp.formula_for_range("=SUM(A1:B2)", {0: 0, 1: 1}, {0: 0, 1: 1}) == "=SUM(A1:B2)"
    with expected_error(ValueError):
        exp.formula_for_range("=SUM(A1:A3)", {0: 0, 2: 1}, {0: 0})


def test_spreadsheet_export_excel_roundtrip_csv_injection(expected_error):
    """xlsxの値・対応式・型・色・罫線・結合・寸法を実再読込しCSVの文字注入だけを防ぐ。"""
    b, tid, sid, _ = book_fixture()
    p = exp.projection(b, tid, sid, "A1:D7")
    raw = exp.xlsx_bytes(p)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        assert set(archive.namelist()) == {
            "[Content_Types].xml",
            "_rels/.rels",
            "xl/workbook.xml",
            "xl/_rels/workbook.xml.rels",
            "xl/worksheets/sheet1.xml",
            "xl/styles.xml",
        }
        ns = "{" + exp.NS + "}"
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        a2 = next(v for v in sheet.iter(ns + "c") if v.get("r") == "A2")
        assert a2.get("t") == "inlineStr" and a2.find(ns + "f") is None
    parsed = imp.Xlsx(raw).preview("可視", "A1:C6")
    assert not parsed["blocked"]
    data = imp.accepted(parsed, True)
    index = {(c["row"], c["column"]): c for c in data["cells"]}
    assert index[("r2", "c1")]["input"]["value"] == "=1+2"
    assert index[("r4", "c2")]["formula"] == "=SUM(B2,B3)"
    assert index[("r4", "c2")]["result"]["value"] == 9
    assert index[("r6", "c1")]["input"] == {"kind": "date", "value": "2024-02-29"}
    style = index[("r2", "c2")]["style"]
    assert style["font"] == "serif" and style["bold"] and style["number_format"] == "currency:JPY:2"
    assert style["borders"]["bottom"] == {"line": "double", "width": 3, "color": "#123456"}
    assert style["foreground"] == "#334455" and style["background"] == "#ddeeff"
    assert data["merges"] == [{"first_row": "r5", "last_row": "r5", "first_column": "c1", "last_column": "c2"}]
    assert data["columns"][0]["size"] == 117 and data["rows"][0]["size"] == 24
    for encoding in ("utf-8-sig", "cp932"):
        for delim in (",", ";", "\t"):
            text = exp.csv_bytes(p, encoding, delim).decode(encoding)
            records = list(csv.reader(io.StringIO(text), delimiter=delim))
            assert records[1][0] == "'=1+2"
            assert records[2][0] == "改行\nカンマ,あり"
            assert records[3][1] == "9"
            assert "秘密" not in text
    for value in ("+1+2", "-1+2", "@SUM(A1)", "\t=1", "\ufeff=1", "＝SUM(A1)"):
        assert exp.csv_safe({"kind": "text", "value": value}) == "'" + value
    assert exp.csv_safe({"kind": "number", "value": -12}) == "-12"
    assert exp.csv_safe({"kind": "boolean", "value": False}) == "FALSE"
    with expected_error(ValueError):
        exp.csv_safe({"kind": "text", "value": "A\x00B"})
    invalid = p | {"cells": {(0, 0): {"input": {"kind": "text", "value": "😀"}}}}
    with expected_error(ValueError):
        exp.csv_bytes(invalid, "cp932", ",")
    invalid = p | {"cells": {(0, 0): {"input": {"kind": "text", "value": "\x00"}}}}
    with expected_error(ValueError):
        exp.xlsx_bytes(invalid)


def test_spreadsheet_export_pivot_chart_scope_and_image(expected_error):
    """集計・画像を実データから生成し、選択外や非表示参照のデータを含めない。"""
    g, b, chart, cfg = chart_fixture()
    b["chart_views"] = [chart]
    p = exp.projection(b, g.table["id"], g.sheet["id"], "A1:R20", include_pivots=True, include_charts=True)
    assert any("集計値" in msg for msg in p["issues"])
    assert p["charts"] and p["cells"][(9, 1)]["input"]["value"] == 3500
    svg = exp.svg_bytes(p["charts"][0])
    assert b"3500" in svg and b"3000" in svg and b"<svg" in svg and b"script" not in svg
    without = exp.projection(b, g.table["id"], g.sheet["id"], "A1:E5", include_pivots=True, include_charts=False)
    assert not without["charts"]
    prior = copy.deepcopy(b)
    hidden = copy.deepcopy(b)
    hidden["tables"][0]["sheets"][0]["rows"][1]["hidden"] = True
    excluded = exp.projection(
        hidden, g.table["id"], g.sheet["id"], "A1:R20", include_pivots=True, include_charts=True
    )
    assert not excluded["charts"]
    assert not any("集計値のみ" in m for m in excluded["issues"])
    bad = p["charts"][0] | {"geometry": {"width": 1, "height": 1, "shapes": [("script", {}, "x")]}}
    with expected_error(ValueError):
        exp.svg_bytes(bad)
    bad = p["charts"][0] | {
        "geometry": {"width": 1, "height": 1, "shapes": [("rect", {"onload": "alert(1)"}, "x")]}
    }
    with expected_error(ValueError):
        exp.svg_bytes(bad)
    assert b == prior


def test_spreadsheet_export_print_plan_and_errors(expected_error):
    """用紙実寸・余白・見出しの繰り返し・結合分断拒否と表示値を保持する。"""
    b, tid, sid, _ = book_fixture()
    p = exp.projection(b, tid, sid, "A1:D7")
    pages = exp.print_pages(p, "A4", "landscape", 12, True, [3], True)
    assert pages["width_mm"] == 273 and pages["height_mm"] == 186
    assert pages["pages"] == [[0, 1, 2], [0, 3, 4, 5]]
    assert exp.text_at(p, 0, 0) == "見出し" and exp.text_at(p, 1, 1) == "¥4.00"
    assert exp.print_pages(p, "Letter", "portrait", 5, True, [], False)["pages"] == [[0, 1, 2, 3, 4, 5]]
    for args in (
        ("B4", "portrait", 10, True, [], True),
        ("A4", "horizontal", 10, True, [], True),
        ("A4", "portrait", 0, True, [], True),
        ("A4", "portrait", 31, True, [], True),
        ("A4", "portrait", 10, True, [0], True),
        ("A4", "portrait", 10, True, [2, 2], True),
    ):
        with expected_error(ValueError):
            exp.print_pages(p, *args)
    wide = p | {"column_sizes": [1000, 200, 200]}
    with expected_error(ValueError):
        exp.print_pages(wide, "A4", "portrait", 10, False, [], False)
    merged = p | {"merges": [(2, 4, 0, 1)]}
    with expected_error(ValueError):
        exp.print_pages(merged, "A4", "portrait", 10, True, [3], False)
    header = p | {"merges": [(0, 1, 0, 1)]}
    with expected_error(ValueError):
        exp.print_pages(header, "A4", "portrait", 10, True, [], True)


def test_spreadsheet_export_styles_values_and_boundaries(expected_error):
    """全表示型・日付時刻・罫線線種・配置の書式を実Excelで保持し、非対応の損失を明示する。"""
    b, tid, sid, _ = book_fixture()
    with expected_error(ValueError):
        exp.projection(b, "unknown", sid, "A1")
    source = b["tables"][0]["sheets"][0]
    source["name"] = "長" * 33 + "[]"
    p = exp.projection(b, tid, sid, "A6:A7")
    assert "シート名" in str(p["issues"]) and "結合を解除" in str(p["issues"])
    assert exp.excel_sheet_name("'???'") == "___"
    assert exp.safe_source({"hidden": True}, (0, 0, 0, 0)) is False
    for code, expected in (
        (None, None),
        ("text", "@"),
        ("integer", "0"),
        ("group:3", "#,##0.000"),
        ("percent:1", "0.0%"),
        ("decimal:2", "0.00"),
        ("currency:EUR:1", "€#,##0.0"),
        ("nonsense", None),
        ("decimal:99", None),
    ):
        assert exp.excel_format(code) == expected
    for kind, width, expected in (
        ("solid", 1, "thin"),
        ("solid", 2, "medium"),
        ("solid", 6, "thick"),
        ("dashed", 1, "dashed"),
        ("dashed", 2, "mediumDashed"),
        ("dotted", 1, "dotted"),
    ):
        assert exp.border_style({"line": kind, "width": width}) == expected
    # 個別値と表示属性を独立に組み立て、スタイル共有・型保存も実再読込で照合する。
    data = {
        "sheet": "型確認",
        "table": "表",
        "rows": [0, 1],
        "columns": [0, 1, 2, 3],
        "column_sizes": [None, 117, None, None],
        "row_sizes": [None, 30],
        "merges": [],
        "charts": [],
        "cells": {
            (0, 0): {
                "input": {"kind": "time", "value": "12:30:00"},
                "style": {
                    "number_format": "time",
                    "alignment": "right",
                    "vertical": "middle",
                    "wrap": True,
                    "indent": 2,
                },
            },
            (0, 1): {
                "input": {"kind": "datetime", "value": "2026-01-01T12:00:00"},
                "style": {
                    "number_format": "datetime",
                    "font_size": 14,
                    "italic": True,
                    "underline": True,
                    "strikethrough": True,
                    "font": "mono",
                    "borders": {"diagonal_up": {"line": "dotted", "width": 1, "color": "#333333"}},
                },
            },
            (0, 2): {"input": {"kind": "boolean", "value": True}},
            (0, 3): {"input": {"kind": "error", "value": "#N/A"}},
            (1, 0): {"input": {"kind": "blank", "value": None}, "style": {"background": "#112233"}},
            (1, 1): {"input": {"kind": "text", "value": "abc"}, "formula": '="abc"'},
            (1, 2): {"input": {"kind": "number", "value": 5}, "style": {"number_format": "integer"}},
            (1, 3): {"input": {"kind": "number", "value": 7}, "style": {"number_format": "integer"}},
        },
    }
    parsed = imp.Xlsx(exp.xlsx_bytes(data)).preview("型確認", "A1:D2")
    actual = imp.accepted(parsed, True)
    cells = {(v["row"], v["column"]): v for v in actual["cells"]}
    assert cells[("r1", "c1")]["input"]["value"] == "12:30:00"
    assert cells[("r1", "c1")]["style"]["vertical"] == "middle"
    assert cells[("r1", "c2")]["input"]["value"] == "2026-01-01T12:00:00"
    assert cells[("r1", "c2")]["style"]["font"] == "mono"
    assert cells[("r1", "c3")]["input"]["value"] is True
    assert cells[("r1", "c4")]["input"]["kind"] == "error"
    assert cells[("r2", "c1")]["input"]["kind"] == "blank"
    assert cells[("r2", "c2")]["result"]["value"] == "abc"
    assert exp.excel_serial({"kind": "date", "value": "1900-02-28"}) == 59
    assert exp.excel_serial({"kind": "date", "value": "1900-03-01"}) == 61
    assert exp.excel_serial({"kind": "datetime", "value": "1900-03-01T12:00:00"}) == 61.5
    with expected_error(ValueError):
        exp.csv_bytes(data, "ascii", ",")


def test_spreadsheet_export_chart_scope_boundaries():
    """明細型・指定範囲の画像、未対応/失効元/別シート集計の拒否を確認する。"""
    g, b, chart, cfg = chart_fixture()
    sheet = g.sheet
    direct = chart | {"pivot": None, "named": cfg["table"]}
    # 書式・フィルタを含む同一表の直接参照では範囲全体が表示選択に必要。
    fields = chart_engine.fields(b, direct)
    direct = direct | {"category": fields[0][0], "series": [chart["series"][0] | {"field": fields[-1][0]}]}
    bounds = data_engine.bounds(sheet, data_engine.table(sheet, cfg["table"]))
    selected = exp.positions(bounds)
    assert exp.chart_scope(g.table, sheet, direct, selected)
    assert not exp.chart_scope(g.table, sheet, direct | {"sheet": "does-not-exist"}, selected)
    assert not exp.chart_scope(g.table, sheet, chart | {"pivot": "unknown"}, selected)
    raw = direct | {"named": None, "range": exp.pivots.address_range(sheet, bounds)}
    assert exp.chart_scope(g.table, sheet, raw, selected)
    assert not exp.chart_scope(g.table, sheet, raw, set())
    b["chart_views"] = [chart | {"sheet": "different"}, direct | {"category": "missing"}]
    projected = exp.projection(b, g.table["id"], sheet["id"], "A1:E4", include_charts=True)
    assert "除外" in str(projected["issues"]) and not projected["charts"]


def browser_fixture():
    b, _, _, _ = book_fixture()
    b["tables"][0]["id"] = DOC + "/export1"
    b["placements"][0]["table"] = b["tables"][0]["id"]
    b["tables"][0]["sheets"][0]["cells"].append(
        {
            "row": "r5",
            "column": "c1",
            "input": {
                "kind": "text",
                "value": "長い日本語の印刷検証。"
                + "途中の文字も欠落せず確認します。" * 6
                + "最後まで印刷されます。",
            },
        }
    )
    g, _, chart, _ = chart_fixture()
    g.table["id"] = DOC + "/export2"
    b["tables"].append(g.table)
    b["placements"].append({"section": 1, "table": g.table["id"]})
    chart["table"] = g.table["id"]
    chart["id"] = DOC + "/chart-export"
    b["chart_views"] = [chart]
    b["chart_placements"] = [{"section": 1, "chart": chart["id"]}]
    return b


def canonical_fixture(book):
    import re

    values = {}

    def normalize(v):
        if isinstance(v, dict):
            return {k: normalize(value) for k, value in sorted(v.items())}
        if isinstance(v, list):
            return [normalize(value) for value in v]
        if isinstance(v, str) and (found := re.fullmatch(r"(s|range|pivot)[0-9a-f]{32}", v)):
            return values.setdefault(v, found[1] + str(len(values) + 1))
        return v

    return normalize(book)


def test_spreadsheet_export_browser_fixture_exact():
    """ブラウザーの日本語PDF・式・秘密行/列・画像原本が純fixtureと同じ構造・値であることを確認する。"""
    import json
    from pathlib import Path

    recorded = json.loads(Path("tests/e2e/native_export_fixture.json").read_text())
    assert canonical_fixture(recorded) == canonical_fixture(browser_fixture())


def test_spreadsheet_export_preflight_independent_formats(expected_error):
    """出力不能の文字を事前に形式別に知らせ、他形式と修正後の正規値・原本を保つ。"""
    book, tid, sid, _ = book_fixture()
    source = copy.deepcopy(book)
    p = exp.projection(book, tid, sid, "A1:B2")
    assert exp.export_failures(p, "cp932", ",") == {}
    emoji = p | {"cells": {(0, 0): {"input": {"kind": "text", "value": "確認😀"}}}}
    before = copy.deepcopy(emoji)
    failures = exp.export_failures(emoji, "cp932", ",")
    assert set(failures) == {"csv"} and "UTF-8" in failures["csv"]
    with expected_error(ValueError, match="UTF-8"):
        exp.csv_bytes(emoji, "cp932", ",")
    assert "確認😀" in exp.csv_bytes(emoji, "utf-8-sig", ",").decode("utf-8-sig")
    with zipfile.ZipFile(io.BytesIO(exp.xlsx_bytes(emoji))) as archive:
        assert "確認😀".encode() in archive.read("xl/worksheets/sheet1.xml")
    assert exp.export_failures(emoji, "utf-8-sig", ",") == {}
    assert emoji == before
    control = p | {"cells": {(0, 0): {"input": {"kind": "text", "value": "A\x01B"}}}}
    before = copy.deepcopy(control)
    failures = exp.export_failures(control, "utf-8-sig", ",")
    assert set(failures) == {"xlsx"} and "Excel XML" in failures["xlsx"]
    with expected_error(ValueError, match="Excel XML"):
        exp.xlsx_bytes(control)
    assert b"A\x01B" in exp.csv_bytes(control, "utf-8-sig", ",")
    assert control == before
    # 式のリテラルの禁止文字も、結果が数値でも壊れたXMLとして出さない。
    formula = p | {"cells": {(0, 0): {"input": {"kind": "number", "value": 1}, "formula": '=LEN("\x01")'}}}
    assert set(exp.export_failures(formula, "utf-8-sig", ",")) == {"xlsx"}
    with expected_error(ValueError, match="Excel XML"):
        exp.xlsx_bytes(formula)
    both = p | {"cells": {(0, 0): {"input": {"kind": "text", "value": "A\x00B"}}}}
    assert set(exp.export_failures(both, "utf-8-sig", ",")) == {"xlsx", "csv"}
    fixed = p | {
        "cells": {
            (0, 0): {"input": {"kind": "text", "value": "確認"}},
            (1, 0): {"input": {"kind": "number", "value": -12.5}},
            (1, 1): {"input": {"kind": "text", "value": "=1+2"}},
        }
    }
    assert exp.export_failures(fixed, "cp932", ",") == {}
    csv_value = exp.csv_bytes(fixed, "cp932", ",").decode("cp932")
    assert "確認" in csv_value and "-12.5" in csv_value and "'=1+2" in csv_value
    with zipfile.ZipFile(io.BytesIO(exp.xlsx_bytes(fixed))) as archive:
        xml = archive.read("xl/worksheets/sheet1.xml")
        assert b"<v>-12.5</v>" in xml and b"=1+2" in xml and b"<f>" not in xml
    assert book == source


def test_spreadsheet_export_physical_page_partition(expected_error):
    """紙面の実測高から手動・自動改ページ、結合・見出し・グラフを一つの計画で欠落なく確定する。"""
    projected = {"rows": list(range(6)), "merges": [(2, 3, 0, 1)], "charts": [{"id": "A"}, {"id": "B"}]}
    # 100mm -> printable ~374px, overhead 50px -> 323px.
    manual = {"height_mm": 100, "repeat": True, "pages": [[0, 1, 2, 3], [0, 4, 5]]}
    before = copy.deepcopy((projected, manual))
    plan = exp.physical_pages(projected, manual, [30, 180, 70, 70, 150, 150], [100, 190], 50)
    assert plan["pages"] == [[0, 1], [0, 2, 3], [0, 4], [0, 5], [0]]
    assert plan["chart_pages"] == [[], [], [], [0], [1]]
    assert (projected, manual) == before
    budget = exp.printable_height(manual) - 50
    assert all(
        sum([30, 180, 70, 70, 150, 150][r] for r in rows) + sum([100, 190][i] for i in charts) <= budget
        for rows, charts in zip(plan["pages"], plan["chart_pages"])
    )
    no_repeat = {"height_mm": 100, "repeat": False, "pages": [list(range(6))]}
    one = exp.physical_pages(projected, no_repeat, [20, 20, 20, 20, 20, 20], [300, 300], 50)
    assert one["pages"] == [list(range(6)), [], []]
    assert one["chart_pages"] == [[], [0], [1]]
    for rows, charts, overhead, reason in (
        ([30, 180, 200, 200, 150, 150], [100, 190], 50, "結合"),
        ([30, 180, 70, 70, 150, 150], [100, 400], 50, "グラフ"),
        ([30, 180, 70, 70, 150, 150], [100, 190], 400, "用紙"),
        ([30, 180, 70, 70, 150], [100, 190], 50, "測定"),
        ([30, 180, 70, True, 150, 150], [100, 190], 50, "測定"),
        ([30, 180, 70, 70, 150, 150], [100, float("nan")], 50, "測定"),
    ):
        with expected_error(ValueError, match=reason):
            exp.physical_pages(projected, manual, rows, charts, overhead)
    damaged = manual | {"pages": [[0, 1, 2, 3], [0, 5]]}
    with expected_error(ValueError, match="欠落"):
        exp.physical_pages(projected, damaged, [30, 180, 70, 70, 150, 150], [100, 190], 50)
