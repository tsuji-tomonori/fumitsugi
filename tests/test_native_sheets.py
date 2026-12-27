"""同じ表の複数シート・参照・版の境界を独立に照合する。"""

import copy
import json

from packages.backend.src import native_evidence
from packages.backend.src.spreadsheet import Workbook
from packages.frontend.src.web_app.native_formula import diagnostics, formula_text
from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src import spreadsheet_chart as charts
from packages.model.src import spreadsheet_formula as formula
from packages.model.src import spreadsheet_layout as layout
from packages.model.src import spreadsheet_pivot as pivots
from packages.model.src import spreadsheet_workbook as workbook
from tests.test_native_spreadsheets import approve, create, database, login, payload, submit, view
from tests.test_native_spreadsheets import table_client as table_client

DOC = "a" * 32


def fixture_book(doc=DOC):
    g = Grid(new_table(doc, "集計", 8, 4))
    g.sheet_rename("明細 1")
    source = g.sheet["id"]
    for r, c, value in (
        (0, 0, "分類"),
        (0, 1, "金額"),
        (1, 0, "営業"),
        (1, 1, "10"),
        (2, 0, "総務"),
        (2, 1, "20"),
    ):
        g.select(r, c)
        g.write(value, kind="number" if r and c else "text")
    g.select(0, 0)
    g.select(2, 1, True)
    named = g.create_named("明細 範囲")
    g.sheet_add("集計 2", 8, 4)
    target = g.sheet["id"]
    g.select(0, 0)
    g.write("=SUM('明細 1'!'明細 範囲')", kind="formula")
    g.select(0, 1)
    g.write("='明細 1'!B2*2", kind="formula")
    return g, source, target, named


def select_sheet(g, identifier):
    g.choose_sheet(next(i for i, s in enumerate(g.table["sheets"]) if s["id"] == identifier))


def result(g, r=0, c=0):
    return g.cell(r, c)["result"]["value"]


def book(g, doc=DOC):
    return {
        "format_version": 1,
        "document": doc,
        "tables": [g.table],
        "placements": [{"section": 1, "table": g.table["id"]}],
    }


def test_native_sheet_layout_stable_selection(expected_error):
    """追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。"""
    g, source, target, _ = fixture_book()
    select_sheet(g, source)
    g.select(2, 1)
    select_sheet(g, target)
    g.select(1, 2)
    select_sheet(g, source)
    assert g.active == (2, 1)
    g.sheet_duplicate("コピー")
    dup = g.sheet["id"]
    assert dup not in {source, target}
    assert g.cell(1, 1)["input"]["value"] == 10
    g.sheet_move(-1)
    assert g.table["sheets"][0]["id"] == dup
    g.sheet_initial()
    g.sheet_hide(True)
    assert dup not in [s["id"] for s in layout.visible(g.table)]
    assert g.table["initial_sheet"] != dup
    g.sheet_hide(False)
    g.sheet_rename("é")
    before = copy.deepcopy(g.table)
    with expected_error(ValueError, match="重複"):
        g.sheet_add("e\u0301")
    assert g.table == before
    g.sheet_delete()
    assert dup in g.table["removed_sheets"]
    g.undo()
    assert g.table == before
    g.redo()
    assert dup in g.table["removed_sheets"]
    select_sheet(g, source)
    g.sheet_hide(True)
    select_sheet(g, target)
    before = copy.deepcopy(g.table)
    with expected_error(ValueError, match="最後"):
        g.sheet_hide(True)
    with expected_error(ValueError, match="最後"):
        g.sheet_delete()
    assert g.table == before
    # 配置が変わらない操作は取消履歴を増やさない。
    before = copy.deepcopy(g.table)
    undo_count = len(g.undo_state)
    g.sheet_rename(g.sheet["name"])
    assert g.table == before and len(g.undo_state) == undo_count
    with expected_error(ValueError, match="シートを選択"):
        g.choose_sheet(-1)
    assert g.table == before
    with expected_error(ValueError, match="参照元"):
        g.sheet_delete(("別文書",))
    assert g.table == before and len(g.undo_state) == undo_count

    # 不正入力を拒否しても直前の値を保持する。
    small = Grid(new_table(DOC, "境界", 3, 3))
    small.select(0, 0)
    with expected_error(ValueError, match="数式は="):
        small.write("SUM(A1)", kind="formula")
    assert small.cell() == {} and small.undo_state == []
    assert small.tab(-1) is False and small.active == (0, 0)
    small.format({"bold": None})
    assert small.cell() == {} and small.undo_state == []
    small.write("元")
    small.select(0, 1)
    small.write("残す")
    small.select(0, 0)
    small.clear()
    assert small.cell()["input"] == {"kind": "blank", "value": None}
    assert small.cell(0, 1)["input"]["value"] == "残す"
    small.select(0, 0)
    small.select(1, 1, True)
    small.merge("rectangle", False, True)
    before = copy.deepcopy(small.table)
    for operation in (lambda: small.freeze("row", 1), lambda: small.hide("row")):
        with expected_error(ValueError, match="結合"):
            operation()
        assert small.table == before
    with expected_error(ValueError, match="内部"):
        small.border_edges({(0, 0, "right")}, {"line": "solid", "width": 1, "color": "#000000"})
    assert small.table == before
    # 結合内部の端を直接指定しても不正な罫線を置かない。
    with expected_error(ValueError, match="範囲の端"):
        small.move_handle("invalid", 0, 0)
    small.unmerge()
    small.select(0, 0)
    small.format({"bold": True})
    before = copy.deepcopy(small.table)
    small.format({"bold": True})
    assert small.table == before
    small.format({"bold": None})
    assert small.cell().get("style") is None
    with expected_error(ValueError, match="一セル分"):
        small.paste_format([])
    with expected_error(ValueError, match="一括書式"):
        small.format_preset("unknown")


