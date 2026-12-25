"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""

import copy

import pytest

from packages.backend.src.spreadsheet import Workbook, digest
from packages.frontend.src.web_app.native_grid import Grid, cell_label, column_label
from packages.frontend.src.web_app.native_tables import new_table

DOC = "a" * 32


def fixture():
    grid = Grid(new_table(DOC, "明細", 4, 4))
    grid.select(0, 0)
    grid.write("001")
    grid.select(1, 1)
    grid.write("15", numeric=True)
    return grid


def test_native_grid_selection_and_values():
    """選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。"""
    grid = fixture()
    assert [column_label(i) for i in (0, 25, 26, 99)] == ["A", "Z", "AA", "CV"]
    assert cell_label(9, 26) == "AA10"
    grid.select(0, 0)
    grid.move(1, 1, extend=True)
    assert grid.selection == "A1:B2"
    assert grid.selected(0, 1) and not grid.selected(2, 1)
    grid.move_handle("focus", 2, 2)
    assert grid.selection == "A1:C3"
    grid.move_handle("anchor", 1, 1)
    assert grid.selection == "B2:C3"
    grid.select(0, 0)
    grid.select(1, 1, extend=True)
    grid.clear()
    assert grid.cell()["input"] == {"kind": "blank", "value": None}
    grid.undo()
    assert grid.cell()["input"] == {"kind": "number", "value": 15}
    grid.write("日本語\n=1+2")
    assert grid.cell()["input"] == {"kind": "text", "value": "日本語\n=1+2"}
    grid.move(1, 1, edge=True)
    assert grid.selection == "D4"
    with pytest.raises(ValueError, match="数値"):
        grid.write("001", True)
    with pytest.raises(ValueError, match="8,000"):
        grid.write("😀" * 8001)
    grid.write("😀" * 8000)
    assert grid.cell()["input"]["value"] == "😀" * 8000
    with pytest.raises(ValueError, match="数値"):
        grid.write("1000000000000001", True)
    assert grid.cell()["input"]["value"] == "😀" * 8000
    grid.write("1000000000000000", True)
    assert grid.cell()["input"] == {"kind": "number", "value": 10**15}
    # 5000セルは編集モデルの上限。ワークブック全体の100KB保存上限とは別。
    maximum = Grid(new_table(DOC, "セル上限", 51, 100))
    maximum.sheet["cells"] = [
        {"row": row["id"], "column": col["id"], "input": {"kind": "blank", "value": None}}
        for row in maximum.sheet["rows"][:50]
        for col in maximum.sheet["columns"]
    ]
    maximum.select(50, 0)
    with pytest.raises(ValueError, match="セルの上限"):
        maximum.write("増やさない")
    assert len(maximum.sheet["cells"]) == 5000
    maximum.select(0, 0)
    maximum.write("既存セルは更新可能")
    assert len(maximum.sheet["cells"]) == 5000


def test_native_grid_axis_and_dimensions():
    """行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。"""
    grid = fixture()
    table_id = grid.table["id"]
    original_cell = copy.deepcopy(grid.cell())
    grid.structure("row", "insert")
    assert grid.sheet["rows"][2]["id"] == "r2"
    grid.select(2, 1)
    assert grid.cell() == original_cell
    grid.structure("column", "down")
    assert grid.sheet["columns"][2]["id"] == "c2" and grid.cell() == original_cell
    grid.resize("column", 180)
    assert grid.sheet["columns"][2]["size"] == 180
    grid.auto_size("row")
    assert grid.sheet["rows"][2]["size"] >= 36
    grid.freeze("column", 2)
    assert [item["frozen"] for item in grid.sheet["columns"]] == [True, True, False, False]
    grid.hide("row")
    assert grid.sheet["rows"][2]["hidden"] is True
    grid.move(1, 0)
    assert grid.active[0] != 2
    grid.unhide("row")
    assert "hidden" not in grid.sheet["rows"][2]
    grid.select(2, 2)
    grid.structure("row", "delete")
    assert all(cell["row"] != "r2" for cell in grid.sheet["cells"])
    grid.undo()
    assert grid.cell() == original_cell
    assert grid.table["id"] == table_id
    for axis in ("row", "column"):
        before = copy.deepcopy(grid.table)
        for size in (0, 2001):
            with pytest.raises(ValueError, match="寸法"):
                grid.resize(axis, size)
        for count in (-1, len(grid.sheet[axis + "s"]) + 1):
            with pytest.raises(ValueError, match="固定"):
                grid.freeze(axis, count)
        assert grid.table == before
        grid.resize(axis, 1)
        grid.resize(axis, 2000)
        grid.freeze(axis, len(grid.sheet[axis + "s"]))
        assert all(item["frozen"] for item in grid.sheet[axis + "s"])


