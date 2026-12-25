"""実装とUIの表計算上限、候補性能の母集団、保存再試行を独立に照合する。"""

import copy
import json
from pathlib import Path

import pytest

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
FIXTURE_ROWS = 240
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
    """式・集計・グラフ・取込・UIの同一定数と、初期性能案が保存上限を超える事実を明示する。"""
    c = limits.capacity()
    assert LIMITS == {"row": c["rows"], "column": c["columns"]}
    assert formulas.MAX_FORMULA == c["formula_text"] and formulas.MAX_TOKENS == c["formula_tokens"]
    assert (
        formulas.MAX_REFERENCE == c["formula_references"]
        and formulas.MAX_DEPTH == c["formula_depth"]
        and formulas.MAX_FORMULAS == c["formulas"]
        and formulas.MAX_OPERATIONS == c["formula_operations"]
    )
    assert pivots.MAX_OUTPUT == c["pivot_output"] and charts.POINTS == c["chart_points"]
    assert (
        imp.MAX_FILE == c["import_file"]
        and imp.MAX_EXPANDED == c["import_expanded"]
        and imp.MAX_PARTS == c["import_parts"]
    )
    large = performance_book(rows=limits.CANDIDATE_ROWS, columns=limits.CANDIDATE_COLUMNS)
    assert limits.CANDIDATE_ROWS * limits.CANDIDATE_COLUMNS > c["cells"]
    # Even the sparse formula-per-row version exceeds the current normalized 100 KB storage limit.
    assert len(json.dumps(large, ensure_ascii=False, separators=(",", ":")).encode()) > c["workbook_bytes"]
    assert (
        limits.PERF_SAMPLES == 30
        and limits.CANDIDATE_INPUT_P95_MS == 100
        and limits.CANDIDATE_DERIVED_P95_MS == 1000
    )


def test_native_capacity_backend_schema_and_storage():
    """APIスキーマと正規化保存上限は同一正本を使い、初期候補を拒否する。"""
    c = limits.capacity()
    large = performance_book(rows=limits.CANDIDATE_ROWS, columns=limits.CANDIDATE_COLUMNS)
    assert Sheet.model_json_schema()["properties"]["cells"]["maxItems"] == c["cells"]
    assert Workbook.model_json_schema()["x-normalized-max-bytes"] == c["workbook_bytes"]
    with pytest.raises(ValueError, match="100 KB"):
        Workbook.model_validate(large)
    legal = Workbook.model_validate(performance_book())
    assert (
        len(legal.model_dump_json().encode())
        == json.loads(Path("tests/e2e/native_perf_contract.json").read_text())["normalizedBytes"]
        <= c["workbook_bytes"]
    )


def test_native_capacity_cells_text_and_formula_boundaries():
    """セル数、Unicode文字、式文字/トークン/参照/計算量の直前・一致・超過を実検査する。"""
    sheet = new_table(DOC, "境界", limits.ROWS, limits.COLUMNS)["sheets"][0]
    for n in (limits.ROWS - 1, limits.ROWS):
        assert len(new_table(DOC, "行", n, 1)["sheets"][0]["rows"]) == n
    with pytest.raises(ValueError):
        new_table(DOC, "行", limits.ROWS + 1, 1)
    for n in (limits.COLUMNS - 1, limits.COLUMNS):
        assert len(new_table(DOC, "列", 1, n)["sheets"][0]["columns"]) == n
    with pytest.raises(ValueError):
        new_table(DOC, "列", 1, limits.COLUMNS + 1)
    for n in (limits.FORMULA_TEXT - 1, limits.FORMULA_TEXT):
        assert len(formulas.tokens('="' + ("a" * (n - 3)) + '"')) == 1
    with pytest.raises(formulas.FormulaLimit):
        formulas.tokens('="' + ("a" * (limits.FORMULA_TEXT - 2)) + '"')
    for n in (limits.FORMULA_TOKENS - 1, limits.FORMULA_TOKENS):
        assert len(formulas.tokens("=" + "+" * n)) == n
    with pytest.raises(formulas.FormulaLimit):
        formulas.tokens("=" + "+" * (limits.FORMULA_TOKENS + 1))
    calc = formulas.Calculator(sheet)
    calc.spend(limits.FORMULA_OPERATIONS - 1)
    calc.spend(1)
    with pytest.raises(formulas.FormulaLimit):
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
    with pytest.raises(formulas.FormulaLimit):
        formulas.Calculator(large)