def test_native_sheet_formula_cross_references():
    """日本語・空白・引用符付き名、範囲参照、参照元改名・書換・複製・削除を独立期待値で確認する。"""
    # The formula-bar diagnostic used by the actual editor must show only local
    # dependency coordinates, while the formula's value still uses cross-sheet data.
    cross, _, _, _ = fixture_book()
    cross.select(1, 2)
    cross.write("=A1+B1", kind="formula")
    cross.select(1, 3)
    cross.write("=1/0", kind="formula")
    before = copy.deepcopy(cross.table)
    assert diagnostics(cross.sheet, cross.table) == (
        {(1, 3): "ゼロによる除算です。"},
        {(0, 0): set(), (0, 1): set(), (1, 2): {(0, 0), (0, 1)}},
    )
    assert cross.table == before
    assert formula_text(cross.cell()) == "=1/0"
    # A single-sheet diagnostic retains concrete coordinates. An old unverified
    # formula must not be implicitly promoted to a managed calculation.
    single = Grid(new_table(DOC, "単一", 4, 4))
    single.select(0, 0)
    single.write("10", kind="number")
    assert formula_text(single.cell()) == ""
    single.select(0, 1)
    single.write("=A1*2", kind="formula")
    single.select(1, 0)
    single.write("=1/0", kind="formula")
    before = copy.deepcopy(single.sheet)
    assert diagnostics(single.sheet) == (
        {(1, 0): "ゼロによる除算です。"},
        {(0, 1): {(0, 0)}},
    )
    assert single.sheet == before
    legacy = copy.deepcopy(single.sheet)
    legacy.pop("calculation_version")
    frozen = copy.deepcopy(legacy)
    assert diagnostics(legacy) == ({}, {})
    assert legacy == frozen

    g, source, target, _ = fixture_book()
    assert result(g) == 30 and result(g, 0, 1) == 20
    # 範囲の両端が同じシートのセルである場合だけ計算する。
    for expression, expected in (
        ("=SUM('明細 1'!B2:'明細 1'!B3)", 30),
        ("=SUM('明細 1'!B2:B3)", 30),
        ("=SUM('明細 1'!B2:'集計 2'!B3)", "#PARSE!"),
        ("=SUM('明細 1'!B2:'明細 1'!'明細 範囲')", "#PARSE!"),
        ("=SUM('明細 1'!B2:2)", "#PARSE!"),
        ("=SUM('不存在'!B2:B3)", "#REF!"),
        ("=SUM('明細 1'!'未登録明細')", "#REF!"),
    ):
        g.select(6, 3)
        g.write(expression, kind="formula")
        assert result(g, 6, 3) == expected, expression
    g.write("", kind="text")
    g.select(0, 1)
    copied = g.copy_range()
    g.select(1, 1)
    g.paste_range(copied, "all")
    assert g.cell()["formula"] == "='明細 1'!B3*2" and g.cell()["result"]["value"] == 40
    g.select(0, 1)
    g.fill_range("down", 1)
    assert g.cell(1, 1)["formula"] == "='明細 1'!B3*2" and result(g, 1, 1) == 40
    select_sheet(g, source)
    g.select(1, 1)
    g.write("22", kind="number")
    select_sheet(g, target)
    assert result(g) == 42 and result(g, 0, 1) == 44
    g.select(1, 0)
    g.write("='集計 2'!B1", kind="formula")
    g.sheet_duplicate("複製 '表")
    duplicate = g.sheet["id"]
    assert g.cell(1, 0)["formula"] == "='複製 ''表'!B1" and result(g, 1, 0) == 44
    select_sheet(g, source)
    g.sheet_rename("売上 '明細")
    select_sheet(g, target)
    assert g.cell(0, 0)["formula"] == "=SUM('売上 ''明細'!'明細 範囲')"
    assert result(g) == 42 and result(g, 0, 1) == 44
    select_sheet(g, duplicate)
    assert result(g, 1, 0) == 44
    select_sheet(g, source)
    before = copy.deepcopy(g.table)
    assert workbook.impacts(g.table, source)
    assert g.table == before
    g.sheet_delete()
    select_sheet(g, target)
    assert result(g) == "#REF!" and result(g, 0, 1) == "#REF!"
    g.undo()
    assert layout.sheet(g.table, source) is not None
    assert workbook.equivalent(g.table)


