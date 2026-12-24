"""公開版の表検索・回答・固定箇所と認可の証跡。"""

import json

import pytest

from packages.backend.src import native_evidence, worker
from packages.backend.src.spreadsheet import Workbook
from packages.backend.src.wiki import Wiki
from packages.database.src import store
from packages.model.src.spreadsheet_chart import fields
from packages.model.src.spreadsheet_formula import recalculate
from tests.test_native_spreadsheets import approve, create, login, managed_workbook, payload, submit
from tests.test_native_spreadsheets import table_client as table_client  # noqa: F401


def fixture_book(document, amount):
    book = managed_workbook(document, amount)
    book["tables"] = book["tables"][:1]
    book["placements"] = book["placements"][:1]
    book["chart_views"] = book["chart_views"][:1]
    book["chart_placements"] = book["chart_placements"][:1]
    sheet = book["tables"][0]["sheets"][0]
    sheet["merges"] = []
    sheet["rows"][-1]["hidden"] = True
    sheet["columns"][-1]["hidden"] = True
    sheet["cells"].extend(
        [
            {"row": "r1", "column": "c2", "input": {"kind": "text", "value": "支給額"}},
            {"row": "r8", "column": "c1", "input": {"kind": "text", "value": "秘密行999999"}},
            {"row": "r2", "column": "c3", "input": {"kind": "text", "value": "秘密列888888"}},
        ]
    )
    sheet["cells"][2]["style"]["number_format"] = "currency:JPY:0"
    book["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    chart = book["chart_views"][0]
    chart["series"][0]["field"] = fields(book, chart)[1][0]
    return book


def submit_native(client, doc, amount, title):
    data = payload(doc, fixture_book(doc["id"], amount))
    data["title"] = title
    response = submit(client, doc, data)
    assert response.status_code == 201, response.text
    return response.json()


def test_native_evidence_exact_display_and_hidden():
    """表の見える値・型・位置、集計結果、チャート系列のみを返し、非表示・内部式を根拠へ流さない。"""
    book = Workbook.model_validate(fixture_book("a" * 32, 3500)).model_dump()
    quotes = list(native_evidence.projections(book))
    by_cell = {q["native"]["range"]: q for q in quotes if q["native"]["kind"] == "cell"}
    assert by_cell["B2"]["text"] == "旅費明細 / 4月 / 3.5 / 支給額 B2: ¥3,500"
    assert by_cell["B2"]["native"] == {
        "kind": "cell",
        "table": "a" * 32 + "/one",
        "sheet": "sheet",
        "range": "B2",
        "source_range": None,
        "source_sheet": None,
        "source_sheet_name": None,
        "row": 1,
        "column": 1,
        "target": None,
    }
    assert any(q["native"]["kind"] == "pivot" and "3500" in q["text"] for q in quotes)
    assert any(q["native"]["kind"] == "chart" and "3500" in q["text"] for q in quotes)
    assert "秘密" not in json.dumps(quotes, ensure_ascii=False)
    assert "=A2*1000" not in json.dumps(quotes, ensure_ascii=False)
    sheet = book["tables"][0]["sheets"][0]
    sheet["rows"][1]["hidden"] = True
    hidden = list(native_evidence.projections(book))
    assert all(q["native"]["kind"] == "cell" for q in hidden)
    assert "3500" not in json.dumps(hidden, ensure_ascii=False)
    assert "3,500" not in json.dumps(hidden, ensure_ascii=False)
    assert native_evidence.public_text([{"heading": "表", "text": "原文<!--表計算:" + "a" * 32 + "/one-->"}]) == [
        {"heading": "表", "text": "原文"},
    ]


def test_native_evidence_http_current_revision_scope(table_client, monkeypatch, tmp_path):
    """同名二文書と承認待ち・新版・旧版・権限取消を実HTTPと索引の確定状態で照合する。"""
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    # 同名表を持つ別文書。質問の対象文書を明示しない場合は任意の数値を断定しない。
    first = approve(c, submit_native(c, create(c), 3500, "北支店の旅費"))
    second = submit_native(c, create(c, approval=False), 4000, "南支店の旅費")
    old = first["published"]
    pending = submit_native(c, first, 4500, "北支店の旅費")
    old_bytes = (tmp_path / "objects" / old).read_bytes()
    calls = []
    monkeypatch.setattr(worker, "vectors", lambda texts, prefix: calls.append(texts) or [])
    worker.process(old)
    worker.process(second["published"])
    assert len(calls) == 2 and all("<!--" not in str(text) for text in calls)

    def answers(document=None, question="支給額 B2"):
        body = {"query": question}
        if document:
            body["document"] = document
        response = c.post("/api/answers", json=body)
        assert response.status_code == 200, response.text
        result = response.json()
        assert "_native_stamp" not in json.dumps(result)
        return result

    login("reader")
    result = answers(first["id"])
    assert "¥3,500" in result["answer"] and result["citations"][0]["revision"] == old, result
    assert result["citations"][0]["native"]["range"] == "B2"
    chart = answers(first["id"], "月別 金額")
    assert chart["citations"][0]["native"]["kind"] == "chart" and "3500" in chart["answer"], chart
    assert chart["citations"][0]["native"]["source_range"] == "A1:B2"
    pivot = answers(first["id"], "ピボット 行総計 支給額")
    assert pivot["citations"][0]["native"]["kind"] == "pivot" and "3500" in pivot["answer"], pivot
    assert pivot["citations"][0]["native"]["source_range"] == "A1:B2"
    assert answers()["status"] == "根拠不足"
    assert "¥4,000" in answers(second["id"])["answer"]
    search = c.post("/api/search", json={"query": "支給額 B2"})
    assert search.status_code == 200, search.text
    assert {hit["revision"] for hit in search.json() if hit.get("native", {}).get("range") == "B2"} == {
        old,
        second["published"],
    }
    assert answers(first["id"], "秘密行999999")["status"] == "根拠不足"
    assert answers(first["id"], "秘密列888888")["status"] == "根拠不足"
    login("owner")
    current = approve(c, pending)
    worker.process(current["published"])
    assert all("<!--" not in str(text) for text in calls)
    with store.transaction() as db:
        index = db.get("index", current["published"])
        revision = db.get("rev", current["published"])
        assert index["native_source"] == revision["native_derivation"]
        assert index["native_projection"]["count"] > 3
        assert db.get("index", old) is not None
    login("reader")
    updated = answers(first["id"])
    assert "¥4,500" in updated["answer"], updated
    assert updated["citations"][0]["revision"] == current["published"]
    assert c.get("/api/documents/" + first["id"], params={"revision": old}).status_code == 404
    assert (tmp_path / "objects" / old).read_bytes() == old_bytes

    login("owner")
    # 公開対象から外れた閲覧者の候補・回答・版の再読込をすべて拒む。
    viewer = c.post(
        "/api/groups",
        json={
            "kind": "部署",
            "name": "限定",
            "leaders": ["owner"],
            "members": [],
        },
    ).json()
    changed = c.put(
        "/api/documents/" + first["id"] + "/settings",
        json={
            "project": current["project"],
            "steps": current["steps"],
            "viewers": [viewer["id"]],
            "expected": current["sequence"],
        },
    )
    assert changed.status_code == 200, changed.text
    login("reader")
    assert answers(first["id"])["status"] == "根拠不足"
    hits = c.post("/api/search", json={"query": "支給額 B2"}).json()
    assert all(hit["document"] != first["id"] for hit in hits)
    assert c.get("/api/documents/" + first["id"], params={"revision": current["published"]}).status_code == 404


@pytest.mark.parametrize("change", ["tamper", "replace", "revoke", "unchanged"])
@pytest.mark.parametrize("route", ["search", "answers"])
def test_native_evidence_handoff_and_index_tamper(table_client, monkeypatch, change, route):
    """候補選択後の別接続の公開版指紋変更と破損した索引を返却前に拒否する。"""
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = approve(c, submit_native(c, create(c), 3500, "照合対象"))
    revision = doc["published"]
    pending = submit_native(c, doc, 4000, "照合対象")
    viewer = c.post("/api/groups", json={"kind": "部署", "name": "限定", "leaders": ["owner"]}).json()

    worker.process(revision)
    with store.transaction(write=True) as db:
        index = db.get("index", revision)
        bad = {**index, "native_projection": {**index["native_projection"], "digest": "0" * 64}}
        db.put("index", bad)
    login("reader")
    query = {"query": "支給額 B2", "document": doc["id"]}
    assert c.post("/api/answers", json=query).json()["citations"] == []
    with store.transaction(write=True) as db:
        db.get("index", revision)
        db.put("index", index)

    conn = store.connect()
    assert conn.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
    conn.close()
    renew = store.Store.renew_read
    changes = []

    def changed(db):
        with store.transaction(write=True) as other:
            if change == "tamper":
                rev = other.get("rev", revision)
                other.put("rev", {**rev, "native_derivation": {**rev["native_derivation"], "digest": "1" * 64}})
            elif change == "replace":
                Wiki(other, store.Objects(), "lead").vote(doc["id"], pending["draft"], True, pending["sequence"])
            elif change == "revoke":
                Wiki(other, store.Objects(), "owner").document(
                    {
                        "project": doc["project"],
                        "viewers": [viewer["id"]],
                        "steps": doc["steps"],
                        "expected": pending["sequence"],
                    },
                    doc["id"],
                )
        changes.append(True)
        renew(db)

    monkeypatch.setattr(store.Store, "renew_read", changed)
    response = c.post("/api/" + route, json=query if route == "answers" else {"query": query["query"]})
    assert response.status_code == 200
    hits = response.json()["citations"] if route == "answers" else response.json()
    if change == "unchanged":
        assert any(hit.get("native", {}).get("range") == "B2" and hit["revision"] == revision for hit in hits)
    else:
        assert hits == [] and "3,500" not in response.text and "4,000" not in response.text
    assert changes == [True]


def test_native_evidence_named_merge_missing_and_legacy(table_client, monkeypatch, tmp_path):
    """明細名・結合の固定範囲、可視グラフの欠測と非公開旧計算を区別する。"""
    book = Workbook.model_validate(fixture_book("a" * 32, 3500)).model_dump()
    sheet = book["tables"][0]["sheets"][0]
    rect = {"first_row": "r1", "last_row": "r3", "first_column": "c1", "last_column": "c2"}
    sheet["data_tables"] = [{"id": "sales", "name": "支店精算", "range": rect, "filters": []}]
    chart = book["chart_views"][0]
    chart.update(pivot=None, named="sales", category="c1", scope="visible")
    chart["series"][0]["field"] = "c2"
    sheet["cells"].append({"row": "r3", "column": "c1", "input": {"kind": "text", "value": "欠測対象"}})
    sheet["cells"].append({"row": "r3", "column": "c2", "input": {"kind": "blank", "value": None}})
    quotes = list(native_evidence.projections(book))
    assert any("支店精算" in q["text"] for q in quotes)
    plotted = [q for q in quotes if q["native"]["kind"] == "chart"]
    assert len(plotted) == 1 and "表示行のみ" in plotted[0]["text"]
    assert plotted[0]["native"]["source_range"] == "A1:B3"
    chart.update(scope="all", named=None, range=rect)
    sheet["data_tables"] = []
    sheet["rows"][2]["hidden"] = True
    assert all(q["native"]["kind"] != "chart" for q in native_evidence.projections(book))
    sheet["rows"][2]["hidden"] = False
    sheet["columns"][1]["hidden"] = True
    assert all(q["native"]["kind"] != "chart" for q in native_evidence.projections(book))
    sheet["columns"][1]["hidden"] = False
    sheet["data_tables"] = []
    chart["category"] = "missing"
    sheet["pivot_views"][0]["destination"]["row"] = "missing"
    sheet["merges"] = [{"first_row": "r1", "last_row": "r1", "first_column": "c1", "last_column": "c2"}]
    merged = list(native_evidence.projections(book))
    assert all(q["native"]["kind"] == "cell" for q in merged)
    assert merged[0]["native"]["range"] == "A1:B1"
    assert all(q["native"]["range"] != "B1" for q in merged)
    assert list(native_evidence.projections(None)) == []

    # 旧形式は閲覧できても、検証前の数値を根拠として扱わない。
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = submit_native(c, create(c, approval=False), 3500, "固定旧版")
    rid = doc["published"]
    with store.transaction(write=True) as db:
        rev = db.get("rev", rid)
        body = store.Objects().read(rid)
        rev.pop("native_derivation")
        body.pop("native_derivation")
        db.put("rev", rev)
        (tmp_path / "objects" / rid).write_text(json.dumps(body, ensure_ascii=False))
    login("reader")
    assert c.get("/api/documents/" + doc["id"]).status_code == 200
    assert c.post("/api/answers", json={"query": "支給額 B2", "document": doc["id"]}).json()["citations"] == []
    assert c.post("/api/search", json={"query": "支給額 B2"}).json() == []
    # 同じ版の原本の指紋破損は、索引や推測値への切替で隠さない。
    with store.transaction(write=True) as db:
        rev = db.get("rev", rid)
        db.put("rev", {**rev, "spreadsheet_digest": "0" * 64})
    assert c.post("/api/answers", json={"query": "支給額 B2", "document": doc["id"]}).json()["citations"] == []