def test_native_grid_protects_references_and_format():
    """未対応の数式や結合がある行列を壊さず、旧形式と追加表示属性を厳格に検証する。"""
    grid = fixture()
    table = grid.table
    raw = {
        "format_version": 1,
        "document": DOC,
        "tables": [table],
        "placements": [{"section": 1, "table": table["id"]}],
    }
    canonical = Workbook.model_validate(raw).model_dump()
    assert all("hidden" not in axis for axis in canonical["tables"][0]["sheets"][0]["rows"])
    assert digest(Workbook.model_validate(canonical).model_dump()) == digest(canonical)
    pyodide_grid_protection(grid)
    invalid = copy.deepcopy(canonical)
    invalid["tables"][0]["sheets"][0]["rows"][1]["frozen"] = True
    with pytest.raises(ValueError, match="先頭から"):
        Workbook.model_validate(invalid)


def pyodide_grid_protection(grid=None):
    """旧未検証式のある行列を破壊せず、選択範囲・固定の境界を守る純処理。"""
    grid = fixture() if grid is None else grid
    grid.cell().update(formula="=1+2", result={"kind": "number", "value": 3})
    before = copy.deepcopy(grid.table)
    with pytest.raises(ValueError, match="参照"):
        grid.structure("row", "insert")
    with pytest.raises(ValueError, match="数式"):
        grid.write("破損")
    with pytest.raises(ValueError, match="数式"):
        grid.clear()
    assert grid.table == before
    grid.select(0, 0)
    grid.select(3, 0, extend=True)
    with pytest.raises(ValueError, match="一つ以上"):
        grid.hide("row")
    with pytest.raises(ValueError, match="2000"):
        grid.resize("row", 2001)
    with pytest.raises(ValueError, match="固定"):
        grid.freeze("column", 5)


def test_native_borders_single_edges(expected_error):
    """共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。"""
    from packages.frontend.src.web_app.native_borders import Borders, border_value

    grid = Grid(new_table(DOC, "罫線", 5, 5))
    grid.select(2, 2)
    grid.write("001")
    grid.cell()["style"] = {"background": "#eeffee", "borders": {}}
    grid.select(1, 1)
    grid.select(3, 3, extend=True)
    navy = border_value("double", 2, "#223366")
    assert navy == {"line": "double", "width": 3, "color": "#223366"}
    grid.borders("outer", navy)
    gray = border_value("dotted", 1, "#808080")
    grid.borders("vertical", gray)
    grid.borders("horizontal", gray)
    view = Borders(grid.sheet)
    assert view.line(1, 1, "top") == navy
    assert view.line(1, 1, "right") == gray
    assert view.line(3, 3, "bottom") == navy
    assert view.line(0, 0, "top") is None
    assert view.stored(1, 2, "left") is None
    assert view.stored(1, 1, "right") == gray
    grid.select(2, 2)
    red = border_value("dashed", 4, "#D03030")
    grid.borders("bottom", red)
    assert Borders(grid.sheet).line(3, 2, "top") == red
    before = copy.deepcopy(grid.sheet)
    grid.border_edges({(3, 2, "top")}, None)
    erased = Borders(grid.sheet)
    assert erased.line(2, 2, "bottom") is None
    assert erased.stored(3, 2, "top") is None
    grid.undo()
    assert grid.sheet == before
    grid.redo()
    assert Borders(grid.sheet).line(2, 2, "bottom") is None
    grid.undo()
    assert grid.cell()["input"] == {"kind": "text", "value": "001"}
    assert grid.cell()["style"]["background"] == "#eeffee"
    with expected_error(ValueError):
        grid.border_edges({(5, 0, "top")}, red)
    assert grid.sheet == before


