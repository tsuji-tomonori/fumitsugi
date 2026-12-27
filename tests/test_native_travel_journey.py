"""旅費業務の独立期待・実測証跡の欠落・誤りを拒否する受入正本。"""

import base64
import copy
import json

from packages.tools.ci.native_travel_receipt import (
    CAPTION,
    CASES,
    FIXTURE,
    GRAY,
    NAVY,
    STAGES,
    check_measurements,
    expected,
)
from tests.test_native_spreadsheets import approve, create, database, login
from tests.test_native_spreadsheets import table_client as table_client


def fixture_receipt():
    """合成の証跡検査器用入力。本物のブラウザー証跡としては使用しない。"""
    result = []
    for i, fixture in enumerate(json.loads(FIXTURE.read_text())):
        old, new = expected(fixture), expected(fixture, True)
        first, latest, immediate, document = (str(i * 4 + n) * 32 for n in (1, 2, 3, 4))

        def stored(values):
            return {
                "formulas": ["=C2*D2", "=C3*D3", "=C4*D4"],
                "amounts": values["amounts"],
                "sourceRange": "A1:E4",
                "mergedCaption": "A11:E11",
            }

        def drawn(values, revision):
            months = sorted(values["months"])
            matrix = [["行項目", *[f"{month} / 合計 E 金額" for month in months], "総計 / 合計 E 金額"]]
            for dept, amount in values["departments"].items():
                matrix.append(
                    [
                        dept,
                        *[str(values["cross"].get(dept + "/" + month, "該当なし")) for month in months],
                        str(amount),
                    ]
                )
            matrix.append(["総計", *[str(values["months"][month]) for month in months], str(values["total"])])
            return {
                "revision": revision,
                "drawnBorders": {"navy": list(NAVY), "gray": list(GRAY), "caption": dict(CAPTION)},
                "pivotMatrix": matrix,
                "marks": [f"部署金額 / {dept}: {amt} 円" for dept, amt in values["departments"].items()],
            }

        mobile = fixture["width"] != 1280
        aggregate = {"document": document, "revision": latest, "row": 8, "column": 3, "value": new["total"]}
        result.append(
            {
                "case": CASES[i],
                "document": document,
                "width": fixture["width"],
                "touchEmulated": mobile,
                "physicalDevice": False,
                "stages": [
                    ("touch-ime" if mobile else "pc-focus") if step == "device" else step for step in STAGES
                ],
                "horizontal": {"scroll": 60 if mobile else 0, "content": 650, "viewport": 320 if mobile else 1000},
                "oldVersion": first,
                "newVersion": latest,
                "old": old,
                "new": new,
                "firstStored": stored(old),
                "newStored": stored(new),
                "archiveStored": stored(old),
                "oldDraw": drawn(old, first),
                "pendingDraw": drawn(old, first),
                "rejectedDraw": drawn(old, first),
                "newDraw": drawn(new, latest),
                "search": {"document": document, "revision": latest},
                "citation": {"document": document, "revision": latest, "row": 3, "column": 4},
                "aggregateCitation": aggregate.copy(),
                "aggregateSearch": aggregate.copy(),
                "immediate": {"revision": immediate, "total": new["total"]},
                "revoked": {"reader": 404, "editor": 403},
            }
        )
    return result


def test_native_travel_independent_expectations():
    """親の旅費明細6,500→7,000と別明細8,100→9,900を製品コードなしで独立算出する。"""
    first, second = json.loads(FIXTURE.read_text())
    assert expected(first)["amounts"] == [2000, 3000, 1500]
    assert expected(first)["departments"] == {"営業": 3500, "開発": 3000}
    assert expected(first)["months"] == {"4月": 5000, "5月": 1500}
    assert expected(first)["total"] == 6500
    assert expected(first, True)["total"] == 7000
    assert expected(second)["amounts"] == [3000, 2400, 2700]
    assert expected(second)["total"] == 8100
    assert expected(second, True)["departments"] == {"営業": 7500, "開発": 2400}
    assert expected(second, True)["total"] == 9900


