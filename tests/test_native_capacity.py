"""実装とUIの表計算上限、候補性能の母集団、保存再試行を独立に照合する。"""

import copy
import json
from pathlib import Path

from packages.backend.src.spreadsheet import Sheet, Value, Workbook
from packages.frontend.src.web_app.native_grid import LIMITS
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src import spreadsheet_chart as charts
from packages.model.src import spreadsheet_formula as formulas
from packages.model.src import spreadsheet_import as imp
from packages.model.src import spreadsheet_limits as limits
from packages.model.src import spreadsheet_pivot as pivots
from tests.test_native_spreadsheets import create, database, login
from tests.test_native_spreadsheets import table_client as table_client

DOC = "a" * 32
FIXTURE_ROWS = 1000
FIXTURE_COLUMNS = 20


def performance_book(document=DOC, rows=FIXTURE_ROWS, columns=FIXTURE_COLUMNS):
    sheet = {
        "id": "sheet",
        "name": "性能表",
        "rows": [{"id": f"r{i + 1}"} for i in range(rows)],
        "columns": [{"id": f"c{i + 1}"} for i in range(columns)],
        "cells": [],
        "calculation_version": 1,
    }
    for col, name in enumerate(("部署", "単価", "金額"), 1):
        sheet["cells"].append({"row": "r1", "column": f"c{col}", "input": {"kind": "text", "value": name}})
    for n in range(2, rows + 1):
        dep = ("営業", "総務", "人事", "開発")[(n - 2) % 4]
        sheet["cells"].extend(
            [
                {"row": f"r{n}", "column": "c1", "input": {"kind": "text", "value": dep}},
                {"row": f"r{n}", "column": "c2", "input": {"kind": "number", "value": n}},
                {
                    "row": f"r{n}",
                    "column": "c3",
                    "input": {"kind": "blank", "value": None},
                    "formula": f"=B{n}*2",
                    "result": {"kind": "number", "value": n * 2},
                },
            ]
        )
    sheet["pivot_views"] = [
        {
            "id": "p205",
            "source": {"first_row": "r1", "last_row": f"r{rows}", "first_column": "c1", "last_column": "c3"},
            "table": None,
            "destination": {"row": "r1", "column": "c5"},
            "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
            "columns": [],
            "values": [{"column": "c3", "aggregate": "sum", "ratio": "none"}],
            "scope": "all",
            "row_depth": 1,
            "column_depth": 0,
            "filters": [],
        }
    ]
    table = {"id": document + "/performance", "name": "性能検証表", "sheets": [sheet]}
    book = {
        "format_version": 1,
        "document": document,
        "tables": [table],
        "placements": [{"section": 1, "table": table["id"]}],
    }
    chart = {
        "id": document + "/perfchart",
        "table": table["id"],
        "sheet": "sheet",
        "range": None,
        "named": None,
        "pivot": "p205",
        "kind": "bar",
        "orientation": "columns",
        "scope": "all",
        "title": "部署別金額",
        "alt": "部署別の確定値",
        "x_label": "部署",
        "y_label": "金額",
        "unit": "円",
        "legend": True,
        "labels": True,
        "width": 640,
        "height": 360,
    }
    fields = charts.fields(book, chart)
    chart.update(
        category=fields[0][0],
        series=[
            {"field": fields[1][0], "name": "金額", "color": "#2458b8", "stroke": "solid", "marker": "circle"}
        ],
    )
    book["chart_views"] = [chart]
    book["chart_placements"] = [{"section": 1, "chart": chart["id"]}]
    return book


def test_native_capacity_shared_contract_and_candidate():
    """式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。"""
    c = limits.capacity()
    assert LIMITS == {"row": c["rows"], "column": c["columns"]}
    assert formulas.MAX_FORMULA == c["formula_text"] and formulas.MAX_TOKENS == c["formula_tokens"]
    assert (
        formulas.MAX_REFERENCE == c["formula_references"]
        and formulas.MAX_DEPTH == c["formula_depth"]
        and formulas.MAX_FORMULAS == c["formulas"]
        and formulas.MAX_OPERATIONS == c["formula_operations"]
        and formulas.MAX_SECONDS == c["formula_seconds"] == 5
    )
    assert pivots.MAX_OUTPUT == c["pivot_output"] and charts.POINTS == c["chart_points"]
    assert (
        imp.MAX_FILE == c["import_file"]
        and imp.MAX_EXPANDED == c["import_expanded"]
        and imp.MAX_PARTS == c["import_parts"]
    )
    large = performance_book(rows=limits.CANDIDATE_ROWS, columns=limits.CANDIDATE_COLUMNS)
    assert limits.CANDIDATE_ROWS * limits.CANDIDATE_COLUMNS > c["cells"]
    data = large["tables"][0]["sheets"][0]
    assert len(data["cells"]) == 3000 <= c["cells"]
    assert sum(bool(cell.get("formula")) for cell in data["cells"]) == 999
    assert imp.normalized_book_bytes(large) == 402986 <= c["workbook_bytes"]
    assert (
        limits.PERF_SAMPLES == 30
        and limits.CANDIDATE_INPUT_P95_MS == 100
        and limits.CANDIDATE_DERIVED_P95_MS == 1000
    )