def test_native_sheet_formula_cross_cycles_and_old_format():
    """相互循環と他文書相当・未知範囲をエラーとし旧形式の同じ保存値は再解釈しない。"""
    g, source, target, _ = fixture_book()
    select_sheet(g, source)
    g.select(4, 0)
    g.write("='集計 2'!A5", kind="formula")
    select_sheet(g, target)
    g.select(4, 0)
    g.write("='明細 1'!A5", kind="formula")
    assert result(g, 4, 0) == "#CYCLE!"
    select_sheet(g, source)
    assert result(g, 4, 0) == "#CYCLE!"
    g.select(4, 1)
    g.write("='別文書/表'!A1", kind="formula")
    assert result(g, 4, 1) == "#REF!"
    g.select(4, 2)
    g.write("=SUM('集計 2'!'不明')", kind="formula")
    assert result(g, 4, 2) == "#REF!"
    assert workbook.equivalent(g.table)
    old = Grid(new_table(DOC, "旧", 3, 3))
    assert old.table.get("layout_version") is None
    assert formula.recalculate(old.sheet)[0] == old.sheet


def with_pivot(g, source, target, named):
    select_sheet(g, target)
    config = {
        "id": "p202",
        "source_sheet": source,
        "table": named,
        "source": None,
        "destination": {"row": g.sheet["rows"][3]["id"], "column": g.sheet["columns"][0]["id"]},
        "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
        "columns": [],
        "values": [{"column": "c2", "aggregate": "sum", "ratio": "none"}],
        "scope": "all",
        "row_depth": 1,
        "column_depth": 0,
        "filters": [],
    }
    g.save_pivot(config)
    return config


def cross_pivot_chart(document=DOC):
    g, source, target, named = fixture_book(document)
    cfg = with_pivot(g, source, target, named)
    observed = pivots.compute(g.sheet, cfg, g.table)
    assert observed["matrix"][-1][1]["value"] == 30
    b = book(g, document)
    base = {
        "id": document + "/chart",
        "table": g.table["id"],
        "sheet": target,
        "range": None,
        "named": None,
        "pivot": "p202",
        "kind": "bar",
        "orientation": "columns",
        "scope": "all",
        "title": "集計",
        "alt": "明細元",
        "x_label": "",
        "y_label": "",
        "unit": "",
        "legend": True,
        "labels": True,
        "width": 640,
        "height": 360,
    }
    fields = charts.fields(b, base)
    graph = base | {
        "category": fields[0][0],
        "series": [
            {"field": fields[1][0], "name": "金額", "color": "#2458b8", "stroke": "solid", "marker": "circle"}
        ],
    }
    assert [r["values"] for r in charts.compute(b, graph)["items"]] == [[10], [20]]
    b.update(chart_views=[graph], chart_placements=[{"section": 1, "chart": graph["id"]}])
    return g, source, target, b


def test_native_sheet_cross_pivot_chart(expected_error):
    """別シートの明細集計・グラフ実値と参照元消失拒否を共通正本で照合する。"""
    g, source, _, _ = cross_pivot_chart()
    select_sheet(g, source)
    with expected_error(ValueError, match="ピボット"):
        g.sheet_delete()
    before = copy.deepcopy(g.table)
    g.select(1, 0)
    with expected_error(ValueError, match="行列の構造"):
        g.structure("row", "insert")
    assert g.table == before
    g.choose_sheet(1)
    pivot = g.sheet["pivot_views"][0]
    previous = copy.deepcopy(g.table)
    g.select(3, 0)
    cell = next(iter(g.pivot_cells()))
    g.select(*cell)
    with expected_error(ValueError, match="ピボット"):
        g.format({"bold": True})
    assert g.table == previous
    g.save_pivot(copy.deepcopy(pivot))
    assert g.table == previous
    # 他シート参照の集計を複製しても元シートを保持する。
    current = copy.deepcopy(g.table)
    g.sheet_duplicate("集計コピー")
    assert g.sheet["pivot_views"][0]["source_sheet"] == source
    assert g.sheet["id"] != current["sheets"][1]["id"]