def test_native_travel_receipt_mutants(expected_error):
    """式参照のずれ、古い集計、失われた罫線、誤った版と総計の参照ずれを、それぞれ証跡検査で拒否する。"""
    honest = fixture_receipt()
    assert check_measurements(honest) is None
    for path, value, message in (
        (("newStored", "formulas", 2), "=C3*D4", "式の参照"),
        (("newDraw", "pivotMatrix", 1, 3), "3500", "古い集計"),
        (("newDraw", "drawnBorders", "gray"), ["none", "0px", "rgb(0, 0, 0)"], "罫線"),
        (("citation", "revision"), honest[0]["oldVersion"], "引用の版"),
        (("aggregateCitation", "row"), 7, "総計セル"),
        (("aggregateSearch", "revision"), honest[0]["oldVersion"], "総計セル"),
        (("aggregateSearch", "value"), honest[0]["old"]["total"], "総計セル"),
    ):
        altered = copy.deepcopy(honest)
        obj = altered[0]
        for key in path[:-1]:
            obj = obj[key]
        obj[path[-1]] = value
        with expected_error(ValueError, match=message):
            check_measurements(altered)
        assert check_measurements(honest) is None


def test_native_travel_receipt_missing_and_device(expected_error):
    """二つの異なる旅費・幅を固定し、場面未実行・重複・偽の実機・狭幅スクロール欠落を拒否する。"""
    honest = fixture_receipt()
    assert check_measurements(honest[:1], cases=["travel-parent"]) is None
    assert check_measurements(honest[1:], cases=["travel-independent"]) is None
    with expected_error(ValueError, match="指定不正"):
        check_measurements(honest, cases=CASES[::-1])
    for altered in (honest[:1], [honest[0], honest[0]], honest[::-1]):
        with expected_error(ValueError, match="シナリオ"):
            check_measurements(altered)
    for key, value, message in (
        ("stages", honest[1]["stages"][:-1], "実行条件"),
        ("physicalDevice", True, "端末条件"),
        ("horizontal", {"scroll": 0, "content": 650, "viewport": 320}, "横スクロール"),
        ("horizontal", {"scroll": float("inf"), "content": 650, "viewport": 320}, "スクロール計測"),
        ("search", {"document": "a" * 32, "revision": honest[1]["newVersion"]}, "検索の版"),
        ("extra", "未許可の原文", "余剰項目"),
    ):
        altered = copy.deepcopy(honest)
        altered[1][key] = value
        with expected_error(ValueError, match=message):
            check_measurements(altered)


def travel_book(document, fixture):
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import candidates, from_markdown, replace_table
    from packages.model.src.spreadsheet_pivot import address_range

    source = (
        "## 旅費\n|部署|月|数量|単価|金額|\n|---|---|---:|---:|---:|\n"
        + "\n".join("|" + "|".join(map(str, row)) + "||" for row in fixture["rows"])
        + "\n|旅費明細の表題|||||\n## 既存\n|残す|値|\n|---|---|\n|元文|2|"
    )
    candidate = candidates(source)[0]
    table = from_markdown(document, "旅費明細", candidate, (3, 4))
    grid = Grid(table)
    grid.select(4, 0)
    for _ in range(6):
        grid.structure("row", "insert")
    grid.select(0, 0)
    grid.select(3, 4, True)
    grid.borders("outer", {"line": "double", "width": 3, "color": "#223366"})
    for mode in ("vertical", "horizontal"):
        grid.borders(mode, {"line": "dotted", "width": 1, "color": "#808080"})
    grid.select(10, 0)
    grid.select(10, 4, True)
    grid.merge("rectangle", True, True)
    grid.borders("outer", {"line": "double", "width": 3, "color": "#223366"})
    grid.select(1, 4)
    grid.write("=C2*D2", kind="formula")
    grid.fill_range("down", 2)
    pivot = {
        "id": "travel-pivot",
        "source": address_range(grid.sheet, (0, 3, 0, 4)),
        "table": None,
        "destination": {"row": grid.sheet["rows"][5]["id"], "column": "c1"},
        "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
        "columns": [{"column": "c2", "group": "value", "direction": "asc"}],
        "values": [{"column": "c5", "aggregate": "sum", "ratio": "none"}],
        "filters": [],
        "scope": "all",
        "row_depth": 1,
        "column_depth": 1,
    }
    grid.save_pivot(pivot)
    chart = {
        "id": document + "/travel-chart",
        "table": table["id"],
        "sheet": "sheet",
        "pivot": pivot["id"],
        "kind": "bar",
        "orientation": "columns",
        "scope": "all",
        "category": "p:label",
        "series": [
            {
                "field": "p:総計 / 合計 E 金額",
                "name": "部署金額",
                "color": "#2458b8",
                "stroke": "solid",
                "marker": "circle",
            }
        ],
        "title": "部署別旅費",
        "alt": "部署別合計",
        "unit": "円",
        "x_label": "",
        "y_label": "",
        "legend": True,
        "labels": True,
        "width": 640,
        "height": 360,
    }
    text = replace_table(source, candidate, table)
    assert "|残す|値|" in text
    book = {
        "format_version": 1,
        "document": document,
        "tables": [grid.table],
        "placements": [{"table": table["id"], "section": 1}],
        "chart_views": [chart],
        "chart_placements": [{"chart": chart["id"], "section": 1}],
    }
    return grid, book