def test_native_capacity_backend_schema_and_storage(expected_error):
    """1,000行の表と集計・グラフは保存でき、追加の入力で正規化後500 KBを超えれば拒否する。"""
    c = limits.capacity()
    large = performance_book(rows=limits.CANDIDATE_ROWS, columns=limits.CANDIDATE_COLUMNS)
    assert Sheet.model_json_schema()["properties"]["cells"]["maxItems"] == c["cells"]
    assert Workbook.model_json_schema()["x-normalized-max-bytes"] == c["workbook_bytes"]
    assert Workbook.model_validate(large).tables[0].sheets[0].rows[-1].id == "r1000"
    for n in range(13):
        large["tables"][0]["sheets"][0]["cells"].append(
            {"row": f"r{n + 1}", "column": "c20", "input": {"kind": "text", "value": "x" * 8000}}
        )
    with expected_error(ValueError, match="500 KB"):
        Workbook.model_validate(large)
    legal = Workbook.model_validate(performance_book())
    assert (
        len(legal.model_dump_json().encode())
        == json.loads(Path("tests/e2e/native_perf_contract.json").read_text())["normalizedBytes"]
        <= c["workbook_bytes"]
    )


def test_native_capacity_cells_text_and_formula_boundaries(expected_error):
    """セル数、Unicode文字、式文字/トークン/参照/計算量の直前・一致・超過を実検査する。"""
    sheet = new_table(DOC, "境界", limits.ROWS, limits.COLUMNS)["sheets"][0]
    for n in (limits.ROWS - 1, limits.ROWS):
        assert len(new_table(DOC, "行", n, 1)["sheets"][0]["rows"]) == n
    with expected_error(ValueError):
        new_table(DOC, "行", limits.ROWS + 1, 1)
    for n in (limits.COLUMNS - 1, limits.COLUMNS):
        assert len(new_table(DOC, "列", 1, n)["sheets"][0]["columns"]) == n
    with expected_error(ValueError):
        new_table(DOC, "列", 1, limits.COLUMNS + 1)
    for n in (limits.FORMULA_TEXT - 1, limits.FORMULA_TEXT):
        assert len(formulas.tokens('="' + ("a" * (n - 3)) + '"')) == 1
    with expected_error(formulas.FormulaLimit):
        formulas.tokens('="' + ("a" * (limits.FORMULA_TEXT - 2)) + '"')
    for n in (limits.FORMULA_TOKENS - 1, limits.FORMULA_TOKENS):
        assert len(formulas.tokens("=" + "+" * n)) == n
    with expected_error(formulas.FormulaLimit):
        formulas.tokens("=" + "+" * (limits.FORMULA_TOKENS + 1))
    calc = formulas.Calculator(sheet)
    calc.spend(limits.FORMULA_OPERATIONS - 1)
    calc.spend(1)
    with expected_error(formulas.FormulaLimit):
        calc.spend(1)
    for count in (limits.FORMULAS - 1, limits.FORMULAS):
        large = copy.deepcopy(sheet)
        large["cells"] = [
            {
                "row": f"r{i + 1}",
                "column": "c1",
                "input": {"kind": "blank", "value": None},
                "formula": "=1",
                "result": {"kind": "number", "value": 1},
            }
            for i in range(count)
        ]
        assert len(formulas.Calculator(large).formulas) == count
    large["cells"].append(
        {
            "row": "r1",
            "column": "c2",
            "input": {"kind": "blank", "value": None},
            "formula": "=1",
            "result": {"kind": "number", "value": 1},
        }
    )
    with expected_error(formulas.FormulaLimit):
        formulas.Calculator(large)


def test_native_capacity_backend_cells_unicode_limit(expected_error):
    """APIへ保存するセル数・Unicode文字数の直前/一致/超過を拒否境界で検査する。"""
    sheet = new_table(DOC, "境界", limits.ROWS, limits.COLUMNS)["sheets"][0]
    for count in (limits.CELLS - 1, limits.CELLS, limits.CELLS + 1):
        data = copy.deepcopy(sheet)
        data["cells"] = [
            {
                "row": f"r{i // limits.COLUMNS + 1}",
                "column": f"c{i % limits.COLUMNS + 1}",
                "input": {"kind": "number", "value": 1},
            }
            for i in range(count)
        ]
        if count > limits.CELLS:
            with expected_error(ValueError):
                Sheet.model_validate(data)
        else:
            assert len(Sheet.model_validate(data).cells) == count
    for n in (limits.CELL_TEXT - 1, limits.CELL_TEXT):
        assert Value.model_validate({"kind": "text", "value": "😀" * n}).value == "😀" * n
    with expected_error(ValueError):
        Value.model_validate({"kind": "text", "value": "😀" * (limits.CELL_TEXT + 1)})


def test_native_capacity_pivot_chart_and_import_boundaries(expected_error):
    """集計・グラフ・ZIP展開を同じ上限で拒否し、正規化保存容量の近傍を独立に確認する。"""
    b = performance_book()
    sheet = b["tables"][0]["sheets"][0]
    p = sheet["pivot_views"][0]
    result = pivots.compute(sheet, p, b["tables"][0])
    assert result["matrix"][-1][1]["value"] == sum(n * 2 for n in range(2, FIXTURE_ROWS + 1))
    from unittest.mock import patch

    cells = (len(result["matrix"]) + 1) * len(result["headers"])
    for n in (cells, cells + 1):
        with patch.object(pivots, "MAX_OUTPUT", n):
            assert pivots.compute(sheet, p, b["tables"][0])["matrix"] == result["matrix"]
    with patch.object(pivots, "MAX_OUTPUT", cells - 1), expected_error(ValueError, match="集計結果"):
        pivots.compute(sheet, p, b["tables"][0])
    chart = b["chart_views"][0]
    points = len(charts.compute(b, chart)["items"]) * len(chart["series"])
    for n in (points, points + 1):
        with patch.object(charts, "POINTS", n):
            assert len(charts.compute(b, chart)["items"]) == points
    with patch.object(charts, "POINTS", points - 1), expected_error(ValueError, match="点数"):
        charts.compute(b, chart)
    for n in (limits.IMPORT_FILE - 1, limits.IMPORT_FILE):
        imp.check_raw(b"x" * n)
    with expected_error(ValueError):
        imp.check_raw(b"x" * (limits.IMPORT_FILE + 1))
    import io
    import zipfile

    from tests.test_spreadsheet_import import package

    raw = package()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        expanded = sum(i.file_size for i in archive.infolist())
    with patch.object(imp, "MAX_EXPANDED", expanded):
        assert imp.Xlsx(raw).sheets
    with patch.object(imp, "MAX_EXPANDED", expanded - 1), expected_error(ValueError):
        imp.Xlsx(raw)
    with patch.object(imp, "MAX_EXPANDED", expanded + 1):
        assert imp.Xlsx(raw).sheets