def test_native_sheet_cross_pivot_chart_and_hidden_evidence(expected_error):
    """グラフ・索引の実元と非表示元の索引拒否を確認する。"""
    g, source, _, b = cross_pivot_chart()
    verified = Workbook.model_validate(b).model_dump()
    refs = [
        q["native"] for q in native_evidence.projections(verified) if q["native"]["kind"] in {"pivot", "chart"}
    ]
    assert refs and all(r["source_sheet"] == source and r["source_sheet_name"] == "明細 1" for r in refs)
    select_sheet(g, source)
    with expected_error(ValueError, match="ピボット"):
        g.sheet_delete()
    g.sheet_hide(True)
    b["tables"][0] = g.table
    hidden = list(native_evidence.projections(Workbook.model_validate(b).model_dump()))
    assert not any(q["native"]["kind"] in {"pivot", "chart"} or q["native"]["sheet"] == source for q in hidden)
    assert "明細 1" not in json.dumps(hidden, ensure_ascii=False)


def test_native_sheet_http_version_and_refusal(table_client, monkeypatch, tmp_path):
    """実保存・承認では同じ版の全シートを保持し、古いクライアント・キャッシュ改変・権限を拒否する。"""
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(c)
    g, source, target, _ = fixture_book(doc["id"])
    first = submit(c, doc, payload(doc, book(g, doc["id"])))
    assert first.status_code == 201, first.text
    doc = approve(c, first.json())
    old = doc["published"]
    old_bytes = (tmp_path / "objects" / old).read_bytes()
    original = view(c, doc).json()["spreadsheet"]
    prior = database()
    forgery = copy.deepcopy(original)
    layout.sheet(forgery["tables"][0], target)["cells"][0]["result"]["value"] = 999
    assert submit(c, doc, payload(doc, forgery)).status_code == 422
    assert database() == prior
    downgraded = copy.deepcopy(original)
    for key in ("layout_version", "initial_sheet", "removed_sheets"):
        downgraded["tables"][0].pop(key, None)
    assert submit(c, doc, payload(doc, downgraded)).status_code in {409, 422}
    assert database() == prior
    select_sheet(g, source)
    g.select(1, 1)
    g.write("40", kind="number")
    g.sheet_hide(True)
    updated = book(g, doc["id"])
    second = submit(c, doc, payload(doc, updated))
    assert second.status_code == 201, second.text
    login("reader")
    assert view(c, doc).json()["spreadsheet"] == original
    assert submit(c, doc, payload(doc, updated)).status_code == 403
    login("owner")
    new = approve(c, second.json())
    assert new["published"] != old
    confirmed = view(c, new).json()["spreadsheet"]["tables"][0]
    assert layout.sheet(confirmed, source)["hidden"]
    assert layout.sheet(confirmed, target)["cells"][0]["result"]["value"] == 60
    assert (tmp_path / "objects" / old).read_bytes() == old_bytes


def test_native_sheet_layout_contract_negatives(expected_error):
    """配置形式・初期可視ID・重複ID・削除履歴・旧クライアントの喪失を拒否する。"""
    g = Grid(new_table(DOC, "表", 3, 3))
    old = copy.deepcopy(g.table)
    layout.validate(old)
    assert old.get("layout_version") is None
    active = layout.active(old)
    identifier = active["sheets"][0]["id"]
    for bad in (
        old | {"initial_sheet": identifier},
        active | {"layout_version": True},
        active | {"removed_sheets": [identifier]},
        active | {"initial_sheet": "missing"},
        active | {"sheets": [active["sheets"][0]] * 2},
    ):
        with expected_error(ValueError):
            layout.validate(bad)
    for name, rows, columns in (("", 1, 1), ("表", 0, 1), ("表", 1, 101), ("a" * 201, 1, 1)):
        with expected_error(ValueError):
            layout.add(active, "new", name, rows, columns)
    with expected_error(ValueError):
        layout.require_sheet(active, "missing")
    many = active
    for i in range(9):
        many = layout.add(many, "s" + str(i), "S" + str(i), 1, 1)
    with expected_error(ValueError):
        layout.add(many, "overflow", "最大超", 1, 1)
    assert layout.move(many, identifier, -1) == many
    assert layout.move(many, "s8", 1) == many
    layout.transition(old, None)
    with expected_error(ValueError):
        layout.transition(active, old)
    removed = layout.delete(many, "s8")
    with expected_error(ValueError):
        layout.transition(many, removed | {"removed_sheets": []})
    with expected_error(ValueError):
        layout.transition(removed, many)
    layout.transition(many, removed)


