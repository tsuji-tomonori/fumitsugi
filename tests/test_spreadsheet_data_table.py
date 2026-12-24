"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""

import copy

from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src.spreadsheet_data_table import (
    column_labels,
    filtered_rows,
    named_range,
    sort_table,
    stats,
    table,
    validate_filter,
    value_choices,
)
from packages.model.src.spreadsheet_formula import equivalent

DOC = "d" * 32


def model():
    g = Grid(new_table(DOC, "明細", 8, 6))
    for c, name in enumerate(("部署", "商品", "日付", "単価", "金額")):
        g.select(0, c)
        g.write(name)
    for r, (dep, product, day, price) in enumerate(
        (("営業", "A", "2024-02-29", 1000), ("総務", "C", "2024-03-01", 3000), ("営業", "B", "2024-01-01", 2500)),
        1,
    ):
        for c, (value, kind) in enumerate(
            ((dep, "text"), (product, "text"), (day, "date"), (str(price), "number"))
        ):
            g.select(r, c)
            g.write(value, kind=kind)
        g.select(r, 4)
        g.write(f"=D{r + 1}*1", kind="formula")
    for c, formula in enumerate(("=SUM(E2:E4)", "=SUBTOTAL(9,E2:E4)", "=SUBTOTAL(109,E2:E4)"), 3):
        g.select(5, c)
        g.write(formula, kind="formula")
    g.select(0, 0)
    g.select(3, 4, True)
    identifier = g.create_named("部門明細")
    return g, identifier


def condition(g, mode, c=0, **kwargs):
    return {"column": g.sheet["columns"][c]["id"], "mode": mode, **kwargs}


def test_named_table_sort_filters_and_subtotal():
    """型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。"""
    g, identifier = model()
    assert g.cell(5, 3)["result"]["value"] == 6500
    sales = condition(g, "values", values=[{"kind": "text", "value": "営業"}])
    g.filter_named(identifier, sales)
    assert filtered_rows(g.sheet) == {2}
    assert stats(g.sheet, table(g.sheet, identifier)) == (2, 3)
    assert g.cell(5, 3)["result"]["value"] == 6500
    assert g.cell(5, 4)["result"]["value"] == 3500
    assert g.cell(5, 5)["result"]["value"] == 3500
    g.select(1, 0)
    g.move(1, 0)
    assert g.active == (3, 0)
    g.select(1, 0)
    g.hide("row")
    assert g.cell(5, 4)["result"]["value"] == 3500
    assert g.cell(5, 5)["result"]["value"] == 2500
    g.unhide("row")
    assert g.cell(5, 5)["result"]["value"] == 3500
    g.filter_named(identifier, condition(g, "number", 3, lower={"kind": "number", "value": 2000}))
    assert stats(g.sheet, table(g.sheet, identifier)) == (1, 3)
    assert g.cell(5, 4)["result"]["value"] == 2500
    g.filter_named(identifier, clear_column=g.sheet["columns"][3]["id"])
    assert g.cell(5, 4)["result"]["value"] == 3500
    g.filter_named(identifier, clear_all=True)
    assert g.cell(5, 4)["result"]["value"] == 6500
    ids = [row["id"] for row in g.sheet["rows"]]
    details = {
        row["id"]: [g.cell(i, c)["input"] for c in range(4)]
        for i, row in enumerate(g.sheet["rows"])
        if 1 <= i <= 3
    }
    g.sort_named(identifier, [{"column": g.sheet["columns"][4]["id"], "kind": "number", "direction": "asc"}])
    assert [row["id"] for row in g.sheet["rows"]][1:4] == [ids[1], ids[3], ids[2]]
    for i in (1, 2, 3):
        assert [g.cell(i, c)["input"] for c in range(4)] == details[g.sheet["rows"][i]["id"]]
        assert g.cell(i, 4)["formula"] == f"=D{i + 1}*1"
    assert g.cell(5, 3)["result"]["value"] == 6500
    assert g.cell(5, 3)["formula"] == "=SUM(E2:E4)"
    assert equivalent(g.sheet)
    g.sort_named(
        identifier,
        [
            {"column": g.sheet["columns"][0]["id"], "kind": "text", "direction": "asc"},
            {"column": g.sheet["columns"][2]["id"], "kind": "date", "direction": "asc"},
        ],
    )
    assert [g.cell(i, 1)["input"]["value"] for i in (1, 2, 3)] == ["B", "A", "C"]
    same = sort_table(
        g.sheet, identifier, [{"column": g.sheet["columns"][0]["id"], "kind": "text", "direction": "asc"}]
    )
    assert [r["id"] for r in same["rows"]] == [r["id"] for r in g.sheet["rows"]]
    assert [label for _, label in column_labels(g.sheet, table(g.sheet, identifier))] == [
        "A 部署",
        "B 商品",
        "C 日付",
        "D 単価",
        "E 金額",
    ]
    assert len(value_choices(g.sheet, table(g.sheet, identifier), g.sheet["columns"][0]["id"])) == 2