def test_native_capacity_browser_fixture_exact():
    """ブラウザーの測定母集団と純粋な合成原本が同じ内容であることを確認する。"""
    fixture = performance_book()
    assert json.loads(Path("tests/e2e/native_perf_fixture.json").read_text()) == fixture
    contract = json.loads(Path("tests/e2e/native_perf_contract.json").read_text())
    sheet = fixture["tables"][0]["sheets"][0]
    assert contract == {
        "samples": limits.PERF_SAMPLES,
        "warmup": limits.PERF_WARMUP,
        "inputTarget": limits.CANDIDATE_INPUT_P95_MS,
        "derivedTarget": limits.CANDIDATE_DERIVED_P95_MS,
        "originalRows": limits.CANDIDATE_ROWS,
        "originalColumns": limits.CANDIDATE_COLUMNS,
        "rows": len(sheet["rows"]),
        "columns": len(sheet["columns"]),
        "storedCells": len(sheet["cells"]),
        "normalizedBytes": 402986,
    }


def test_native_capacity_idempotent_personal_retry(table_client, monkeypatch):
    """応答消失後の同一ID・同一内容を読取で再送し、確定行/世代不変、別要求・旧版を拒否する。"""
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(c)
    native = performance_book(doc["id"])
    body = {
        "title": "測定",
        "text": "## 明細\n<!--表計算:"
        + native["tables"][0]["id"]
        + "-->\n<!--グラフ:"
        + native["chart_views"][0]["id"]
        + "-->",
        "expected": doc["sequence"],
        "generation": 0,
        "retry_id": "a" * 32,
        "spreadsheet": native,
        "attachments": [],
    }
    path = "/api/documents/" + doc["id"] + "/personal-draft"
    response = c.put(path, json=body)
    assert response.status_code == 200, response.text
    saved = response.json()
    prior = database()
    retry = c.put(path, json=body)
    assert retry.status_code == 200 and retry.json() == saved
    assert database() == prior
    for changed in (
        body | {"title": "異なる"},
        body | {"retry_id": "b" * 32},
        body | {"cover_attachment": None},
        body | {"generation": 1},
    ):
        assert c.put(path, json=changed).status_code == 409
        assert database() == prior
    login("reader")
    assert c.put(path, json=body).status_code == 403
    assert database() == prior
    login("owner")
    second = body | {"generation": 1, "retry_id": "c" * 32, "title": "次"}
    assert c.put(path, json=second).status_code == 200
    assert c.get(path).json()["draft"]["generation"] == 2
    assert c.put(path, json=body).status_code == 409


def test_native_capacity_real_reference_pivot_chart_limits(expected_error):
    """参照5,000・実集計5,000・実点数1,000の直前・一致・超過を数え、上限を縮小しない。"""
    base = new_table(DOC, "参照", 51, 100)["sheets"][0]
    calc = formulas.Calculator(base)
    for end in ("CV49", "CV50"):
        assert calc.evaluate(("range", "A1", end))[0] == "range"
    with expected_error(formulas.FormulaLimit):
        calc.evaluate(("range", "A1", "CV51"))
    # Distinct row/column groups create the complete result matrix, including totals.
    sheet = new_table(DOC, "集計", 100, 3)["sheets"][0]
    config = {
        "id": "cap",
        "source": {"first_row": "r1", "last_row": "r99", "first_column": "c1", "last_column": "c3"},
        "table": None,
        "destination": {"row": "r1", "column": "c1"},
        "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
        "columns": [{"column": "c2", "group": "value", "direction": "asc"}],
        "values": [{"column": "c3", "aggregate": "sum", "ratio": "none"}],
        "scope": "all",
        "row_depth": 1,
        "column_depth": 1,
        "filters": [],
    }
    for groups, expected in ((47, 4900), (48, 5000), (49, 5100)):
        sheet["cells"] = [
            {"row": f"r{i + 2}", "column": f"c{c + 1}", "input": {"kind": "number", "value": v}}
            for i in range(98)
            for c, v in enumerate((i % groups, i, 1))
        ]
        if expected > limits.PIVOT_OUTPUT:
            with expected_error(ValueError, match="集計結果"):
                pivots.compute(sheet, config)
        else:
            output = pivots.compute(sheet, config)
            assert (len(output["matrix"]) + 1) * len(output["headers"]) == expected
    table = new_table(DOC, "点数", 501 + 1, 3)
    s = table["sheets"][0]
    s["cells"] = [
        {"row": f"r{i + 1}", "column": f"c{c + 1}", "input": {"kind": "number", "value": i + c + 1}}
        for i in range(502)
        for c in range(3)
    ]
    b = {"tables": [table]}
    chart = {
        "id": DOC + "/c",
        "table": table["id"],
        "sheet": s["id"],
        "range": {"first_row": "r1", "last_row": "r501", "first_column": "c1", "last_column": "c3"},
        "named": None,
        "pivot": None,
        "kind": "bar",
        "orientation": "columns",
        "scope": "all",
        "category": "c1",
        "series": [
            {"field": "c2", "name": "x", "color": "#2458b8", "stroke": "solid", "marker": "circle"},
            {"field": "c3", "name": "y", "color": "#334455", "stroke": "solid", "marker": "circle"},
        ],
        "title": "点数",
        "alt": "点数",
        "x_label": "",
        "y_label": "",
        "unit": "",
        "legend": True,
        "labels": True,
        "width": 640,
        "height": 360,
    }
    for rows_count in (499, 500, 501):
        chart["range"]["last_row"] = f"r{rows_count + 1}"
        if rows_count * 2 > limits.CHART_POINTS:
            with expected_error(ValueError, match="点数"):
                charts.compute(b, chart)
        else:
            assert len(charts.compute(b, chart)["items"]) * 2 == rows_count * 2