def test_native_borders_render_and_rollback(expected_error):
    """線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。"""
    grid = pyodide_borders_render_and_rollback(expected_error)
    book = Workbook.model_validate(
        {
            "format_version": 1,
            "document": DOC,
            "tables": [grid.table],
            "placements": [{"section": 1, "table": grid.table["id"]}],
        }
    )
    assert Workbook.model_validate(book.model_dump()).model_dump() == book.model_dump()


def pyodide_borders_render_and_rollback(expected_error):
    """線種・色・二方向斜線と入力値の保持、無効境界を純処理で照合。"""
    from packages.frontend.src.web_app.native_borders import Borders, border_value, css

    grid = fixture()
    grid.cell()["style"] = {"borders": {"bottom": {"line": "double", "width": 2, "color": "#001122"}}}
    grid.cell().update(formula="=1+2", result={"kind": "number", "value": 3})
    before = copy.deepcopy(grid.cell())
    assert "3px double #001122" in css(Borders(grid.sheet).displayed(1, 1, range(4), range(4)))
    assert grid.cell() == before
    for side, line in (("diagonal_down", "dashed"), ("diagonal_up", "double")):
        grid.borders(side, border_value(line, 4, "#123456"))
    saved = copy.deepcopy(grid.cell())
    assert saved["formula"] == before["formula"]
    assert saved["result"] == before["result"]
    assert saved["style"]["borders"]["bottom"]["width"] == 2
    declarations = css(Borders(grid.sheet).displayed(1, 1, range(4), range(4)))
    assert "data:image/svg+xml," in declarations
    assert "diagonal_up" in declarations
    for line, width, col in (("bad", 1, "#123456"), ("solid", 0, "#123456"), ("solid", 1, "url(x)")):
        with expected_error(ValueError):
            border_value(line, width, col)
    assert grid.cell() == saved
    return grid


