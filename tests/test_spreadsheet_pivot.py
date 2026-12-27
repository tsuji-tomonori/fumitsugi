"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""

import copy

from packages.model.src import spreadsheet_pivot as p
from tests.test_spreadsheet_data_table import condition, model


def fixture():
    g, identifier = model()
    sheet = g.sheet
    sheet["rows"].extend({"id": f"more-r{i}"} for i in range(20))
    sheet["columns"].extend({"id": f"more-c{i}"} for i in range(30))
    cols = [x["id"] for x in sheet["columns"]]
    config = {
        "id": "pivot",
        "table": identifier,
        "source": None,
        "destination": {"row": sheet["rows"][8]["id"], "column": cols[0]},
        "rows": [{"column": cols[0], "group": "value", "direction": "asc"}],
        "columns": [],
        "values": [{"column": cols[4], "aggregate": a, "ratio": "none"} for a in ("sum", "count", "average")],
        "scope": "all",
        "row_depth": 1,
        "column_depth": 0,
        "filters": [],
    }
    return g, config


def test_pivot_typed_hierarchy_totals_and_ratios():
    """ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。"""
    g, cfg = fixture()
    cols = [c["id"] for c in g.sheet["columns"]]
    before = copy.deepcopy(g.sheet)
    result = p.compute(g.sheet, cfg)
    assert [line[0]["value"] for line in result["matrix"]] == ["営業", "総務", "総計"]
    for literal, typed in (
        ("総計", ()),
        ("空欄", (("blank", None),)),
        ("真", (("boolean", True),)),
        ("偽", (("boolean", False),)),
        ("数値 1", (("number", 1),)),
        ("年月 2024-01", (("month", "2024-01"),)),
        ("エラー #REF!", (("error", "#REF!"),)),
        ("営業 / A", (("text", "営業"), ("text", "A"))),
    ):
        assert p.label(typed) == literal
        assert p.label((("text", literal),)) == f"「{literal}」"
    assert p.label((("text", "営業 小計"),)) == "「営業 小計」"
    assert p.label((("error", "#REF!"),), stored=True) == "エラー:#REF!"
    assert [v["value"] for v in result["matrix"][0][1:]] == [3500, 2, 1750]
    assert result["matrix"][0][1]["rows"] == [g.sheet["rows"][i]["id"] for i in (1, 3)]
    assert result["matrix"][-1][1]["value"] == 6500
    cfg["rows"].append({"column": cols[1], "group": "value", "direction": "desc"})
    cfg["columns"] = [{"column": cols[2], "group": "month", "direction": "asc"}]
    cfg["row_depth"] = 2
    cfg["column_depth"] = 1
    cfg["values"] = [{"column": cols[4], "aggregate": "sum", "ratio": "row"}]
    result = p.compute(g.sheet, cfg)
    assert any("2024-01" in name for name in result["headers"])
    assert any("小計" in row[0]["value"] for row in result["matrix"])
    assert result["matrix"][-1][-1]["value"] == 1
    assert result["matrix"][-1][-1]["ratio"]
    cfg["row_depth"] = cfg["column_depth"] = 0
    assert len(p.compute(g.sheet, cfg)["matrix"]) == 1
    assert g.sheet == before


def test_pivot_visible_scope_updates_and_zero_rows():
    """表示行だけの集計と該当なし、明細追記後の再集計を確認する。"""
    g, cfg = fixture()
    cols = [c["id"] for c in g.sheet["columns"]]
    g.save_pivot(cfg)
    g.filter_named(cfg["table"], condition(g, "contains", text="営"))
    old = copy.deepcopy(g.sheet)
    cfg = copy.deepcopy(cfg)
    cfg["scope"] = "visible"
    g.save_pivot(cfg)
    assert p.observations(g.sheet)[0][cfg["id"]]["matrix"][-1][1]["value"] == 3500
    g.filter_named(cfg["table"], clear_all=True, temporary=True)
    assert p.observations(g.sheet)[0][cfg["id"]]["matrix"][-1][1]["value"] == 6500
    assert old["cells"] != g.sheet["cells"]  # SUBTOTALの再計算のみ
    cfg["filters"] = [condition(g, "date", 2, lower={"kind": "date", "value": "2025-01-01"})]
    g.save_pivot(cfg)
    result = p.observations(g.sheet)[0][cfg["id"]]
    assert result["included"] == []
    assert p.text(result["matrix"][0][1]) == "該当なし"
    cfg["filters"] = []
    g.save_pivot(cfg)
    g.append_named(cfg["table"])
    g.select(4, 0)
    g.write("営業")
    g.select(4, 3)
    g.write("500", kind="number")
    assert p.observations(g.sheet)[0][cfg["id"]]["matrix"][0][1]["value"] == 4000
    assert cols[4] == g.sheet["columns"][4]["id"]