def test_native_capacity_syntax_cache_equivalence(expected_error):
    """構文と限定四則式の再利用は変更入力・依存・上限を隠さず、各編集の完全再計算に一致する。"""
    from unittest.mock import patch

    from packages.frontend.src.web_app.native_grid import Grid

    original = performance_book()["tables"][0]
    before = copy.deepcopy(original)
    grid = Grid(original)
    grid.select(1, 1)
    for text in ("100", "200", "0", "987"):
        grid.write(text, kind="number")
        expected, problems, links = formulas.recalculate(grid.sheet)
        assert grid.sheet == expected
        assert grid.render_diagnostics[1:] == ((problems, links), {})
        assert grid.cell(1, 2)["result"]["value"] == int(text) * 2
    assert original == before
    assert 0 < len(grid._syntax_cache) <= limits.FORMULAS
    assert 0 < len(grid._arithmetic_cache) <= limits.FORMULAS
    grid.select(1, 2)
    grid.write("=B2/0", kind="formula")
    assert grid.cell()["result"]["value"] == "#DIV/0!"
    grid.undo()
    assert grid.cell()["result"]["value"] == 1974
    grid.redo()
    assert grid.cell()["result"]["value"] == "#DIV/0!"
    assert formulas.equivalent(grid.sheet)
    before_failure = copy.deepcopy(grid.table)
    with patch.object(formulas, "MAX_TOKENS", 2):
        with expected_error(formulas.FormulaLimit):
            grid.write("=B2*2", kind="formula")
    assert grid.table == before_failure
    grid.write("=B3*2", kind="formula")
    assert grid.cell()["result"]["value"] == 6
    assert formulas.equivalent(grid.sheet)

    # The optimized value-tree copy owns nested cells, axes and formatting; no prior snapshot
    # can be altered by later in-place dimension/format operations.
    from packages.frontend.src.web_app.native_grid import copy_value_tree

    independent = copy_value_tree(grid.table)
    independent["sheets"][0]["rows"][0]["size"] = 70
    independent["sheets"][0]["cells"][0]["input"]["value"] = "変更"
    assert grid.table["sheets"][0]["rows"][0].get("size") != 70
    assert grid.table["sheets"][0]["cells"][0]["input"]["value"] != "変更"
    before_resize = copy.deepcopy(grid.table)
    assert isinstance(grid.snapshot()[0], str)
    assert json.loads(grid.snapshot()[0]) == before_resize
    grid.select(0, 0)
    grid.resize("row", 73)
    grid.undo()
    assert grid.table == before_resize
    assert grid.pivot_results() == pivots.observations(grid.sheet, grid.table)
    assert 0 < len(grid._pivot_tokens) <= limits.FORMULAS
    # A syntactically changed formula and changed token budget cannot reuse an old scan.
    with patch.object(formulas, "MAX_TOKENS", 2):
        assert pivots.observations(grid.sheet, grid.table, grid._pivot_tokens) == pivots.observations(
            grid.sheet, grid.table
        )
    grid.select(1, 2)
    grid.write("=E2", kind="formula")
    cached = grid.pivot_results()
    assert cached == pivots.observations(grid.sheet, grid.table)
    assert "参照" in cached[0]["p205"]["error"]
    grid.undo()
    assert grid.pivot_results() == pivots.observations(grid.sheet, grid.table)

    # The chart's same-scope result may reuse only the current validated pivot observation;
    # another scope still computes a distinct matrix and rejects overlapping output before either.
    book = performance_book()
    table = book["tables"][0]
    sheet = table["sheets"][0]
    chart = book["chart_views"][0]
    pivot = sheet["pivot_views"][0]
    sheet["rows"][9]["hidden"] = True
    original_compute = pivots.compute
    calls = []

    def counted(*args, **kwargs):
        calls.append(args[1]["scope"])
        return original_compute(*args, **kwargs)

    with patch.object(pivots, "compute", counted):
        all_rows = charts.compute(book, chart)
        assert calls == ["all"]
        calls.clear()
        visible = charts.compute(book, {**chart, "scope": "visible"})
        assert calls == ["all", "visible"]
    assert all_rows != visible
    assert all_rows == charts.compute(book, chart)
    assert visible == charts.compute(book, {**chart, "scope": "visible"})
    pivot["destination"] = {"row": "r2", "column": "c1"}
    with expected_error(ValueError, match="集計を更新してください"):
        charts.compute(book, chart)
    with expected_error(ValueError, match="集計を更新してください"):
        charts.compute(book, {**chart, "scope": "visible"})
    fallback = {"legacy_tuple": ("値", [True, 1.5, None])}
    copied = copy_value_tree(fallback)
    copied["legacy_tuple"][1][0] = False
    assert fallback["legacy_tuple"][1] == [True, 1.5, None]
    tokens = {}
    with patch.object(formulas, "MAX_FORMULAS", 1):
        assert list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2")
        assert list(formulas.cached_tokens("=B3", tokens)) == formulas.tokens("=B3")
        assert len(tokens) == 1
        assert list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2")
    small = Grid(new_table(DOC, "履歴容量", 1, 1))
    for count in range(1, 36):
        small.write(f"入力{count}😀", kind="text")
    assert len(small.undo_state) == 32
    for _ in range(32):
        small.undo()
    assert small.cell()["input"]["value"] == "入力3😀"
    with expected_error(ValueError, match="戻せる操作"):
        small.undo()
    for _ in range(32):
        small.redo()
    assert small.cell()["input"]["value"] == "入力35😀"
    with expected_error(ValueError, match="やり直せる操作"):
        small.redo()

    # Explicitly inspect every formula's value, diagnostics, direct dependency and operation budget.
    sheet = performance_book()["tables"][0]["sheets"][0]
    syntax, arithmetic = {}, {}
    first = formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic)
    full = first.calculate()
    assert len(arithmetic) == 999
    unchanged = formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic)
    assert unchanged.calculate() == full
    assert unchanged.operations == first.operations and unchanged.depths == first.depths

    # No evaluator call is necessary for identical simple raw numeric inputs in this fixture.
    def unexpectedly_evaluated(*_args):
        raise AssertionError("不変の検証済み四則式を再評価しました。")

    with patch.object(formulas.Calculator, "evaluate", unexpectedly_evaluated):
        assert formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic).calculate() == full
    for changed_value in (0, 35, -3, 999.25):
        amended = copy.deepcopy(sheet)
        amended["cells"][4]["input"]["value"] = changed_value
        fast = formulas.Calculator(amended, syntax, arithmetic)
        independent = formulas.Calculator(copy.deepcopy(amended))
        assert fast.calculate() == independent.calculate()
        assert fast.operations == independent.operations and fast.depths == independent.depths
    # A cache hit does not waive the full operation budget. It charges every arithmetic leaf.
    with patch.object(formulas, "MAX_OPERATIONS", first.operations - 1):
        with expected_error(formulas.FormulaLimit):
            formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic).calculate()
        with expected_error(formulas.FormulaLimit):
            formulas.Calculator(copy.deepcopy(sheet)).calculate()
    for expression, input_value in (
        ("=B2/0", {"kind": "number", "value": 3}),
        ("=B2*2", {"kind": "text", "value": "数値でない"}),
        ("=C3+2", {"kind": "number", "value": 3}),
        ("=SUM(B2:B3)", {"kind": "number", "value": 3}),
        ("=B9999*2", {"kind": "number", "value": 3}),
        ("=3-B2", {"kind": "number", "value": 3}),
        ("=B2/B3", {"kind": "number", "value": 3}),
        ("=B2+B2", {"kind": "blank", "value": None}),
        ("=B2^2", {"kind": "number", "value": 3}),
        ("=B2*TRUE", {"kind": "number", "value": 3}),
        ("=B2+B3", {"kind": "boolean", "value": True}),
        ("=1+2", {"kind": "number", "value": 3}),
    ):
        amended = copy.deepcopy(sheet)
        amended["cells"][4]["input"] = input_value
        amended["cells"][5]["formula"] = expression
        fast = formulas.Calculator(amended, syntax, arithmetic)
        independent = formulas.Calculator(copy.deepcopy(amended))
        assert fast.calculate() == independent.calculate()
        assert fast.operations == independent.operations and fast.depths == independent.depths
    # Decimal traps inherited into the local context cannot reuse an earlier successful division.
    from decimal import Inexact, localcontext

    division = copy.deepcopy(sheet)
    division["cells"][5]["formula"] = "=B2/7"
    formulas.Calculator(copy.deepcopy(division), syntax, arithmetic).calculate()
    with localcontext() as context:
        context.traps[Inexact] = True
        fast = formulas.Calculator(copy.deepcopy(division), syntax, arithmetic)
        independent = formulas.Calculator(copy.deepcopy(division))
        assert fast.calculate() == independent.calculate()
        assert fast.operations == independent.operations
    # The result cache is scoped to the table's sheet ID and bounded even across sheets.
    small = new_table(DOC, "算術キャッシュ境界", 1, 2)["sheets"][0]
    small["cells"] = [
        {"row": "r1", "column": "c1", "input": {"kind": "number", "value": 3}},
        {"row": "r1", "column": "c2", "input": {"kind": "blank", "value": None}, "formula": "=A1*2"},
    ]
    limited = {}
    with patch.object(formulas, "MAX_FORMULAS", 1):
        for identifier in ("first", "second", "first"):
            small["id"] = identifier
            calc = formulas.Calculator(copy.deepcopy(small), value_cache=limited)
            fresh = formulas.Calculator(copy.deepcopy(small))
            assert calc.calculate() == fresh.calculate()
            assert calc.operations == fresh.operations and len(limited) == 1
            assert next(iter(limited))[0] == identifier