def test_native_merge_preserves_boundaries_and_values(expected_error):
    """長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。"""
    from packages.frontend.src.web_app.native_borders import Borders, border_value
    from packages.frontend.src.web_app.native_merges import Merges
    from packages.frontend.src.web_app.native_tables import markdown

    grid = Grid(new_table(DOC, "結合", 5, 5))
    grid.select(1, 1)
    grid.write("表題")
    grid.cell()["style"] = {"alignment": "right"}
    grid.select(1, 2)
    grid.write("001")
    grid.select(2, 3)
    grid.write("=1+2")
    grid.select(1, 1)
    grid.select(2, 3, extend=True)
    gray = border_value("dotted", 1, "#808080")
    navy = border_value("double", 3, "#223366")
    red = border_value("dashed", 4, "#d03030")
    grid.borders("outer", navy)
    grid.borders("vertical", gray)
    grid.borders("horizontal", gray)
    before = copy.deepcopy(grid.sheet)
    assert [(r, c, v["value"]) for r, c, v in grid.merge_preview("rectangle")] == [(1, 2, "001"), (2, 3, "=1+2")]
    with expected_error(ValueError):
        grid.merge("rectangle", True)
    assert grid.sheet == before
    grid.merge("rectangle", True, confirmed=True)
    assert Merges(grid.sheet).rect(2, 3) == (1, 2, 1, 3)
    assert grid.selection == "B2:D3"
    assert grid.cell()["style"]["alignment"] == "center"
    assert grid.cell()["input"]["value"] == "表題"
    assert len(Merges(grid.sheet).cells_once((1, 2, 1, 3))) == 1
    assert "001" not in markdown(grid.table) and "=1+2" not in markdown(grid.table)
    grid.undo()
    assert grid.sheet == before
    grid.redo()
    assert len(grid.sheet["merges"]) == 1
    grid.select(2, 3)
    assert grid.active == (1, 1)
    grid.move(0, 1)
    assert grid.active == (1, 4)
    grid.select(2, 4, extend=True)
    grid.merge("rectangle", False)
    assert len(grid.sheet["merges"]) == 2
    grid.select(0, 2)
    grid.select(3, 2, extend=True)
    overlapped = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.merge("rectangle", False)
    assert grid.sheet == overlapped
    grid.select(1, 1)
    grid.borders("bottom", red)
    assert Borders(grid.sheet).line(2, 2, "bottom") == red
    assert Borders(grid.sheet).line(1, 2, "bottom") == gray
    grid.write("新表題")
    grid.unmerge()
    assert len(grid.sheet["merges"]) == 1
    assert grid.cell()["input"]["value"] == "新表題"
    assert Borders(grid.sheet).line(1, 2, "bottom") == gray
    assert Borders(grid.sheet).line(2, 2, "bottom") == red
    assert grid.cell(1, 2)["input"]["kind"] == "blank"
    grid.select(3, 0)
    grid.select(4, 2, extend=True)
    grid.merge("rows", False)
    assert len(grid.sheet["merges"]) == 3
    grid.select(3, 3)
    grid.select(4, 4, extend=True)
    grid.merge("columns", False)
    assert len(grid.sheet["merges"]) == 5
    grid.select(3, 3)
    grid.unmerge()
    assert len(grid.sheet["merges"]) == 4
    # 未対応の計算参照がある表では、元の数式・値・境界を守る。
    grid.select(0, 0)
    grid.write("3", numeric=True)
    grid.cell().update(formula="=1+2", result={"kind": "number", "value": 3})
    unchanged = copy.deepcopy(grid.sheet)
    grid.select(0, 1)
    grid.select(0, 2, extend=True)
    with expected_error(ValueError):
        grid.merge("rectangle", False)
    assert grid.sheet == unchanged
    assert_native_merge_hidden_legacy_navigation(expected_error)


def assert_native_merge_hidden_legacy_navigation(expected_error):
    """保存済み非表示境界は消さず、表示中の結合を一つの位置として移動、起点の編集を拒否する。"""
    grid = Grid(new_table(DOC, "旧結合", 4, 4))
    grid.write("旧起点")
    grid.select(1, 1, extend=True)
    grid.merge("rectangle", False)
    grid.sheet["rows"][0]["hidden"] = True
    grid.sheet["columns"][0]["hidden"] = True
    grid.reset_selection()
    assert grid.active == (0, 0)
    grid.select(0, 0)
    before = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.write("意図しない上書き")
    assert grid.sheet == before
    grid.move(0, 1)
    assert grid.active == (1, 2)
    grid.move(0, -1)
    assert grid.active == (0, 0)
    grid.move(1, 0)
    assert grid.active == (2, 1)
    grid.tab(-1)
    grid.select(0, 0)
    grid.unmerge()
    assert grid.active == (1, 1)
    assert grid.sheet["cells"][0]["input"]["value"] == "旧起点"


def test_native_format_preserves_typed_values(expected_error):
    """丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。"""
    from packages.backend.src.spreadsheet import Style, Value

    grid = pyodide_format_preserves_typed_values(expected_error)
    for item in grid.sheet["cells"]:
        Value.model_validate(item["input"])
        if item.get("style"):
            Style.model_validate(item["style"])
    assert "italic" not in Style().model_dump()