def test_named_table_append_and_atomic_guards(expected_error):
    """追記時の列式・書式、列名/結合/型/範囲の拒否と履歴を検証する。"""
    g, identifier = model()
    g.select(3, 4)
    g.format({"bold": True, "background": "#e6edf6", "number_format": "currency:JPY:0"})
    old = copy.deepcopy(g.sheet)
    g.append_named(identifier)
    assert stats(g.sheet, table(g.sheet, identifier)) == (4, 4)
    assert g.cell(4, 4)["formula"] == "=D5*1"
    assert g.cell(4, 4)["result"]["value"] == 0
    assert g.cell(4, 4)["style"]["bold"]
    assert g.cell(4, 4)["style"]["number_format"] == "currency:JPY:0"
    assert g.cell(4, 3)["input"]["kind"] == "blank" if g.cell(4, 3) else True
    g.select(4, 3)
    g.write("4000", kind="number")
    assert g.cell(4, 4)["result"]["value"] == 4000
    assert g.cell(6, 3)["result"]["value"] == 6500  # 既存A1範囲は自動で拡張しない。
    g.undo()
    g.undo()
    assert g.sheet == old
    stable = copy.deepcopy(g.sheet)
    g.select(0, 1)
    with expected_error(ValueError):
        g.write("部署")
    assert g.sheet == stable
    with expected_error(ValueError):
        g.write("")
    assert g.sheet == stable
    with expected_error(ValueError):
        g.hide("column")
    assert g.sheet == stable
    g.select(1, 0)
    g.select(2, 1, True)
    with expected_error(ValueError):
        g.merge("rectangle", False)
    assert g.sheet == stable
    with expected_error(ValueError):
        g.create_named("重複")
    assert g.sheet == stable
    with expected_error(ValueError):
        g.sort_named(identifier, [{"column": g.sheet["columns"][0]["id"], "kind": "number", "direction": "asc"}])
    assert g.sheet == stable
    with expected_error(ValueError):
        g.filter_named(identifier, condition(g, "number", 4, lower={"kind": "number", "value": 1}))
    assert g.sheet == stable
    with expected_error(ValueError):
        g.filter_named(
            identifier,
            condition(
                g,
                "date",
                2,
                lower={"kind": "date", "value": "2024-03-01"},
                upper={"kind": "date", "value": "2024-01-01"},
            ),
        )
    assert g.sheet == stable
    g.filter_named(identifier, condition(g, "contains", text="営"))
    assert stats(g.sheet, table(g.sheet, identifier)) == (2, 3)
    with expected_error(ValueError):
        g.append_named(identifier)
    g.select(1, 0)
    before = copy.deepcopy(g.sheet)
    with expected_error(ValueError):
        g.write('="営業"', kind="formula")
    assert g.sheet == before
    g.filter_named(identifier, condition(g, "blank"))
    assert stats(g.sheet, table(g.sheet, identifier)) == (0, 3)
    assert g.cell(5, 4)["result"]["value"] == 0
    g.filter_named(identifier, condition(g, "nonblank"))
    assert stats(g.sheet, table(g.sheet, identifier)) == (3, 3)
    g.filter_named(identifier, condition(g, "date", 2, lower={"kind": "date", "value": "2024-02-29"}))
    assert stats(g.sheet, table(g.sheet, identifier)) == (2, 3)
    g.filter_named(identifier, clear_all=True)
    g.select(6, 0)
    g.write("=SUM(E2:E3)", kind="formula")
    before = copy.deepcopy(g.sheet)
    with expected_error(ValueError):
        g.sort_named(identifier, [{"column": g.sheet["columns"][4]["id"], "kind": "number", "direction": "asc"}])
    assert g.sheet == before


def test_reader_named_view_is_temporary_and_typed(expected_error):
    """読者操作は公開版・時刻・原本を変更せず、型付き条件と定義異常を拒む。"""
    g, identifier = model()
    g.select(7, 0)
    g.write("=NOW()", kind="formula")
    saved = copy.deepcopy(g.table)
    reader = Grid(saved)
    reader.filter_named(identifier, condition(reader, "contains", text="総務"), temporary=True)
    reader.sort_named(
        identifier,
        [{"column": reader.sheet["columns"][4]["id"], "kind": "number", "direction": "desc"}],
        temporary=True,
    )
    assert reader.cell(5, 3)["result"]["value"] == 6500
    assert reader.cell(5, 4)["result"]["value"] == 3000
    assert reader.sheet["calculation_at"] == saved["sheets"][0]["calculation_at"]
    assert saved == g.table
    sheet = g.sheet
    for bad in (
        {"mode": "unknown"},
        {"mode": "values", "values": [{"kind": "text", "value": "x"}, {"kind": "text", "value": "x"}]},
        {"mode": "contains", "text": ""},
        {"mode": "number"},
        {"mode": "number", "lower": {"kind": "text", "value": "1"}},
        {"mode": "blank", "text": "x"},
    ):
        with expected_error(ValueError):
            validate_filter(bad)
    bad = copy.deepcopy(sheet)
    bad["data_tables"] = []
    bad["cells"][0]["input"] = {"kind": "blank", "value": None}
    with expected_error(ValueError):
        named_range(bad, (0, 3, 0, 4), "bad", "名前")