def test_native_capacity_backend_cells_unicode_limit():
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
            with pytest.raises(ValueError):
                Sheet.model_validate(data)
        else:
            assert len(Sheet.model_validate(data).cells) == count
    for n in (limits.CELL_TEXT - 1, limits.CELL_TEXT):
        assert Value.model_validate({"kind": "text", "value": "😀" * n}).value == "😀" * n
    with pytest.raises(ValueError):
        Value.model_validate({"kind": "text", "value": "😀" * (limits.CELL_TEXT + 1)})


def test_native_capacity_pivot_chart_and_import_boundaries():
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
    with patch.object(pivots, "MAX_OUTPUT", cells - 1), pytest.raises(ValueError, match="集計結果"):
        pivots.compute(sheet, p, b["tables"][0])
    chart = b["chart_views"][0]
    points = len(charts.compute(b, chart)["items"]) * len(chart["series"])
    for n in (points, points + 1):
        with patch.object(charts, "POINTS", n):
            assert len(charts.compute(b, chart)["items"]) == points
    with patch.object(charts, "POINTS", points - 1), pytest.raises(ValueError, match="点数"):
        charts.compute(b, chart)
    for n in (limits.IMPORT_FILE - 1, limits.IMPORT_FILE):
        imp.check_raw(b"x" * n)
    with pytest.raises(ValueError):
        imp.check_raw(b"x" * (limits.IMPORT_FILE + 1))
    import io
    import zipfile

    from tests.test_spreadsheet_import import package

    raw = package()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        expanded = sum(i.file_size for i in archive.infolist())
    with patch.object(imp, "MAX_EXPANDED", expanded):
        assert imp.Xlsx(raw).sheets
    with patch.object(imp, "MAX_EXPANDED", expanded - 1), pytest.raises(ValueError):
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
        "normalizedBytes": 97718,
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


def test_native_capacity_real_reference_pivot_chart_limits():
    """参照5,000・実集計5,000・実点数1,000の直前・一致・超過を数え、上限を縮小しない。"""
    base = new_table(DOC, "参照", 51, 100)["sheets"][0]
    calc = formulas.Calculator(base)
    for end in ("CV49", "CV50"):
        assert calc.evaluate(("range", "A1", end))[0] == "range"
    with pytest.raises(formulas.FormulaLimit):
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
            with pytest.raises(ValueError, match="集計結果"):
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
            with pytest.raises(ValueError, match="点数"):
                charts.compute(b, chart)
        else:
            assert len(charts.compute(b, chart)["items"]) * 2 == rows_count * 2


def test_native_capacity_syntax_cache_equivalence():
    """構文キャッシュは値・依存・エラーを再利用せず、各編集と元表の完全再計算に一致する。"""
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
    grid.select(1, 2)
    grid.write("=B2/0", kind="formula")
    assert grid.cell()["result"]["value"] == "#DIV/0!"
    grid.undo()
    assert grid.cell()["result"]["value"] == 1974
    grid.redo()
    assert grid.cell()["result"]["value"] == "#DIV/0!"
    assert formulas.equivalent(grid.sheet)
    before_failure = copy.deepcopy(grid.table)
    from unittest.mock import patch

    with patch.object(formulas, "MAX_TOKENS", 2), pytest.raises(formulas.FormulaLimit):
        grid.write("=B2*2", kind="formula")
    assert grid.table == before_failure
    grid.write("=B3*2", kind="formula")
    assert grid.cell()["result"]["value"] == 6
    assert formulas.equivalent(grid.sheet)