def pyodide_format_preserves_typed_values(expected_error):
    """純粋な表示書式の値・入力保持と無効書式の原子性を検証する。"""
    from packages.frontend.src.web_app.native_format import css_style, display, raw_text

    grid = Grid(new_table(DOC, "書式", 3, 4))
    grid.write("0.125", kind="number")
    grid.format({"number_format": "percent:1", "bold": True, "font": "serif", "font_size": 18})
    assert display(grid.cell()) == "12.5%"
    assert raw_text(grid.cell()) == "0.125" and grid.cell()["input"]["value"] * 8 == 1
    grid.select(0, 1)
    grid.write("001")
    grid.select(0, 2)
    grid.write("123456789012345678901234567890")
    grid.select(0, 3)
    grid.write("2024-02-29", kind="date")
    grid.select(1, 0)
    grid.write("-1234.5", kind="number")
    grid.format({"number_format": "currency:JPY:1", "negative": "parentheses"})
    assert display(grid.cell()) == "(¥1,234.5)"
    grid.select(1, 1)
    grid.write("23:59", kind="time")
    grid.select(1, 2)
    grid.write("2024-02-29T23:59", kind="datetime")
    grid.format({"number_format": "date"})
    assert display(grid.cell()) == "2024-02-29"
    grid.select(1, 3)
    grid.write("0", kind="number")
    grid.format({"zero": "dash"})
    assert display(grid.cell()) == "—"
    grid.select(2, 0)
    assert display(grid.cell()) == ""
    with expected_error(ValueError):
        grid.write("2023-02-29", kind="date")
    with expected_error(ValueError):
        grid.write("24:00", kind="time")
    grid.select(0, 0)
    grid.select(1, 3, extend=True)
    assert "font" in grid.mixed_format() and "number_format" in grid.mixed_format()
    before = [copy.deepcopy(c["input"]) for c in grid.sheet["cells"]]
    grid.format({"italic": True, "background": "#e6edf6", "orientation": "vertical", "wrap": True})
    assert [c["input"] for c in grid.sheet["cells"]] == before
    assert display(grid.cell(0, 0)) == "12.5%" and display(grid.cell(0, 1)) == "001"
    assert "writing-mode:vertical-rl" in css_style(grid.cell()["style"])
    grid.select(0, 0)
    copy_one = grid.copy_format()
    grid.select(0, 1)
    grid.paste_format(copy_one)
    assert grid.cell()["input"]["value"] == "001" and display(grid.cell()) == "001"
    grid.clear_format()
    assert grid.cell()["style"] is None
    grid.undo()
    assert grid.cell()["style"]["number_format"] == "percent:1"
    grid.select(0, 0)
    grid.select(1, 3, extend=True)
    grid.format_preset("stripe")
    assert grid.cell(0, 0)["style"]["background"] != grid.cell(1, 0)["style"]["background"]
    grid.format_preset("total")
    assert grid.cell(1, 0)["style"]["bold"]
    snapshot = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.format({"font_size": 400})
    assert grid.sheet == snapshot
    return grid


def test_native_batch_tsv_copy_cut_fill_atomic(expected_error):
    """型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。"""
    from packages.frontend.src.web_app.native_batch import parse_tsv, tsv
    from packages.frontend.src.web_app.native_borders import Borders, border_value

    grid = Grid(new_table(DOC, "一括", 12, 8))
    literal = parse_tsv("商品\t数量\nりんご\t001\n\t=1+2")
    grid.paste_range(literal, "values")
    assert grid.cell(1, 1)["input"] == {"kind": "text", "value": "001"}
    assert grid.cell(2, 1)["input"] == {"kind": "text", "value": "=1+2"}
    assert "'=1+2" in tsv(literal)
    grid.select(1, 1)
    grid.format({"bold": True, "background": "#e6edf6"})
    navy = border_value("solid", 3, "#223366")
    grid.borders("right", navy)
    grid.select(0, 0)
    grid.select(2, 1, extend=True)
    copied = grid.copy_range()
    source = grid.bounds
    grid.select(0, 3)
    grid.paste_range(copied, "transpose")
    assert grid.cell(1, 4)["input"]["value"] == "001"
    assert grid.cell(1, 4)["style"]["bold"]
    assert Borders(grid.sheet).line(1, 4, "bottom") == navy
    grid.select(4, 0)
    grid.write("9", True)
    grid.format({"italic": True})
    grid.paste_range([[copied[1][1]]], "values")
    assert grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["italic"]
    grid.paste_range([[copied[1][1]]], "formats")
    assert grid.cell()["input"]["value"] == "001" and grid.cell()["style"]["bold"]
    grid.select(5, 0)
    grid.paste_range(copied, "all", (source, copied))
    assert grid.cell(1, 1)["input"]["kind"] == "blank"
    assert grid.cell(6, 1)["input"]["value"] == "001"
    grid.undo()
    assert grid.cell(1, 1)["input"]["value"] == "001"
    grid.redo()
    assert grid.cell(1, 1)["input"]["kind"] == "blank"
    grid.select(9, 0)
    grid.write("1", True)
    grid.select(10, 0)
    grid.write("3", True)
    grid.select(9, 0)
    grid.select(10, 0, extend=True)
    grid.fill_range("down", 1, True)
    assert grid.cell(11, 0)["input"]["value"] == 5
    grid.undo()
    assert not grid.cell(11, 0)
    grid.redo()
    grid.select(9, 1)
    grid.write("2024-02-28", kind="date")
    grid.fill_range("down", 2, True)
    assert grid.cell(10, 1)["input"]["value"] == "2024-02-29"
    assert grid.cell(11, 1)["input"]["value"] == "2024-03-01"
    stable = copy.deepcopy(grid.sheet)
    grid.select(11, 7)
    with expected_error(ValueError):
        grid.paste_range(copied, "all")
    with expected_error(ValueError):
        grid.paste_range(copied, "formulas")
    with expected_error(ValueError):
        grid.fill_range("right", 1000, False)
    assert grid.sheet == stable
    with expected_error(ValueError):
        parse_tsv("a" * 8001)
    with expected_error(ValueError):
        parse_tsv('"broken')