def test_named_table_model_rejects_invalid_layout_and_types(expected_error):
    """独立モデルへの不正構造・型・選択外操作、時刻型と空欄の安定順序を検査する。"""
    from packages.model.src.spreadsheet_data_table import bounds, comparable, matches, validate_tables

    g, identifier = model()
    source = g.sheet
    with expected_error(ValueError):
        table(source, "missing")
    with expected_error(ValueError):
        value_choices(source, table(source, identifier), "unknown")
    for reason in (
        "missing",
        "one-row",
        "name",
        "duplicates",
        "limit",
        "merge",
        "filter-column",
        "filter-duplicate",
    ):
        broken = copy.deepcopy(source)
        t = table(broken, identifier)
        if reason == "missing":
            t["range"]["last_row"] = "unknown"
        elif reason == "one-row":
            t["range"]["last_row"] = t["range"]["first_row"]
        elif reason == "name":
            t["name"] = ""
        elif reason == "duplicates":
            broken["data_tables"].append(copy.deepcopy(t))
        elif reason == "limit":
            broken["data_tables"] = [copy.deepcopy(t) for _ in range(21)]
        elif reason == "merge":
            broken["merges"] = [{**t["range"]}]
        elif reason == "filter-column":
            t["filters"] = [condition(g, "values", 5, values=[])]
        else:
            t["filters"] = [condition(g, "values", values=[]), condition(g, "blank")]
        with expected_error(ValueError):
            validate_tables(broken)
    with expected_error(ValueError):
        sort_table(source, identifier, [])
    with expected_error(ValueError):
        sort_table(source, identifier, [{"column": "unknown", "kind": "text", "direction": "asc"}])
    broken = copy.deepcopy(source)
    broken["pivots"] = [{"id": "x"}]
    with expected_error(ValueError):
        sort_table(
            broken, identifier, [{"column": source["columns"][0]["id"], "kind": "text", "direction": "asc"}]
        )
    for value in (
        {"kind": "datetime", "value": "2024-02-29T08:00"},
        {"kind": "time", "value": "08:30"},
        {"kind": "boolean", "value": True},
    ):
        assert comparable(value) is not None
    with expected_error(ValueError):
        comparable({"kind": "error", "value": "#REF!"})
    assert not matches({"kind": "text", "value": "a"}, {"mode": "number", "lower": {"kind": "number", "value": 1}})
    g.append_named(identifier)
    row_id = g.sheet["rows"][4]["id"]
    g.sort_named(identifier, [{"column": g.sheet["columns"][0]["id"], "kind": "text", "direction": "desc"}])
    assert g.sheet["rows"][4]["id"] == row_id
    assert bounds(g.sheet, table(g.sheet, identifier)) == (0, 4, 0, 4)


def test_native_named_table_name_pure_contract(expected_error):
    """明細名のUnicode境界と空白を純Gridと共有正本で照合し、拒否後の原本を保持する。"""
    from packages.model.src.spreadsheet_data_table import NAME_MAX_CHARACTERS, validate_table_name

    assert NAME_MAX_CHARACTERS == 200
    initial, _ = model()
    source = copy.deepcopy(initial.table)
    source["sheets"][0].pop("data_tables")
    for invalid in ("", "  ", "表" * 201, "😀" * 201):
        g = Grid(copy.deepcopy(source))
        g.select(0, 0)
        g.select(3, 4, True)
        before = copy.deepcopy(g.table)
        with expected_error(ValueError, match="1〜200文字"):
            validate_table_name(invalid)
        with expected_error(ValueError, match="1〜200文字"):
            g.create_named(invalid)
        assert g.table == before
    for valid in ("表", "😀" * 199, "😀" * 200):
        g = Grid(copy.deepcopy(source))
        g.select(0, 0)
        g.select(3, 4, True)
        validate_table_name(valid)
        identifier = g.create_named(valid)
        assert table(g.sheet, identifier)["name"] == valid


def test_native_named_table_name_contract(expected_error):
    """明細名の実Grid境界とバックエンド保存契約をCPythonで照合する。"""
    from packages.backend.src.spreadsheet import Sheet

    test_native_named_table_name_pure_contract(expected_error)
    initial, _ = model()
    source = copy.deepcopy(initial.table)
    source["sheets"][0].pop("data_tables")
    for valid in ("表", "😀" * 199, "😀" * 200):
        g = Grid(copy.deepcopy(source))
        g.select(0, 0)
        g.select(3, 4, True)
        identifier = g.create_named(valid)
        assert table(g.sheet, identifier)["name"] == valid
        stored = Sheet.model_validate(g.sheet)
        assert stored.data_tables[0].name == valid
        rejected = copy.deepcopy(g.sheet)
        rejected["data_tables"][0]["name"] = "😀" * 201
        with expected_error(ValueError):
            Sheet.model_validate(rejected)
        assert table(g.sheet, identifier)["name"] == valid