def test_pivot_collision_refusal_and_immutable_cells(expected_error):
    """出力位置の衝突や直接編集を拒否し、既存値と集計定義を保持する。"""
    g, cfg = fixture()
    before = copy.deepcopy(g.sheet)
    bad = copy.deepcopy(cfg)
    bad["destination"] = {"row": g.sheet["rows"][0]["id"], "column": g.sheet["columns"][0]["id"]}
    with expected_error(ValueError):
        g.save_pivot(bad)
    assert g.sheet == before
    g.save_pivot(cfg)
    old = copy.deepcopy(g.sheet)
    g.select(8, 0)
    with expected_error(ValueError):
        g.write("上書き")
    assert g.sheet == old
    # 既存範囲外に新規明細が増えて衝突する場合、データは残し集計を失敗表示する。
    g.select(12, 1)
    g.write("残す")
    g.select(3, 0)
    g.write("別部門")
    result, _ = p.observations(g.sheet)
    assert result[cfg["id"]]["error"]
    assert g.cell(12, 1)["input"]["value"] == "残す"
    moved = copy.deepcopy(cfg)
    moved["destination"]["row"] = g.sheet["rows"][15]["id"]
    g.save_pivot(moved)
    assert not p.observations(g.sheet)[0][cfg["id"]]["error"]
    moved["values"][0]["column"] = "missing"
    with expected_error(ValueError):
        g.save_pivot(moved)
    # 型、零、空、エラーは同一視しない。
    values = [
        {"kind": "number", "value": 0},
        {"kind": "blank", "value": None},
        {"kind": "text", "value": "0"},
        {"kind": "error", "value": "#REF!"},
    ]
    assert p.aggregate(values, "count")["value"] == 3
    assert p.aggregate(values, "count_numbers")["value"] == 1
    assert p.aggregate(values, "sum")["kind"] == "error"
    assert p.aggregate(values[:3], "min")["value"] == 0
    assert p.aggregate(values[:3], "max")["value"] == 0
    assert p.aggregate(values[1:3], "average")["kind"] == "blank"
    assert p.ratio({"kind": "number", "value": 0}, {"kind": "number", "value": 0})["value"] == "#DIV/0!"


def test_pivot_validation_resource_and_reference_boundaries(expected_error, monkeypatch):
    """独立集計モデルの不正定義、参照境界、計算資源上限を拒否する。"""
    g, cfg = fixture()
    sheet = g.sheet
    cols = [c["id"] for c in sheet["columns"]]
    for changes in (
        {"source": p.address_range(sheet, (0, 3, 0, 4))},
        {"values": []},
        {"rows": cfg["rows"] * 2},
        {"rows": [{**cfg["rows"][0], "group": "invalid"}]},
        {"values": cfg["values"] * 2},
        {"row_depth": 2},
        {"scope": "unknown"},
        {"filters": [condition(g, "blank")] * 4},
        {"filters": [condition(g, "values", values=[])]},
        {"filters": [condition(g, "blank")] * 2},
        {"destination": {"row": "", "column": cols[0]}},
    ):
        with expected_error(ValueError):
            p.validate(sheet, cfg | changes)
    assert (
        p.compute(sheet, cfg | {"table": None, "source": p.address_range(sheet, (0, 3, 0, 4))})["matrix"][0][1][
            "value"
        ]
        == 3500
    )
    with expected_error(ValueError):
        p.source(sheet, {})
    assert p.aggregate([{"kind": "number", "value": 10**15}] * 2, "sum")["value"] == "#NUM!"
    assert p.text({"kind": "blank", "value": None}) == "空欄"
    assert p.text({"kind": "number", "value": 0.5, "ratio": True}) == "50.00%"
    assert p.text({"kind": "number", "value": 0}) == "0"
    assert p.ratio({"kind": "error", "value": "#REF!"}, {"kind": "number", "value": 2})["value"] == "#REF!"
    for label in (("blank", None), ("error", "#REF!"), ("text", "A")):
        assert p.order_key(label)
    result = p.compute(sheet, cfg)
    assert p.output(sheet, cfg, result)
    for row, col in (("missing", cols[0]), (sheet["rows"][-1]["id"], cols[0])):
        with expected_error(ValueError):
            p.output(sheet, cfg | {"destination": {"row": row, "column": col}}, result)
    changed = copy.deepcopy(sheet)
    changed["rows"][8]["hidden"] = True
    with expected_error(ValueError):
        p.output(changed, cfg, result)
    changed = copy.deepcopy(sheet)
    changed["merges"] = [p.address_range(sheet, (8, 8, 0, 1))]
    with expected_error(ValueError):
        p.output(changed, cfg, result)
    for expression in ("=A9", "=SUM(A9:B10)"):
        changed = copy.deepcopy(sheet)
        changed["cells"].append(
            {
                "row": sheet["rows"][20]["id"],
                "column": cols[0],
                "formula": expression,
                "input": {"kind": "blank", "value": None},
                "result": {"kind": "number", "value": 0},
            }
        )
        with expected_error(ValueError):
            p.output(changed, cfg, result)
    with monkeypatch.context() as change:
        change.setattr(p, "MAX_OUTPUT", 1)
        with expected_error(ValueError):
            p.compute(sheet, cfg)


def test_pivot_preserves_deleted_source_and_typed_group_distinctions():
    """集計元の削除後も定義を保持して失敗を示し、異なる型のグループを混同しない。"""
    g, cfg = fixture()
    sheet = g.sheet
    cfg["table"] = None
    cfg["source"] = p.address_range(sheet, (0, 3, 0, 4))
    sheet["data_tables"] = []
    g.save_pivot(cfg)
    g.select(0, 4)
    g.structure("column", "delete")
    assert p.observations(g.sheet)[0]["pivot"]["error"]
    assert g.sheet["pivot_views"][0]["id"] == "pivot"
    values = [("text", "a"), ("text", "A"), ("blank", None), ("error", "#REF!"), ("number", 0)]
    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)