def test_native_batch_search_replace_clear_history(expected_error):
    """置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。"""
    from packages.frontend.src.web_app.native_batch import parse_tsv

    grid = Grid(new_table(DOC, "置換", 5, 4))
    grid.paste_range(parse_tsv("青商品\t青商品\n緑商品\t"), "values")
    grid.select(0, 0)
    grid.format({"bold": True})
    selected = grid.find_range("青", "values", False)
    assert selected == [(0, 0, "青商品")]
    matches = grid.find_range("青", "values", True)
    assert len(matches) == 2
    grid.replace_range(matches, "青", "赤", "values")
    assert grid.cell(0, 0)["input"]["value"] == grid.cell(0, 1)["input"]["value"] == "赤商品"
    assert grid.cell(0, 0)["style"]["bold"]
    grid.clear_range("formats")
    assert grid.cell()["input"]["value"] == "赤商品" and not grid.cell()["style"].get("bold")
    grid.clear_range("values")
    assert grid.cell()["input"]["kind"] == "blank"
    grid.undo()
    assert grid.cell()["input"]["value"] == "赤商品"
    grid.undo()
    assert grid.cell()["style"]["bold"]
    grid.undo()
    assert grid.cell(0, 1)["input"]["value"] == "青商品"
    grid.redo()
    assert grid.cell(0, 1)["input"]["value"] == "赤商品"
    stable = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.replace_range(matches, "青", "黄", "values")
    assert grid.sheet == stable
    grid.select(2, 0)
    grid.write("0.125", True)
    grid.format({"number_format": "percent:1"})
    found = grid.find_range("12.5", "values", True)
    assert found == [(2, 0, "12.5%")]
    stable = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.replace_range(found, "12.5", "13.2", "values")
    assert grid.sheet == stable
    grid.cell().update(formula="=1/8", result={"kind": "number", "value": 0.125})
    assert grid.find_range("1/8", "formulas", True) == [(2, 0, "=1/8")]
    stable = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.clear_range("all")
    assert grid.sheet == stable


