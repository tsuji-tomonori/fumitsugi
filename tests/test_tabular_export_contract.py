"""書き出しの値・範囲・隠れた値を独立の合成文書から比較する。"""


def export_book(document="a" * 32):
    table_id = document + "/one"

    def val(r, c, kind, value, **fields):
        return {"row": f"r{r}", "column": f"c{c}", "input": {"kind": kind, "value": value}, **fields}

    def formula(r, c, expression, result):
        return val(r, c, "blank", None, formula=expression, result={"kind": "number", "value": result})

    sheet = {
        "id": "visible",
        "name": "明細",
        "rows": [{"id": f"r{i}", **({"hidden": True} if i == 3 else {})} for i in range(1, 9)],
        "columns": [{"id": f"c{i}", **({"hidden": True} if i == 3 else {})} for i in range(1, 6)],
        "cells": [
            val(1, 1, "text", "明細帳票"),
            val(1, 4, "text", "計算結果"),
            val(2, 1, "text", "=1+1"),
            val(
                2,
                2,
                "number",
                -3,
                style={
                    "number_format": "decimal:2",
                    "alignment": "right",
                    "font": "serif",
                    "font_size": 12,
                    "italic": True,
                    "wrap": True,
                    "borders": {"left": {"line": "solid", "width": 1, "color": "#102030"}},
                },
            ),
            val(2, 3, "text", "非表示列8197"),
            formula(2, 4, "=SUM(B2,B4)", 9),
            val(2, 5, "text", "範囲外列8732"),
            val(3, 1, "text", "非表示行9721"),
            val(3, 2, "number", 9000),
            val(4, 1, "text", "@SUM(A1)"),
            val(4, 2, "number", 12),
            formula(4, 4, "=B3-8990", 10),
            val(5, 1, "text", "+文字"),
            val(5, 2, "date", "2024-02-29"),
            formula(5, 4, "='非表示補助'!A1", 50),
            val(6, 1, "text", "\t=3+4"),
            val(6, 2, "boolean", True),
            formula(6, 4, "=B8", 99),
            val(7, 1, "text", "長い日本語の帳票。" * 12 + ',引用符"あり"\n第二行'),
            val(8, 1, "text", "範囲外行7481"),
            val(8, 2, "number", 99),
        ],
        "merges": [
            {
                "first_row": "r1",
                "last_row": "r1",
                "first_column": "c1",
                "last_column": "c2",
            }
        ],
        "calculation_version": 1,
        "table_formula": True,
    }
    hidden = {
        "id": "private",
        "name": "非表示補助",
        "hidden": True,
        "rows": [{"id": "r1"}],
        "columns": [{"id": "c1"}, {"id": "c2"}],
        "cells": [
            val(1, 1, "number", 50),
            val(1, 2, "text", "非表示シート6381"),
        ],
    }
    return {
        "format_version": 1,
        "document": document,
        "tables": [
            {
                "id": table_id,
                "name": "合成明細",
                "layout_version": 1,
                "initial_sheet": "visible",
                "sheets": [sheet, hidden],
            }
        ],
        "placements": [{"section": 1, "table": table_id}],
    }


SECRET = ("非表示列8197", "非表示行9721", "非表示シート6381", "範囲外列8732", "範囲外行7481")


def chart_book(document="b" * 32):
    table_id = document + "/totals"

    def value(r, c, kind, data):
        return {"row": f"r{r}", "column": f"c{c}", "input": {"kind": kind, "value": data}}

    def area(last):
        return {"first_row": "r1", "last_row": f"r{last}", "first_column": "c1", "last_column": "c2"}

    def pivot(identifier, last, col):
        return {
            "id": identifier,
            "source": area(last),
            "destination": {"row": "r6", "column": col},
            "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
            "columns": [],
            "values": [{"column": "c2", "aggregate": "sum", "ratio": "none"}],
            "filters": [],
            "scope": "all",
            "row_depth": 1,
            "column_depth": 0,
        }

    def chart(identifier, last, title):
        return {
            "id": document + "/" + identifier,
            "table": table_id,
            "sheet": "sheet",
            "range": area(last),
            "kind": "bar",
            "orientation": "columns",
            "scope": "all",
            "category": "c1",
            "series": [{"field": "c2", "name": "金額", "color": "#2458b8"}],
            "title": title,
            "alt": title,
            "legend": True,
            "labels": True,
            "width": 640,
            "height": 360,
        }

    sheet = {
        "id": "sheet",
        "name": "集計",
        "rows": [{"id": f"r{i}", **({"hidden": True} if i == 4 else {})} for i in range(1, 12)],
        "columns": [{"id": f"c{i}"} for i in range(1, 5)],
        "cells": [
            value(1, 1, "text", "区分"),
            value(1, 2, "text", "金額"),
            value(2, 1, "text", "北"),
            value(2, 2, "number", 10),
            value(3, 1, "text", "南"),
            value(3, 2, "number", 20),
            value(4, 1, "text", "秘匿集計9732"),
            value(4, 2, "number", 777),
        ],
        "pivot_views": [pivot("visible", 3, "c1"), pivot("private", 4, "c3")],
    }
    return {
        "format_version": 1,
        "document": document,
        "tables": [{"id": table_id, "name": "集計", "sheets": [sheet]}],
        "placements": [{"table": table_id, "section": 1}],
        "chart_views": [chart("visiblechart", 3, "公開集計"), chart("privatechart", 4, "秘匿と混在")],
        "chart_placements": [
            {"chart": document + "/" + name, "section": 1} for name in ("visiblechart", "privatechart")
        ],
    }