def actual_calculation(book, values):
    from packages.frontend.src.web_app.native_borders import Borders
    from packages.model.src import spreadsheet_chart, spreadsheet_data_table, spreadsheet_pivot

    sheet = book["tables"][0]["sheets"][0]
    cells = spreadsheet_data_table.cells(sheet)
    assert [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"]
    assert [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"]
    edges = Borders(sheet)
    assert edges.line(0, 0, "top")["line"] == "double"
    assert edges.line(1, 0, "right")["line"] == "dotted"
    assert edges.line(10, 0, "bottom")["color"] == "#223366"
    pivot = spreadsheet_pivot.compute(sheet, sheet["pivot_views"][0])
    assert pivot["matrix"][-1][-1]["value"] == values["total"]
    observed = {row[0]["value"]: row[-1]["value"] for row in pivot["matrix"][:-1]}
    assert observed == values["departments"]
    chart = spreadsheet_chart.compute(book, book["chart_views"][0])
    assert {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"]
    months = [header.partition(" / ")[0] for header in pivot["headers"][1:-1]]
    return {
        "amounts": [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)],
        "departments": observed,
        "months": {month: cell["value"] for month, cell in zip(months, pivot["matrix"][-1][1:-1], strict=True)},
        "cross": {
            row[0]["value"] + "/" + month: cell["value"]
            for row in pivot["matrix"][:-1]
            for month, cell in zip(months, row[1:-1], strict=True)
            if cell["rows"]
        },
        "total": pivot["matrix"][-1][-1]["value"],
        "chart": {x["label"]: x["values"][0] for x in chart["items"]},
    }


def derived_expectations(values):
    return {key: values[key] for key in ("amounts", "departments", "months", "cross", "total")} | {
        "chart": values["departments"]
    }


def test_native_travel_real_grid_and_derived():
    """実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。"""
    for fixture in json.loads(FIXTURE.read_text()):
        grid, book = travel_book("a" * 32, fixture)
        old = copy.deepcopy(book)
        before, after = expected(fixture), expected(fixture, True)
        assert actual_calculation(book, before) == derived_expectations(before)
        grid.select(3, 2)
        grid.write(str(fixture["revisedQuantity"]), kind="number")
        updated = {**book, "tables": [grid.table]}
        assert actual_calculation(updated, after) == derived_expectations(after)
        assert actual_calculation(old, before) == derived_expectations(before)
        grid.undo()
        assert actual_calculation({**book, "tables": [grid.table]}, before) == derived_expectations(before)
        grid.redo()
        assert actual_calculation({**book, "tables": [grid.table]}, after) == derived_expectations(after)


def test_native_travel_actual_defect_observation(expected_error):
    """実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。"""
    from packages.model.src import spreadsheet_formula

    fixture = json.loads(FIXTURE.read_text())[0]
    _, book = travel_book("a" * 32, fixture)
    values = expected(fixture)
    actual_calculation(book, values)
    faulty = copy.deepcopy(book)
    sheet = faulty["tables"][0]["sheets"][0]
    next(item for item in sheet["cells"] if item.get("formula") == "=C4*D4")["formula"] = "=C3*D4"
    faulty["tables"][0]["sheets"][0] = spreadsheet_formula.recalculate(sheet)[0]
    with expected_error(AssertionError):
        actual_calculation(faulty, values)
    stale = copy.deepcopy(book)
    sheet = stale["tables"][0]["sheets"][0]
    next(item for item in sheet["cells"] if item["row"] == "r4" and item["column"] == "c3")["input"]["value"] = 4
    with expected_error(AssertionError):
        actual_calculation(stale, expected(fixture, True))
    lost = copy.deepcopy(book)
    next(
        item for item in lost["tables"][0]["sheets"][0]["cells"] if item["row"] == "r1" and item["column"] == "c1"
    )["style"]["borders"]["top"]["line"] = "solid"
    with expected_error(AssertionError):
        actual_calculation(lost, values)


def test_native_travel_http_version_and_citation(table_client, monkeypatch, tmp_path):
    """確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。"""
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    c = table_client
    fixture = json.loads(FIXTURE.read_text())[1]
    doc = create(c)
    grid, book = travel_book(doc["id"], fixture)
    path = "/api/documents/" + doc["id"]
    content = b"original travel attachment"
    sections = [
        {
            "heading": "旅費",
            "text": "<!--表計算:"
            + book["tables"][0]["id"]
            + "-->\n<!--グラフ:"
            + book["chart_views"][0]["id"]
            + "-->",
        },
        {"heading": "既存", "text": "|分類|値|\n|---|---|\n|そのまま|2|"},
    ]

    def submit(sequence, data):
        return c.post(
            path + "/revisions",
            json={
                "expected": sequence,
                "title": "独立旅費記録",
                "sections": sections,
                "spreadsheet": data,
                "attachments": [{"name": "旅費添付.txt", "data": base64.b64encode(content).decode()}],
            },
        )

    login("editor")
    first = submit(doc["sequence"], book)
    assert first.status_code == 201, first.text
    approved = approve(c, first.json())
    old_id = approved["published"]
    old_bytes = (tmp_path / "objects" / old_id).read_bytes()
    login("reader")
    old = c.get(path).json()
    actual_calculation(old["spreadsheet"], expected(fixture))
    assert c.get(path + "/attachments/旅費添付.txt", params={"revision": old_id}).content == content
    grid.select(3, 2)
    grid.write(str(fixture["revisedQuantity"]), kind="number")
    changed = {**book, "tables": [grid.table]}
    login("editor")
    corrupt = copy.deepcopy(changed)
    sheet = corrupt["tables"][0]["sheets"][0]
    next(item for item in sheet["cells"] if item.get("formula") == "=C4*D4")["result"]["value"] = 2700
    prior = database()
    assert submit(approved["sequence"], corrupt).status_code == 422
    assert database() == prior
    submitted = submit(approved["sequence"], changed)
    assert submitted.status_code == 201, submitted.text
    pending = submitted.json()
    login("reader")
    assert c.get(path).json()["id"] == old_id
    login("lead")
    rejected = c.post(
        path + "/votes",
        json={
            "revision": pending["draft"],
            "expected": pending["sequence"],
            "accept": False,
            "reason": "根拠確認",
        },
    )
    assert rejected.status_code == 200
    login("reader")
    assert c.get(path).json()["spreadsheet"] == old["spreadsheet"]
    login("editor")
    again = submit(rejected.json()["sequence"], changed)
    assert again.status_code == 201, again.text
    new = approve(c, again.json())
    assert new["published"] != old_id
    login("reader")
    result = c.get(path).json()
    actual_calculation(result["spreadsheet"], expected(fixture, True))
    assert c.get(path, params={"revision": old_id}).status_code == 404
    answer = c.post("/api/answers", json={"query": "旅費明細 E4 金額", "document": doc["id"]}).json()
    assert any(
        hit["revision"] == new["published"]
        and hit.get("native", {}).get("row") == 3
        and hit["native"]["column"] == 4
        for hit in answer["citations"]
    ), answer
    sales = expected(fixture, True)["departments"]["営業"]
    query = f"ピボット 行営業 列総計 D7 金額 {sales}"
    results = c.post("/api/search", json={"query": query}).json()
    response = c.post("/api/answers", json={"query": query, "document": doc["id"]}).json()
    for hit in (results[0], response["citations"][0]):
        assert hit["document"] == doc["id"] and hit["revision"] == new["published"]
        assert hit["native"]["range"] == "D7" and hit["native"]["kind"] == "pivot"
        assert "行営業 / 列総計" in hit["text"] and str(sales) in hit["text"]
        assert "text:" not in hit["text"]
    total = expected(fixture, True)["total"]
    query = f"ピボット 行総計 列総計 D9 金額 {total}"
    hits = c.post("/api/search", json={"query": query}).json()
    answers = c.post("/api/answers", json={"query": query, "document": doc["id"]}).json()
    for hit in (hits[0], answers["citations"][0]):
        assert hit["document"] == doc["id"] and hit["revision"] == new["published"]
        ref = hit["native"]
        assert ref["kind"] == "pivot" and ref["table"] == grid.table["id"], hit
        assert ref["row"] == 8 and ref["column"] == 3 and ref["range"] == "D9", hit
        assert ref["source_range"] == "A1:E4" and str(total) in hit["text"]
    assert c.get(path + "/attachments/旅費添付.txt", params={"revision": new["published"]}).content == content
    login("editor")
    archived = c.get(path + "/versions/" + old_id)
    assert archived.status_code == 200
    assert archived.json()["spreadsheet"] == old["spreadsheet"]
    assert (tmp_path / "objects" / old_id).read_bytes() == old_bytes
    login("reader")
    assert c.get(path + "/versions/" + old_id).status_code == 403


def test_reader_numeric_default_wrap_is_typed_and_nonmutating():
    """既定数値だけ一行にし、元の書式・値・明示折返し・縦書きは変更しない。"""
    from packages.frontend.src.web_app.native_format import reader_number_no_wrap

    numeric = {"kind": "number", "value": 1234567890123}
    zero = {"kind": "number", "value": 0}
    literal = {"kind": "text", "value": "1234567890123"}
    blank = {"kind": "blank", "value": None}
    cases = [
        ({"input": numeric}, None, True),
        ({"input": blank, "result": numeric}, None, True),
        ({"input": literal}, None, False),
        ({"input": numeric, "result": literal}, None, False),
        ({"input": blank}, zero, True),
        ({"input": blank}, {"kind": "number", "value": 0, "empty": True}, False),
        ({"input": blank}, {"kind": "number", "value": 0, "ratio": True}, True),
        ({"input": {"kind": "number", "value": None}}, None, False),
        ({"input": numeric, "style": {"wrap": True}}, None, False),
        ({"input": numeric, "style": {"wrap": False}}, None, False),
        ({"input": numeric, "style": {"orientation": "vertical"}}, None, False),
        ({"input": numeric, "style": {"orientation": "rotated"}}, None, False),
        ({"input": numeric, "style": {"orientation": "horizontal"}}, None, True),
        ({"input": numeric, "style": {"orientation": None, "wrap": None}}, None, True),
        ({"input": blank, "style": {"wrap": True}}, numeric, False),
        ({}, None, False),
    ]
    for cell, derived, nowrap in cases:
        before = copy.deepcopy((cell, derived))
        assert reader_number_no_wrap(cell, derived) is nowrap
        assert (cell, derived) == before
