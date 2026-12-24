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
    invalid = copy.deepcopy(canonical)
    invalid["tables"][0]["sheets"][0]["rows"][1]["frozen"] = True
    with pytest.raises(ValueError, match="先頭から"):
        Workbook.model_validate(invalid)