def test_native_grid_paste_limits():
    """入力の矩形数、貼付UTF-8容量、編集容量、正規化した保存容量は別の境界。"""
    from packages.frontend.src.web_app.native_batch import parse_tsv

    grid = Grid(new_table(DOC, "貼付境界", 82, 100))
    sparse = [[""] * 100 for _ in range(50)]
    sparse[0][0], sparse[-1][-1] = "先頭", "末尾"
    data = parse_tsv("\n".join("\t".join(row) for row in sparse))
    assert sum(map(len, data)) == 5000
    grid.paste_range(data, "values")
    assert len(grid.sheet["cells"]) == 2
    assert grid.cell(0, 0)["input"]["value"] == "先頭"
    assert grid.cell(49, 99)["input"]["value"] == "末尾"
    before = copy.deepcopy(grid.table)
    with pytest.raises(ValueError, match="行列数の上限"):
        parse_tsv("\n".join("\t".join(["x"] * 82) for _ in range(61)))
    dense = parse_tsv("\n".join("\t".join(["x"] * 100) for _ in range(50)))
    assert sum(map(len, dense)) == 5000
    with pytest.raises(ValueError, match="保存容量"):
        grid.paste_range(dense, "values")
    assert grid.table == before
    source = ("x" * 7999 + "\n") * 12 + "x" * 4000
    assert len(source.encode()) == 100000
    limit = parse_tsv(source)
    assert sum(map(len, limit)) == 13
    with pytest.raises(ValueError, match="保存容量"):
        grid.paste_range(limit, "values")
    with pytest.raises(ValueError, match="100KB"):
        parse_tsv(source + "x")
    assert grid.table == before


def pyodide_format_type_and_css_boundaries(expected_error):
    """値型と安全なCSSの許容域を、出力文字列・拒否・原本不変から独立に検査。"""
    from packages.frontend.src.web_app.native_format import (
        css_style,
        display,
        edit_kind,
        typed_special,
        validate_style,
    )

    for kind, value, expected in (
        ("date", "2024-02-29", {"kind": "date", "value": "2024-02-29"}),
        ("time", "08:09:10", {"kind": "time", "value": "08:09:10"}),
        ("datetime", "2024-02-29T08:09:10", {"kind": "datetime", "value": "2024-02-29T08:09:10"}),
        ("boolean", "True", {"kind": "boolean", "value": True}),
        ("boolean", "False", {"kind": "boolean", "value": False}),
        ("error", "#REF!", {"kind": "error", "value": "#REF!"}),
        ("date", "", {"kind": "blank", "value": None}),
    ):
        assert typed_special(value, kind) == expected
        assert edit_kind({"input": expected}) == (kind if value else "text")
    for kind, value in (
        ("date", "2024/02/29"),
        ("time", "24:00"),
        ("datetime", "2024-02-29 08:09"),
        ("boolean", "true"),
        ("text", "x"),
    ):
        with expected_error(ValueError):
            typed_special(value, kind)
    for style in (
        {"unsafe": "x"},
        {"foreground": "url(x)"},
        {"number_format": "decimal:7"},
        {"bold": 1},
        {"indent": True},
    ):
        with expected_error(ValueError):
            validate_style(style)
    assert validate_style({"bold": None}) == {"bold": None}
    for number, style, expected in (
        (0, {"zero": "blank"}, ""),
        (0, {"zero": "zero"}, "0"),
        (-1234.5, {"number_format": "group:1"}, "-1,234.5"),
        (1.25, {"number_format": "decimal:1"}, "1.3"),
        (12.6, {"number_format": "integer"}, "13"),
        (7, {"number_format": "unknown-old"}, "7"),
    ):
        cell = {"input": {"kind": "number", "value": number}, "style": style}
        before = copy.deepcopy(cell)
        assert display(cell) == expected
        assert cell == before
    cell = {"input": {"kind": "datetime", "value": "2024-02-29T08:09:10"}, "style": {"number_format": "time"}}
    assert display(cell) == "08:09:10"
    cell["style"]["number_format"] = "datetime"
    assert display(cell) == "2024-02-29 08:09:10"
    assert css_style({"foreground": "url(bad)", "font_size": True, "font": "unknown"}) == ""
    assert set(
        css_style(
            {"orientation": "rotated", "underline": True, "strikethrough": True, "indent": 2, "wrap": False}
        ).split(";")
    ) == {
        "writing-mode:vertical-rl",
        "text-orientation:sideways",
        "text-decoration:underline line-through",
        "text-indent:2em",
        "white-space:pre",
    }


