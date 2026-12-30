"""外部接続と、利用者が選択したローカル表の処理を分離する。"""

import json
import socket
from io import BytesIO

from openpyxl import load_workbook

from packages.model.src.office_create import child, q, workbook
from packages.model.src.office_package import Package, X, archive, serialize
from packages.model.src.office_workspace import book_analysis, inspect, inspection, opened, project
from tests.office_fixtures import Client, edit, files, inspection_report, modify, package, roundtrip

SHEET = "xl/worksheets/sheet1.xml"
SECRET = "do-not-expose"
RECIPE = "元,明細\n追加,補足\n結合,組織,番号\n列,部名,金額\n数値,金額\n抽出,金額,>,0\n集計,部名,金額,合計"


def connected():
    from lxml import etree as xml

    pkg = Package(workbook({"表": [["区分", 88, 490], [600, True, SECRET], [999]]}), "xlsx")

    def add(source, part, relation, root):
        node = xml.Element(q(X, root))
        pkg.attach(source, part, node, "application/xml", relation)
        return node

    con = add(pkg.main, "xl/connections.xml", "connections", "connections")
    db = child(con, "connection", id=1, refreshOnLoad=1, lastRefresh="2026-12-21T10:00:00Z")
    child(db, "dbPr", connection="Provider=Microsoft.Mashup.OleDb.1;Password=" + SECRET)
    query = add(SHEET, "xl/queryTables/queryTable1.xml", "queryTable", "queryTable")
    query.set("connectionId", "1")
    query.set("lastRefresh", SECRET)
    pivot = add(SHEET, "xl/sim.xml", "cache", "pivotCacheDefinition")
    pivot.set("refreshedDate", "46000.0")
    child(pivot, "cacheSource", type="external", connectionId=1)
    model = add(pkg.main, "xl/model/item.xml", "model", "model")
    for tag in ("modelTable", "modelRelationship", "measure"):
        child(model, tag, name=SECRET)
    tree = pkg.edit(SHEET)
    tree.find(".//{*}row[@r='3']").set("hidden", "1")
    for address, formula in (("B1", "'[1]表'!B2"), ("C1", "CUBEVALUE(1)"), ("A2", "SOLVERADD(1)")):
        cell = tree.find(f".//{{*}}c[@r='{address}']")
        f = child(cell, "f")
        f.text = formula
        cell.insert(0, f)
    return archive(pkg.files | {k: serialize(pkg.trees[k]) for k in pkg.dirty})


def test_office_469_1_dependencies(client, monkeypatch, caplog):
    """接続を開かずに外部ブック・クエリ・モデルの関係とメジャー・外部集計・アドインの出力先と更新状態を調べ、資格情報を非表示にする。"""
    calls = []
    monkeypatch.setattr(socket, "create_connection", lambda *a, **kw: calls.append(a))
    raw = connected()
    report, obj = inspection(raw, "台帳.xlsx")
    deps = report["dependencies"]
    assert inspection_report(client, raw)["dependencies"] == deps
    assert obj is None and report["locked"] and not report["original"]
    assert {
        "外部ブック",
        "接続",
        "クエリ",
        "データモデル",
        "Power Query",
        "関係",
        "メジャー",
        "外部集計",
        "アドイン",
    } <= {x["kind"] for x in deps}
    conn = next(x for x in deps if x["kind"] == "接続")
    assert (
        conn["destinations"] == [SHEET] and conn["last"] == "2026-12-21T10:00:00Z" and "起動時" in conn["refresh"]
    )
    assert any(x.get("last") == "2025-12-09" for x in deps)
    assert any(x["destinations"] == [SHEET + "!B1"] for x in deps)
    assert not calls and SECRET not in str(report) + caplog.text and "Provider=" not in str(report)
    for expr in ("WEBSERVICE()", "'abc.xlam'!EXAMPLE()"):
        variant = modify(raw, SHEET, b"SOLVERADD(1)", expr.encode())
        assert inspect(variant, "合成.xlsx")["locked"]
    assert not calls