def test_native_sheet_relative_cut_and_structural_references(expected_error):
    """絶対・相対・範囲・名前付きの参照を別シートの行移動やコピーで正しく保持し、範囲外はREFにする。"""
    g = Grid(new_table(DOC, "表", 5, 5))
    g.sheet_rename("元")
    source = g.sheet["id"]
    g.select(1, 1)
    g.write("3", kind="number")
    g.select(2, 1)
    g.write("4", kind="number")
    g.sheet_add("先", 5, 5)
    target = g.sheet["id"]
    g.select(0, 0)
    g.write("=SUM('元'!B2:B3)", kind="formula")
    g.select(0, 1)
    g.write("='元'!$B$2", kind="formula")
    g.select(0, 2)
    g.write("='元'!B2", kind="formula")
    assert result(g) == 7
    assert workbook.copy_refs("='元'!B2:B3", g.table, (0, 0), (1, 1)) == "='元'!C3:C4"
    assert workbook.copy_refs("='元'!$B$2", g.table, (0, 0), (1, 1)) == "='元'!$B$2"
    assert workbook.copy_refs("='元'!$B2", g.table, (0, 0), (1, 1)) == "='元'!$B3"
    assert workbook.copy_refs("='元'!B$2", g.table, (0, 0), (1, 1)) == "='元'!C$2"
    assert workbook.copy_refs("='元'!E5", g.table, (0, 0), (1, 1)) == "=#REF!"
    assert workbook.copy_refs("='元'!E4:E5", g.table, (0, 0), (1, 0)) == "=#REF!"
    assert workbook.copy_refs("='不明'!B2", g.table, (0, 0), (1, 1)) == "=#REF!"
    assert workbook.copy_refs("=SUM('元'!'明細')", g.table, (0, 0), (1, 1)) == "=SUM('元'!'明細')"
    select_sheet(g, source)
    g.select(0, 0)
    g.structure("row", "insert")
    select_sheet(g, target)
    assert g.cell(0, 0)["formula"] == "=SUM('元'!B3:B4)"
    assert g.cell(0, 1)["formula"] == "='元'!$B$3"
    assert result(g) == 7
    changed = workbook.move_refs(copy.deepcopy(g.table), layout.sheet(g.table, source), (2, 3, 1, 1), (2, 2))
    assert layout.sheet(changed, target)["cells"][0]["formula"] == "=SUM('元'!C3:C4)"
    # 部分だけの移動は複数セル範囲を黙って欠落させない。
    with expected_error(ValueError, match="一部だけ"):
        workbook.move_refs(copy.deepcopy(g.table), layout.sheet(g.table, source), (2, 2, 1, 1), (2, 2))
    select_sheet(g, source)
    g.select(2, 0)
    g.structure("row", "delete")
    select_sheet(g, target)
    assert result(g) == "#REF!" and result(g, 0, 2) == "#REF!"


def test_native_sheet_calculation_limits_and_unmanaged(expected_error):
    """表全体で式数・深さ・計算量を上限拒否し、未検証旧式の参照を拒否する。"""
    g, source, target, _ = fixture_book()
    with expected_error(ValueError):
        workbook.recalculate(g.table | {"layout_version": None, "initial_sheet": None})
    uncached = copy.deepcopy(g.table)
    src = layout.sheet(uncached, source)
    src["cells"].append(
        {
            "row": "r4",
            "column": "c1",
            "input": {"kind": "blank", "value": None},
            "formula": "=1",
            "result": {"kind": "number", "value": 1},
        }
    )
    dst = layout.sheet(uncached, target)
    dst["cells"][0]["formula"] = "='明細 1'!A4"
    src.pop("calculation_version", None)
    calculated = workbook.recalculate(uncached)[0]
    assert layout.sheet(calculated, target)["cells"][0]["result"]["value"] == "#REF!"
    src["cells"][-1]["formula"] = "='集計 2'!A1"
    with expected_error(ValueError):
        workbook.mark(uncached)
    from unittest.mock import patch

    for attr, value in (("MAX_FORMULAS", 1), ("MAX_OPERATIONS", 1), ("MAX_DEPTH", 0)):
        with patch.object(formula, attr, value):
            with expected_error(formula.FormulaLimit):
                workbook.recalculate(g.table)