def test_native_capacity_page_selection():
    """表の先頭・前後・末尾へ移動し、非表示行を除き結合範囲を同じページで読める。"""
    from packages.frontend.src.web_app.native_merges import Merges

    sheet = performance_book()["tables"][0]["sheets"][0]
    sheet["merges"] = [{"first_row": "r30", "last_row": "r35", "first_column": "c7", "last_column": "c8"}]
    view = Merges(sheet)
    rows, cols = list(range(1000)), list(range(20))
    assert view.pages(rows[:60], cols, 59) == (rows[:60], {})
    first, links = view.pages(rows, cols, 31)
    assert first == rows[:35]
    assert links == {"先頭へ": 0, "前のページ": 0, "次のページ": 35, "末尾へ": 995}
    assert view.layout(29, 6, first, cols) == ((29, 34, 6, 7), list(range(29, 35)), [6, 7])
    assert view.layout(30, 7, first, cols) is None
    assert view.layout(42, 5, first, cols) is None
    last, buttons = view.pages(rows, cols, links["末尾へ"])
    assert last == rows[995:]
    assert buttons == {"先頭へ": 0, "前のページ": 965, "次のページ": 995, "末尾へ": 995}
    visible = [r for r in rows if r not in (0, 1, 29, 95, 301, 999)]
    seen = []
    start = visible[0]
    while True:
        page, actions = view.pages(visible, cols, start)
        if 30 in page:
            assert view.layout(30, 6, page, cols) == ((29, 34, 6, 7), list(range(30, 35)), [6, 7])
        assert page[0] == start and actions["先頭へ"] == 2
        seen.extend(page)
        if actions["次のページ"] == start:
            break
        assert actions["次のページ"] > start
        start = actions["次のページ"]
    assert seen == visible