def test_tabular_export_contract(client, monkeypatch, expected_error):
    """指定版の再取得で公開範囲と版を照合し、許可された範囲のみ安全に書き出す。"""
    import csv
    import io
    from copy import deepcopy
    from xml.etree import ElementTree
    from zipfile import ZipFile

    from packages.backend.src.spreadsheet import Workbook
    from packages.model.src import spreadsheet_export as exporter
    from packages.model.src import spreadsheet_import as importer
    from tests.test_http_contracts import db_snapshot
    from tests.test_native_spreadsheets import create, login

    book = Workbook.model_validate(export_book()).model_dump()
    unchanged = deepcopy(book)
    table_id = book["tables"][0]["id"]
    projected = exporter.projection(book, table_id, "visible", "A1:D7")
    assert projected["rows"] == [0, 1, 3, 4, 5, 6]
    assert projected["columns"] == [0, 1, 3]
    assert projected["merges"] == [(0, 0, 0, 1)]
    cells = projected["cells"]
    assert cells[(1, 2)] == {"input": {"kind": "number", "value": 9}, "formula": "=SUM(B2,B3)"}
    for coord, number in (((2, 2), 10), ((3, 2), 50), ((4, 2), 99)):
        assert cells[coord] == {"input": {"kind": "number", "value": number}}
    assert all(
        any(address in issue and "固定" in issue for issue in projected["issues"])
        for address in ("D4", "D5", "D6")
    )
    assert cells[(1, 1)]["style"]["borders"]["left"] == {"line": "solid", "width": 1, "color": "#102030"}
    assert cells[(3, 1)]["input"] == {"kind": "date", "value": "2024-02-29"}
    assert cells[(4, 1)]["input"] == {"kind": "boolean", "value": True}
    assert all(secret not in repr(cells) for secret in SECRET)
    assert book == unchanged

    # 範囲内の表示列を選び直した場合も使わない列を含めず、その列を使う式は値へ固定。
    limited = exporter.projection(book, table_id, "visible", "A1:D7", [0, 3])
    assert limited["columns"] == [0, 3]
    assert limited["cells"][(1, 1)] == {"input": {"kind": "number", "value": 9}}
    assert any("D2" in issue and "固定" in issue for issue in limited["issues"])
    assert not limited["merges"]
    values_only = exporter.projection(book, table_id, "visible", "A1:D7", preserve_formulas=False)
    assert not any(item.get("formula") for item in values_only["cells"].values())
    assert values_only["cells"][(1, 2)]["input"]["value"] == 9
    for args in (
        ("unknown", "visible", "A1:D7", None),
        (table_id, "private", "A1", None),
        (table_id, "visible", "A0", None),
        (table_id, "visible", "A1:D99", None),
        (table_id, "visible", "A1:D7", [3, 0]),
        (table_id, "visible", "A1:D7", [0, 0]),
        (table_id, "visible", "A1:D7", [True]),
        (table_id, "visible", "A1:D7", [2]),
    ):
        with expected_error(ValueError):
            exporter.projection(book, *args)
    assert book == unchanged

    # CSVを別の標準ライブラリで解釈し、引用符・改行・日本語・負数と危険文字の扱いを照合する。
    for encoding in ("utf-8-sig", "cp932"):
        for delimiter in (",", "\t", ";"):
            raw = exporter.csv_bytes(projected, encoding, delimiter)
            text = raw.decode(encoding)
            assert all(secret not in text for secret in SECRET)
            parsed = list(csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True))
            assert len(parsed) == 6 and all(len(row) == 3 for row in parsed)
            assert parsed[0] == ["明細帳票", "", "計算結果"]
            assert parsed[1] == ["'=1+1", "-3", "9"]
            assert parsed[2] == ["'@SUM(A1)", "12", "10"]
            assert parsed[3] == ["'+文字", "2024-02-29", "50"]
            assert parsed[4] == ["'\t=3+4", "TRUE", "99"]
            assert parsed[5][0] == next(
                c["input"]["value"]
                for c in book["tables"][0]["sheets"][0]["cells"]
                if c["row"] == "r7" and c["column"] == "c1"
            )
    with expected_error(ValueError):
        exporter.csv_bytes(projected, "latin-1", ",")
    with expected_error(ValueError):
        exporter.csv_bytes(projected, "utf-8-sig", "|")
    emoji = deepcopy(projected)
    emoji["cells"][(0, 0)]["input"]["value"] = "😀"
    with expected_error(ValueError, match="文字コード"):
        exporter.csv_bytes(emoji, "cp932", ",")
    assert "😀" in exporter.csv_bytes(emoji, "utf-8-sig", ",").decode("utf-8-sig")

    # Excelが正規化し得る全角式記号・BOM/ZWSPを含む文字も式にせず保護する。
    for dangerous in ("＝1+2", "＋1", "－1", "＠SUM(A1)", "\ufeff=2", "\u200b=3", "  =4"):
        changed = deepcopy(projected)
        changed["cells"][(0, 0)]["input"]["value"] = dangerous
        raw = exporter.csv_bytes(changed, "utf-8-sig", ",")
        assert next(csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline="")))[0] == "'" + dangerous
    assert exporter.csv_safe({"kind": "number", "value": -10}) == "-10"
    invalid = deepcopy(projected)
    invalid["cells"][(0, 0)]["input"]["value"] = "a\x00b"
    with expected_error(ValueError, match="制御文字"):
        exporter.xlsx_bytes(invalid)
    with expected_error(ValueError, match="NUL"):
        exporter.csv_bytes(invalid, "utf-8-sig", ",")
    renamed = deepcopy(book)
    renamed["tables"][0]["sheets"][0]["name"] = "表:/\x00" + "長" * 40
    renamed_book = Workbook.model_validate(renamed).model_dump()
    renamed_output = exporter.projection(renamed_book, table_id, "visible", "A1:D7")
    assert any("シート名" in why for why in renamed_output["issues"])
    renamed_excel = importer.Xlsx(exporter.xlsx_bytes(renamed_output))
    assert tuple(renamed_excel.sheets) == ("表___" + "長" * 27,)

    # 過去版で未管理だった式は、現在の計算規則で再解釈して表示値を変えない。
    legacy = {"format_version": 1, "document": "c" * 32}
    legacy_id = legacy["document"] + "/old"
    legacy.update(
        tables=[
            {
                "id": legacy_id,
                "name": "旧表",
                "sheets": [
                    {
                        "id": "old",
                        "name": "旧明細",
                        "rows": [{"id": "r1"}],
                        "columns": [{"id": "c1"}],
                        "cells": [
                            {
                                "row": "r1",
                                "column": "c1",
                                "input": {"kind": "blank", "value": None},
                                "formula": "=1+2",
                                "result": {"kind": "number", "value": 99},
                            }
                        ],
                    }
                ],
            }
        ],
        placements=[{"table": legacy_id, "section": 1}],
    )
    legacy = Workbook.model_validate(legacy).model_dump()
    old = exporter.projection(legacy, legacy_id, "old", "A1")
    assert old["cells"][(0, 0)] == {"input": {"kind": "number", "value": 99}}
    assert any("固定" in issue for issue in old["issues"])

    # 実際のxlsxをZIP/XMLとして検査し、さらに独立取込正本で再読込する。
    output = exporter.xlsx_bytes(projected)
    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with ZipFile(io.BytesIO(output)) as archive:
        assert archive.testzip() is None
        entries = archive.namelist()
        assert not any("externalLink" in file or file.endswith(".bin") for file in entries)
        assert all(secret.encode() not in archive.read(file) for secret in SECRET for file in entries)
        assert all("非表示補助".encode() not in archive.read(file) for file in entries)
        root = ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        xml_cells = {item.attrib["r"]: item for item in root.findall(".//x:c", ns)}
        assert xml_cells["A2"].attrib["t"] == "inlineStr"
        assert xml_cells["A2"].findtext("x:is/x:t", namespaces=ns) == "=1+1"
        assert xml_cells["C2"].findtext("x:f", namespaces=ns) == "SUM(B2,B3)"
        assert xml_cells["C2"].findtext("x:v", namespaces=ns) == "9"
        assert all(xml_cells[pos].find("x:f", ns) is None for pos in ("C3", "C4", "C5"))
        assert [xml_cells[pos].findtext("x:v", namespaces=ns) for pos in ("C3", "C4", "C5")] == ["10", "50", "99"]
        assert root.find("x:mergeCells/x:mergeCell", ns).attrib["ref"] == "A1:B1"
        assert len(ElementTree.fromstring(archive.read("xl/workbook.xml")).findall("x:sheets/x:sheet", ns)) == 1
    loaded = importer.Xlsx(output)
    assert tuple(loaded.sheets) == ("明細",)
    roundtrip = importer.accepted(loaded.preview("明細", "A1:C6"), True)
    result = {(cell["row"], cell["column"]): cell for cell in roundtrip["cells"]}
    assert result["r2", "c3"]["formula"] == "=SUM(B2,B3)"
    assert result["r2", "c3"]["result"] == {"kind": "number", "value": 9}
    assert result["r2", "c2"]["style"]["borders"]["left"] == {"line": "solid", "width": 1, "color": "#102030"}
    assert result["r2", "c2"]["style"]["number_format"] == "decimal:2"
    assert result["r2", "c1"]["style"]["borders"]["right"] == {"line": "solid", "width": 1, "color": "#102030"}
    assert result["r2", "c2"]["style"]["font"] == "serif"
    assert result["r2", "c2"]["style"]["font_size"] == 12
    assert result["r2", "c2"]["style"]["italic"] and result["r2", "c2"]["style"]["wrap"]

    assert result["r4", "c2"]["input"] == {"kind": "date", "value": "2024-02-29"}
    assert result["r5", "c2"]["input"] == {"kind": "boolean", "value": True}
    assert roundtrip["merges"] == [
        {"first_row": "r1", "last_row": "r1", "first_column": "c1", "last_column": "c2"}
    ]
    assert book == unchanged
    with ZipFile(io.BytesIO(exporter.xlsx_bytes(values_only))) as archive:
        assert not ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml")).findall(".//x:f", ns)

    # ピボットは可視原明細からの表示済み値、グラフは選択範囲の安全なSVG画像だけにする。
    charts_book = Workbook.model_validate(chart_book()).model_dump()
    charts_before = deepcopy(charts_book)
    charts_id = charts_book["tables"][0]["id"]
    complete = exporter.projection(
        charts_book, charts_id, "sheet", "A1:D11", include_pivots=True, include_charts=True
    )
    assert [complete["cells"][(r, 1)]["input"]["value"] for r in (5, 6, 7)] == [10, 20, 30]
    assert all((r, c) not in complete["cells"] for r in range(4, 10) for c in (2, 3))
    assert "秘匿集計9732" not in repr(complete["cells"]) and "777" not in repr(complete["cells"])
    assert any("集計 private" in issue and "除外" in issue for issue in complete["issues"])
    assert any("集計 visible" in issue and "集計値のみ" in issue for issue in complete["issues"])
    assert [chart["title"] for chart in complete["charts"]] == ["公開集計"]
    svg = exporter.svg_bytes(complete["charts"][0])
    assert "秘匿集計9732".encode() not in svg and b"777" not in svg
    image = ElementTree.fromstring(svg)
    svg_ns = {"s": "http://www.w3.org/2000/svg"}
    labels = [node.text for node in image.findall(".//s:title", svg_ns)]
    assert any(label and "10" in label and "北" in label for label in labels)
    assert any(label and "20" in label and "南" in label for label in labels)
    for element in image.iter():
        assert not any(key.lower().startswith("on") or key.lower().endswith("href") for key in element.attrib)
    for tag, attrs in (
        ("script", {}),
        ("rect", {"onclick": "synthetic"}),
        ("image", {"href": "https://example.invalid"}),
    ):
        altered = deepcopy(complete["charts"][0])
        altered["geometry"]["shapes"].append((tag, attrs, ""))
        with expected_error(ValueError):
            exporter.svg_bytes(altered)
    omitted = exporter.projection(charts_book, charts_id, "sheet", "A1:D11")
    assert not omitted["charts"] and (7, 1) not in omitted["cells"]
    partial = exporter.projection(charts_book, charts_id, "sheet", "A1:B2", include_charts=True)
    assert not partial["charts"]
    assert charts_book == charts_before
    filtered = deepcopy(charts_book)
    filtered["tables"][0]["sheets"][0]["data_tables"] = [
        {
            "id": "filter",
            "name": "明細",
            "range": {"first_row": "r1", "last_row": "r3", "first_column": "c1", "last_column": "c2"},
            "filters": [{"column": "c1", "mode": "contains", "text": "北"}],
        }
    ]
    filtered = Workbook.model_validate(filtered).model_dump()
    filtered_output = exporter.projection(
        filtered, charts_id, "sheet", "A1:D11", include_pivots=True, include_charts=True
    )
    assert 2 not in filtered_output["rows"] and 3 not in filtered_output["rows"]
    assert not filtered_output["charts"] and "南" not in repr(filtered_output["cells"])
    assert all(
        cell.get("input", {}).get("value") not in (20, 30, 777) for cell in filtered_output["cells"].values()
    )

    # 印刷ページの境界・余白・横幅・繰返し見出しを同じ射影から決定する。
    pages = exporter.print_pages(projected, "A4", "landscape", 10, True, [3], True)
    assert pages["width_mm"] == 277 and pages["height_mm"] == 190
    assert pages["pages"] == [[0, 1, 2], [0, 3, 4, 5]]
    assert exporter.print_pages(projected, "A4", "portrait", 10, False, [3], False)["pages"] == [
        [0, 1, 2],
        [3, 4, 5],
    ]
    for options in (
        ("A5", "portrait", 10, True, [], False),
        ("A4", "portrait", 4, True, [], False),
        ("A4", "side", 10, True, [], False),
        ("A4", "portrait", True, True, [], False),
        ("A4", "portrait", 10, 1, [], False),
        ("A4", "portrait", 10, True, [0], True),
        ("A4", "portrait", 10, True, [3, 3], True),
        ("A4", "portrait", 10, True, [6], True),
    ):
        with expected_error(ValueError):
            exporter.print_pages(projected, *options)
    wide = deepcopy(projected)
    wide["column_sizes"] = [1000, 1000, 1000]
    with expected_error(ValueError, match="横幅"):
        exporter.print_pages(wide, "A4", "portrait", 10, False, [], False)
    assert exporter.print_pages(wide, "A4", "portrait", 10, True, [], False)["fit"]
    vertical = deepcopy(projected)
    vertical["merges"] = [(2, 3, 0, 0)]
    with expected_error(ValueError, match="結合"):
        exporter.print_pages(vertical, "A4", "portrait", 10, True, [3], False)
    assert exporter.text_at(projected, 1, 1) == "-3.00"
    assert "第二行" in exporter.text_at(projected, 5, 0)
    assert book == unchanged

    # 実HTTPの権限再確認。ブラウザーが表示済みの原本を持っていても、旧版・閲覧失効後の再取得は拒否する。
    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    data = export_book(doc["id"])
    marker = "<!--表計算:" + doc["id"] + "/one-->"
    command = {
        "title": "出力合成",
        "expected": doc["sequence"],
        "sections": [{"heading": "明細", "text": marker}],
        "spreadsheet": data,
    }
    first_response = client.post(url + "/revisions", json=command)
    assert first_response.status_code == 201
    first = first_response.json()
    old = first["published"]
    login("reader")
    fetched = client.get(url, params={"revision": old})
    assert fetched.status_code == 200 and fetched.json()["id"] == old
    old_data = fetched.json()["spreadsheet"]
    assert old_data == Workbook.model_validate(data).model_dump()
    login("owner")
    # 別表値ではなく公開者による真正な新版だけを作成する。
    new_data = deepcopy(data)
    target = new_data["tables"][0]["sheets"][0]
    next(c for c in target["cells"] if c["row"] == "r1" and c["column"] == "c1")["input"]["value"] = "新しい帳票"
    second_response = client.post(
        url + "/revisions", json=command | {"expected": first["sequence"], "spreadsheet": new_data}
    )
    assert second_response.status_code == 201
    second = second_response.json()
    login("reader")
    denied = client.get(url, params={"revision": old})
    assert denied.status_code == 404 and "新しい帳票" not in denied.text
    assert (
        client.get(url, params={"revision": second["published"]}).json()["spreadsheet"]
        == Workbook.model_validate(new_data).model_dump()
    )
    login("owner")
    restricted = client.post("/api/groups", json={"kind": "部署", "name": "限定", "leaders": ["owner"]}).json()
    changed = client.put(
        url + "/settings",
        json={
            "project": second["project"],
            "steps": second["steps"],
            "viewers": [restricted["id"]],
            "expected": second["sequence"],
        },
    )
    assert changed.status_code == 200
    login("reader")
    before = db_snapshot()
    denied = client.get(url, params={"revision": second["published"]})
    assert denied.status_code == 404 and "新しい帳票" not in denied.text
    assert all(secret not in denied.text for secret in SECRET)
    assert db_snapshot() == before