def test_office_469_2_cached_values(client, expected_error, caplog):
    """接続付きの原本を保存せずに指定範囲内の可視の数値・真偽値だけを表示し、ローカル表の手動差し替えで式の実行やキャッシュの持ち込みを防ぐ。"""
    raw = connected()
    c = Client(client)
    source = c.source(raw, "xlsx")
    data = c.run("inspect", source=source, sheet="1", area="A1:B3")["report"]
    assert data["sample"] == [
        {"ref": "B1", "value": "88"},
        {"ref": "A2", "value": "600"},
        {"ref": "B2", "value": "TRUE"},
    ]
    assert not data["original"] and "490" not in str(data["sample"]) and "999" not in str(data["sample"])
    assert SECRET not in json.dumps(data) + caplog.text
    c.run("import", 422, source=source, consent=True)
    assert c.run("open")["generation"] == 0
    for sheet, area in (("0", "A1"), ("2", "B1"), ("1", "A1:A101")):
        c.run("inspect", 422, source=source, sheet=sheet, area=area)
    guarded = modify(raw, SHEET, b"</worksheet>", b"<sheetProtection/></worksheet>")
    assert "sample" not in inspection(guarded, "保護.xlsx", "1", "A1:B1")[0]
    macro = package(files(raw) | {"xl/vbaProject.xml": b"<project/>"})
    assert "sample" not in inspect(macro, "検査.xlsx")
    book = tables()
    text = "番号\t金額\n001\t=2+2\n002\t-150"
    c1 = preview(book, "明細", text, "replaceTable")
    book = edit(book, "replaceTable", "明細", text, cells=c1["cells"])
    out = load_workbook(BytesIO(book.pkg.raw))
    assert out.active["A2"].value == "001" and out.active["B2"].data_type == "s" and out.active["B3"].value == -150
    for name, body in (("なし", text), ("明細", "項目\n先頭"), ("明細", text + "\n002\t90")):
        with expected_error(ValueError, match="出力先"):
            preview(book, name, body, "replaceTable")


def tables():
    book = opened(
        workbook(
            {
                "集計": [
                    ["番号", "金額", None, "番号", "部名"],
                    ["001", "2700", None, "001", "営業"],
                    ["002", "3000", None, "002", "開発"],
                ],
                "追加": [["番号", "金額"], ["001", "300"], ["002", "-100"]],
            }
        ),
        "xlsx",
    )
    book = edit(book, "newTable", "A1:B3", "明細")
    book = edit(book, "newTable", "D1:E3", "組織")
    return edit(book, "newTable", "A1:B3", "補足", sheet="追加")


def preview(book, target, value="", kind="query"):
    return book_analysis(book, "集計", dict(kind=kind, target=target, value=value, options={}))


def test_office_469_3_pipeline(client, expected_error, monkeypatch):
    """結合・追加・列選択・型変換・抽出・集計をプレビューして再適用し、更新時刻と影響範囲を照合して外部手順と変更後の古い確認を拒否する。"""
    import packages.model.src.office_local as module

    target = "H1:I5"
    book = tables()
    now = "2026-12-20T12:00:00Z"
    monkeypatch.setattr(module, "timestamp", lambda: now)
    result = preview(book, target, RECIPE)
    assert "未適用" in result["source"] and "営業\t3000" in result["source"]
    with expected_error(ValueError, match="再確認"):
        edit(book, "query", target, RECIPE)
    book = edit(book, "query", target, RECIPE, cells=result["cells"])
    assert "query" in roundtrip(client, book)["commands"]
    assert book.projection("集計", "H1:I3") == [["部名", "金額"], ["営業", 3000], ["開発", 3000]]
    first = preview(book, target)
    assert now in first["source"] and RECIPE in first["source"]
    book = edit(book, "cell", "B2", 3700, type="number")
    with expected_error(ValueError, match="再確認"):
        edit(book, "query", target, cells=first["cells"])
    now = "2026-12-21T10:00:00Z"
    book = edit(book, "query", target, cells=preview(book, target)["cells"])
    assert now in preview(book, target)["source"]
    raw, _ = project(book, "集計", "H2:I2")
    assert load_workbook(BytesIO(raw)).active["B1"].value == 4000 and "docProps/custom.xml" not in files(raw)
    for operation in ("件数", "平均"):
        assert "営業" in preview(book, target, RECIPE.replace("合計", operation))["source"]
    assert "3700" in preview(book, target, "元,明細\n文字,金額")["source"]
    for text in (
        "Web.Contents(URL)",
        "元,外部",
        "元,明細\nSQL,実行",
        "元,明細\n抽出,番号,=,https://example.invalid",
        "元,明細\n結合,組織,不明",
        "元,明細\n列,不明",
        "元,明細\n集計,番号,金額,合計",
        "元,明細\n追加,組織",
        "元,明細\n数値,番号\n結合,組織,番号",
        "元,明細\n列,金額",
    ):
        with expected_error(ValueError, match="集計!H1:I5"):
            preview(book, target, text)
    book = edit(book, "cell", "D3", "001", type="text")
    with expected_error(ValueError, match="重複"):
        preview(book, target, RECIPE)
    with expected_error(ValueError, match="重なる"):
        preview(book, "A1:B3", "元,明細")