def test_native_capacity_incremental_edits(expected_error):
    """数値の連続変更と取り消しで、式・参照先・集計・グラフが全件計算に一致し、保護と計算上限を守る。"""
    from unittest.mock import patch

    from packages.frontend.src.web_app.native_grid import Grid

    book = performance_book(rows=80)
    chart = book["chart_views"][0]
    grid = Grid(book["tables"][0])
    assert grid.indexed_cells()[(79, 2)]["result"]["value"] == 160
    grid.select(1, 1)
    grid.write("37", kind="number")
    assert grid._numeric is not None
    assert grid._numeric.cost == 4 * 79
    untouched = copy.deepcopy(grid.table)
    with patch.object(formulas, "MAX_OPERATIONS", 4 * 79 - 1), expected_error(formulas.FormulaLimit):
        grid.write("38", kind="number")
    assert grid.table == untouched
    cache = copy.deepcopy(grid._numeric.calc.value_cache)
    with (
        patch.object(formulas, "monotonic", side_effect=[100.0] + [106.0] * 20),
        expected_error(formulas.FormulaLimit, match="計算時間"),
    ):
        grid.write("38", kind="number")
    assert grid.table == untouched and grid._numeric.calc.value_cache == cache
    with (
        patch.object(formulas, "monotonic", return_value=grid._numeric.calc.deadline + 10),
        patch.object(formulas.Calculator, "calculate", side_effect=AssertionError("不要な全件計算")),
    ):
        grid.write("38", kind="number")
    assert grid.cell(1, 2)["result"]["value"] == 76
    assert grid.pivot_results() == pivots.observations(grid.sheet, grid.table)
    grid.undo()
    assert grid.table == untouched
    grid.redo()
    assert grid.cell(1, 2)["result"]["value"] == 76

    for row, number in ((79, "-4"), (1, "1.125"), (66, "0"), (1, "71"), (2, "18"), (9, "18")):
        grid.select(row, 1)
        old = copy.deepcopy(grid.table)
        grid.write(number, kind="number")
        expected, errors, links = formulas.recalculate(grid.sheet)
        assert grid.sheet == expected and grid.render_diagnostics[1] == (errors, links)
        assert grid.pivot_results() == pivots.observations(expected, grid.table)
        active = {**book, "tables": [grid.table]}
        preview = grid.sheet, grid.pivot_results()[0]
        assert charts.observation(active, chart, preview=preview) == charts.observation(active, chart)
        assert charts.observation(book, chart, preview=preview) == charts.observation(book, chart)
        assert old != grid.table
    grid.select(1, 1)
    grid.write("0", kind="number")
    prior = copy.deepcopy(grid.table)
    grid.write("120", kind="number")
    grid.resize("row", 71)
    grid.undo()
    grid.undo()
    assert grid.table == prior
    grid.redo()
    grid.redo()
    assert grid.cell(1, 2)["result"]["value"] == 240 and grid.sheet["rows"][1]["size"] == 71
    # 見出し・集計軸・比率、通常の式依存、分母ゼロによるエラーは完全再計算と照合する。
    for change in ("axis", "ratio", "reference", "division", "overflow"):
        table = copy.deepcopy(book["tables"][0])
        sheet = table["sheets"][0]
        pivot = sheet["pivot_views"][0]
        if change == "axis":
            pivot["rows"][0]["column"] = "c2"
            sheet["rows"].extend({"id": f"r{n}"} for n in range(81, 84))
        if change == "ratio":
            pivot["values"][0]["ratio"] = "column"
        if change == "reference":
            sheet["cells"][5]["formula"] = "=C3*2"
        if change == "division":
            sheet["cells"][5]["formula"] = "=4/B2"
        grid = Grid(table)
        grid.select(1, 1)
        grid.write("4", kind="number")
        assert (grid._numeric is None) == (change == "reference")
        grid.write("500000000000000" if change == "overflow" else "0", kind="number")
        assert grid.pivot_results() == pivots.observations(grid.sheet, grid.table)
        assert grid.sheet == formulas.recalculate(grid.sheet)[0]
        if change == "division":
            assert grid.cell(1, 2)["result"]["value"] == "#DIV/0!"
        if change == "overflow":
            assert grid.pivot_results()[0]["p205"]["matrix"][-1][1]["value"] == "#NUM!"
    grid = Grid(book["tables"][0])
    grid.select(1, 1)
    grid.write("9", kind="number")
    grid.select(1, 2)
    grid.write("7", kind="number")
    assert grid.cell()["input"]["value"] == 7 and "formula" not in grid.cell()
    grid.select(1, 4)
    with expected_error(ValueError, match="集計結果"):
        grid.write("4", kind="number")