def pyodide_grid_empty_history_and_hidden_boundary(expected_error):
    """履歴・シート・選択端・表示範囲の不正操作で原本に変更がない。"""
    grid = Grid(new_table(DOC, "境界", 3, 3))
    before = copy.deepcopy(grid.table)
    for operation, message in (
        (grid.undo, "戻せる"),
        (grid.redo, "やり直せる"),
        (lambda: grid.choose_sheet(2), "シート"),
        (lambda: grid.move_handle("unknown", 1, 1), "範囲の端"),
    ):
        with expected_error(ValueError, match=message):
            operation()
        assert grid.table == before and grid.active == (0, 0)
    grid.choose_sheet(0)
    assert grid.active == (0, 0) and grid.undo_state == grid.redo_state == []
    grid.select(1, 0)
    grid.hide("row")
    hidden = copy.deepcopy(grid.table)
    with expected_error(ValueError, match="表示中"):
        grid.select(1, 0)
    assert grid.table == hidden
    grid.select(0, 0)
    grid.move(1, 0)
    assert grid.active == (2, 0)
    grid.select(2, 2)
    assert grid.tab(1) is False and grid.active == (2, 2)
    grid.select(0, 0)
    assert grid.tab(-1) is False and grid.active == (0, 0)


def pyodide_merged_perimeter_is_not_internal_border(expected_error):
    """結合セルの一つの描画位置と外周・非表示境界を、既知のSVG線座標で照合。"""
    from urllib.parse import unquote

    from packages.frontend.src.web_app.native_borders import border_value
    from packages.frontend.src.web_app.native_merges import Merges, perimeter_css

    grid = Grid(new_table(DOC, "外周", 4, 4))
    grid.select(0, 0)
    grid.select(1, 1, extend=True)
    border = border_value("solid", 1, "#112233")
    grid.borders("outer", border)
    grid.merge("rectangle", False, confirmed=True)
    view = Merges(grid.sheet)
    assert view.layout(0, 1, range(4), range(4)) is None
    assert view.layout(0, 0, range(4), range(4)) == ((0, 1, 0, 1), [0, 1], [0, 1])
    assert view.layout(1, 0, [1, 2, 3], range(4)) == ((0, 1, 0, 1), [1], [0, 1])
    css = unquote(view.format((0, 1, 0, 1), [0, 1], [0, 1], range(4), range(4)))
    assert css.count('stroke="#112233"') == 8
    assert "M 0.0 0 L 50.0 0" in css and "M 0 0.0 L 0 50.0" in css
    assert "M 50.0 0 L 50.0 100" not in css
    assert perimeter_css([]) == ""
    for kind, expected in (
        ("dotted", 'stroke-dasharray="1 2"'),
        ("dashed", 'stroke-dasharray="4 3"'),
        ("double", 'mask id="merged-edge-0"'),
    ):
        raw = unquote(perimeter_css([(0, 0, 10, 0, border_value(kind, 1, "#112233"))]))
        assert expected in raw
    before = copy.deepcopy(grid.sheet)
    with expected_error(ValueError):
        grid.border_edges({(0, 0, "right")}, border)
    assert grid.sheet == before


def pyodide_tsv_errors_and_atomic_boundaries(expected_error):
    """不正TSV・結合・非表示・範囲超過の拒否でグリッドを変更しない。"""
    from packages.frontend.src.web_app.native_batch import matrix, parse_tsv

    for raw, message in (("", "文字列"), ('"unclosed', "形式"), ("x" * 8001, "8,000文字")):
        with expected_error(ValueError, match=message):
            parse_tsv(raw)
    grid = Grid(new_table(DOC, "範囲", 1000, 100))
    before = copy.deepcopy(grid.sheet)
    with expected_error(ValueError, match="5,000以内"):
        matrix(grid.sheet, (0, 50, 0, 99))
    assert grid.sheet == before
    small = Grid(new_table(DOC, "不可視", 3, 3))
    small.select(1, 0)
    small.hide("row")
    before = copy.deepcopy(small.sheet)
    with expected_error(ValueError, match="非表示"):
        matrix(small.sheet, (0, 2, 0, 2))
    assert small.sheet == before