def pyodide_personal_draft_response_consistency():
    """実HTTPとは分離するが同じ応答の省略、順序、表の値を独立期待値で照合する。"""
    from packages.frontend.src.web_app import editor

    body = {
        "title": "合成",
        "text": "本文",
        "reason": None,
        "expected": 3,
        "generation": 0,
        "attachments": [],
        "metadata": ["tag"],
        "cover_attachment": None,
        "retry_id": "a" * 32,
    }
    saved = {k: v for k, v in body.items() if k != "retry_id"} | {"generation": 1}
    # QA232's actual backend reconciliation stays separate. In pure WASM,
    # verify the same omission, ordering and deeply nested value boundaries.
    attachments = [{"name": "表紙.png", "data": "YQ=="}, {"name": "資料.txt", "data": "YWJj"}]
    raw_sheet = {
        "name": "表",
        "hidden": False,
        "table_formula": False,
        "data_tables": [],
        "rows": [{"id": "r1", "hidden": None}],
        "cells": [{"result": {"kind": "number", "value": 8}, "style": {"font": None}}],
    }
    raw = {"tables": [{"sheets": [raw_sheet]}], "removed_charts": []}
    normalized_sheet = {
        "name": "表",
        "rows": [{"id": "r1"}],
        "cells": [{"result": {"kind": "number", "value": 8}, "style": {}}],
    }
    normalized = {"tables": [{"sheets": [normalized_sheet]}]}
    sent = body | {"attachments": attachments, "cover_attachment": "表紙.png", "spreadsheet": raw}
    accepted = saved | {
        "attachments": attachments,
        "cover_attachment": "表紙.png",
        "spreadsheet": normalized,
    }
    assert editor.draft_response_matches(sent, accepted)
    assert not editor.draft_response_matches(sent, accepted | {"attachments": list(reversed(attachments))})
    assert not editor.draft_response_matches(sent, accepted | {"cover_attachment": None})
    changed_sheet = normalized_sheet | {"cells": [{"result": {"kind": "number", "value": 999}, "style": {}}]}
    assert not editor.draft_response_matches(
        sent, accepted | {"spreadsheet": {"tables": [{"sheets": [changed_sheet]}]}}
    )


def test_personal_draft_response_consistency(table_client, monkeypatch):
    """添付・属性・カバー・表の送信内容と実HTTPの保存結果を照合し、不一致を保存完了と扱わない。"""
    import base64

    from packages.backend.src.api import app, principal
    from packages.frontend.src.web_app.editor import draft_response_matches
    from packages.tools.testing.storage_trace import object_snapshot, snapshot
    from tests.test_api import fixture_png
    from tests.test_native_spreadsheets import managed_workbook, payload

    pyodide_personal_draft_response_consistency()
    client = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    app.dependency_overrides[principal] = lambda: ("owner", False, True)
    field = client.put("/api/metadata/qa232", json={"label": "分類", "visibility": "全員"})
    assert field.status_code == 200, field.text
    tag = client.post("/api/groups", json={"kind": "qa232", "name": "合成分類", "leaders": ["owner"]})
    assert tag.status_code == 201, tag.text
    login("owner")
    doc = create(client, approval=False)
    published = client.post("/api/documents/" + doc["id"] + "/revisions", json=payload(doc))
    assert published.status_code == 201
    doc = published.json()
    native = managed_workbook(doc["id"])
    # 明示した無効/空の任意値をサーバーが正常に省略する。要求の欠落と混同しない。
    native["removed_charts"] = []
    first_sheet = native["tables"][0]["sheets"][0]
    first_sheet.update(hidden=False, table_formula=False, data_tables=[])
    first_sheet["rows"][0]["hidden"] = None
    first_sheet["cells"][0]["style"]["font"] = None
    fields = payload(doc, native)
    attachments = [
        {"name": "表紙.png", "data": base64.b64encode(fixture_png()).decode()},
        {"name": "資料.txt", "data": "YWJj"},
    ]
    body = {
        "title": "未完成下書き",
        "text": "## 明細\n" + fields["sections"][0]["text"],
        "reason": "作業理由",
        "expected": doc["sequence"],
        "generation": 0,
        "retry_id": "a" * 32,
        "attachments": attachments,
        "metadata": [tag.json()["id"]],
        "cover_attachment": "表紙.png",
        "spreadsheet": native,
    }
    before = snapshot(), object_snapshot()
    path = "/api/documents/" + doc["id"] + "/personal-draft"
    response = client.put(path, json=body)
    assert response.status_code == 200, response.text
    saved = response.json()
    assert draft_response_matches(body, saved)
    assert saved["spreadsheet"] == Workbook.model_validate(native).model_dump()
    assert saved["spreadsheet"] != native  # サーバーによる正常な既定値補完は誤拒否しない。
    assert "removed_charts" not in saved["spreadsheet"]
    assert "hidden" not in saved["spreadsheet"]["tables"][0]["sheets"][0]
    assert saved["attachments"] == attachments and saved["cover_attachment"] == body["cover_attachment"]
    assert saved["metadata"] == body["metadata"]
    prior = snapshot(), object_snapshot()
    assert before[1] == prior[1] and before[0]["doc", doc["id"]][1]["published"] == doc["published"]
    assert prior[0]["doc", doc["id"]][1]["published"] == doc["published"]
    for bad in (
        saved | {"attachments": list(reversed(attachments))},
        saved | {"attachments": [attachments[0], attachments[1] | {"data": "eA=="}]},
        saved | {"metadata": []},
        saved | {"cover_attachment": None},
        saved | {"spreadsheet": {}},
    ):
        assert not draft_response_matches(body, bad)
    wrong = copy.deepcopy(saved)
    wrong["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] = 999
    assert not draft_response_matches(body, wrong)
    retry = client.put(path, json=body)
    assert retry.status_code == 200 and retry.json() == saved
    assert draft_response_matches(body, retry.json()) and (snapshot(), object_snapshot()) == prior
    # 正しい修正は別再試行IDと最新世代を使い、元公開版は変更しない。
    newer = body | {
        "generation": 1,
        "retry_id": "b" * 32,
        "metadata": [],
        "cover_attachment": None,
        "attachments": [attachments[1]],
    }
    second = client.put(path, json=newer)
    assert second.status_code == 200 and draft_response_matches(newer, second.json())
    assert client.get(path).json()["draft"] == second.json()
    assert snapshot()["doc", doc["id"]][1]["published"] == doc["published"] and object_snapshot() == before[1]


def test_native_data_model_business_routes(expected_error):
    """実行環境の実import先で値・抽出・計算・集計・表示・拒否を同じ業務入力から独立観測する。"""
    from importlib import import_module

    from packages.frontend.src.web_app import native_data_model as adapter
    from packages.frontend.src.web_app.native_grid import Grid

    modules = {
        "chart_engine": "spreadsheet_chart",
        "data_engine": "spreadsheet_data_table",
        "layout_engine": "spreadsheet_layout",
        "limit_engine": "spreadsheet_limits",
        "pivot_engine": "spreadsheet_pivot",
        "rule_engine": "spreadsheet_rules",
        "workbook_engine": "spreadsheet_workbook",
    }
    # 実環境の名前空間は異なるが、CPython/Wasmの双方で全観測点を実行する。
    package, prefix = ("packages.frontend.src.web_app", "packages.model.src.") if adapter.__package__ else ("", "")
    assert adapter.__package__ == package
    assert adapter.__name__ == (package + "." if package else "") + "native_data_model"
    assert set(adapter.__all__) == set(modules)
    for alias, name in modules.items():
        assert getattr(adapter, alias) is import_module(prefix + name)

    # 4部署、7件の単価と倍額式。結果はfixture生成器からではなく業務上の値を独立指定する。
    original = performance_book(rows=8, columns=8)
    source = original["tables"][0]["sheets"][0]
    source["rows"].extend({"id": f"r{i}"} for i in range(9, 15))
    source["pivot_views"][0]["destination"]["row"] = "r9"
    pristine = copy.deepcopy(original)
    grid = Grid(original["tables"][0])
    grid.select(0, 0)
    grid.select(7, 2, True)
    named = grid.create_named("部署別金額")
    grid.select(1, 1)
    grid.rule_set(
        "validation_rules",
        {
            "kind": "integer",
            "minimum": {"kind": "number", "value": 1},
            "maximum": {"kind": "number", "value": 10},
            "choices": [],
            "formula": None,
            "mode": "reject",
            "allow_blank": False,
        },
    )
    before = copy.deepcopy(grid.table)
    sheet = grid.sheet
    data = adapter.data_engine
    assert [data.cells(sheet)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16]
    assert data.stats(sheet, data.table(sheet, named)) == (7, 7)
    assert adapter.rule_engine.violations(sheet) == []
    invalid = copy.deepcopy(sheet)
    data.cells(invalid)[1, 1]["input"]["value"] = 0
    with expected_error(ValueError, match="B2"):
        adapter.rule_engine.check_edit(sheet, invalid, ((1, 1),))
    assert grid.table == before
    capacity = adapter.limit_engine.capacity()
    assert (capacity["rows"], capacity["columns"], capacity["cells"], capacity["workbook_bytes"]) == (
        1000,
        100,
        5000,
        500000,
    )
    # 上限はlayout入口の実拒否にも使用され、元シートを変えない。
    with expected_error(ValueError, match="行列数"):
        adapter.layout_engine.add(grid.table, "too-large", "過大", capacity["rows"] + 1, 1)
    assert grid.table == before
    layout = adapter.layout_engine.active(grid.table)
    assert layout["initial_sheet"] == sheet["id"]
    calculated, problems, links = adapter.workbook_engine.recalculate(layout)
    current = adapter.layout_engine.require_sheet(calculated, sheet["id"])
    assert [data.cells(current)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16]
    assert not problems[sheet["id"]]
    assert links[(sheet["id"], 1, 2)] == {(sheet["id"], 1, 1)}
    assert adapter.workbook_engine.equivalent(calculated)
    config = current["pivot_views"][0]
    results = adapter.pivot_engine.compute(current, config, calculated)
    wanted = {"営業": 16, "総務": 20, "人事": 24, "開発": 10}
    assert {r[0]["value"]: r[1]["value"] for r in results["matrix"][:-1]} == {
        "text:" + k: v for k, v in wanted.items()
    }
    assert results["matrix"][-1][1]["value"] == 70
    chart = original["chart_views"][0]
    published = original | {"tables": [calculated]}
    observed = adapter.chart_engine.compute(published, chart)
    assert {r["label"]: r["values"][0] for r in observed["items"]} == {"text:" + k: v for k, v in wanted.items()}
    grid.filter_named(
        named,
        {"column": sheet["columns"][0]["id"], "mode": "values", "values": [{"kind": "text", "value": "営業"}]},
    )
    assert data.stats(grid.sheet, data.table(grid.sheet, named)) == (2, 7)
    assert data.visible_rows(grid.sheet) == [0, 1, 5, 8, 9, 10, 11, 12, 13]
    visible = adapter.pivot_engine.compute(grid.sheet, config | {"scope": "visible"}, grid.table)
    assert visible["matrix"][-1][1]["value"] == 16
    shown = adapter.chart_engine.compute(original | {"tables": [grid.table]}, chart | {"scope": "visible"})
    assert [(r["label"], r["values"]) for r in shown["items"]] == [("text:営業", [16])]
    assert original == pristine and before["sheets"][0] == sheet
