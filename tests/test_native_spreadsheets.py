"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""

import copy
import json

import pytest
from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.backend.src.spreadsheet import Workbook
from packages.database.src import store


@pytest.fixture
def table_client(tmp_path, monkeypatch):
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "FUMITSUGI_NATIVE_SPREADSHEETS"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "wiki.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-187")
    try:
        with TestClient(app, raise_server_exceptions=False) as client:
            login("owner")
            yield client
    finally:
        app.dependency_overrides.clear()


def login(actor):
    app.dependency_overrides[principal] = lambda: (actor, False, False)


def create(client, *, approval=True, restricted=False):
    project = client.post(
        "/api/groups",
        json={
            "kind": "プロジェクト",
            "name": "編集担当",
            "leaders": ["owner", "lead"],
            "members": ["editor"],
        },
    )
    assert project.status_code == 201
    created = client.post(
        "/api/documents",
        json={
            "project": project.json()["id"],
            "steps": ["project_leader"] if approval else [],
            "request_access": restricted,
            "access_steps": ["project_leader"] if restricted else [],
        },
    )
    assert created.status_code == 201
    return created.json()


def workbook(document, amount=2000):
    def table(identifier):
        return {
            "id": f"{document}/{identifier}",
            "name": "旅費明細",
            "sheets": [
                {
                    "id": "sheet",
                    "name": "4月",
                    "rows": [{"id": "r1"}, {"id": "r2"}],
                    "columns": [{"id": "c1"}, {"id": "c2"}],
                    "cells": [
                        {
                            "row": "r1",
                            "column": "c1",
                            "input": {"kind": "text", "value": "部署"},
                            "style": {
                                "bold": True,
                                "borders": {"bottom": {"line": "double", "width": 2, "color": "#001122"}},
                            },
                        },
                        {"row": "r2", "column": "c1", "input": {"kind": "number", "value": 2}},
                        {
                            "row": "r2",
                            "column": "c2",
                            "input": {"kind": "blank", "value": None},
                            "formula": "=A2*1000",
                            "result": {"kind": "number", "value": amount},
                            "style": {"number_format": "#,##0", "alignment": "right"},
                        },
                    ],
                    "merges": [{"first_row": "r1", "last_row": "r1", "first_column": "c1", "last_column": "c2"}],
                    "pivots": [
                        {
                            "id": "pivot",
                            "source": {
                                "first_row": "r1",
                                "last_row": "r2",
                                "first_column": "c1",
                                "last_column": "c2",
                            },
                            "rows": ["c1"],
                            "columns": [],
                            "value_column": "c2",
                            "aggregate": "sum",
                        }
                    ],
                    "charts": [{"id": "chart", "kind": "bar", "title": "月別", "pivot": "pivot"}],
                }
            ],
        }

    return {
        "format_version": 1,
        "document": document,
        "tables": [table("one"), table("two")],
        "placements": [{"section": 1, "table": f"{document}/one"}, {"section": 1, "table": f"{document}/two"}],
    }


def payload(doc, table=None):
    data = {
        "title": "旅費精算",
        "expected": doc["sequence"],
        "sections": [
            {"heading": "明細", "text": "" if table is not None else "旧版本文"},
        ],
    }
    if table is not None:
        data["spreadsheet"] = table
    return data


def submit(client, doc, body):
    return client.post(f"/api/documents/{doc['id']}/revisions", json=body)


def approve(client, doc):
    login("lead")
    response = client.post(
        f"/api/documents/{doc['id']}/votes",
        json={
            "revision": doc["draft"],
            "expected": doc["sequence"],
            "accept": True,
        },
    )
    assert response.status_code == 200, response.text
    login("owner")
    return response.json()


def view(client, doc, workspace=False):
    return client.get(f"/api/documents/{doc['id']}", params={"workspace": workspace})


def database():
    with store.transaction() as db:
        return {kind: db.rows(kind) for kind in ("doc", "rev", "audit", "outbox", "personal-draft")}


def test_native_spreadsheet_revision_roundtrip(table_client, monkeypatch, tmp_path):
    """表なしの文書を保ちつつ二つの同名表と本文を同一版として保存し、承認前後で読者へ正しい版を返す。"""
    client = table_client
    doc = create(client, restricted=True)
    result = submit(client, doc, payload(doc))
    assert result.status_code == 201
    doc = approve(client, result.json())
    legacy = doc["published"]
    legacy_bytes = (tmp_path / "objects" / legacy).read_bytes()
    login("reader")
    assert view(client, doc).status_code == 404
    grant = client.post(f"/api/documents/{doc['id']}/access-requests").json()
    login("lead")
    assert (
        client.post(
            f"/api/access-requests/{grant['id']}/votes", json={"expected": grant["generation"], "accept": True}
        ).status_code
        == 200
    )
    login("reader")
    old = view(client, doc).json()
    assert old["id"] == legacy and old["sections"] == [{"heading": "明細", "text": "旧版本文"}]
    assert "spreadsheet" not in old

    login("owner")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    native = workbook(doc["id"])
    # 閲覧承認により文書世代が変わる場合は作業版の最新世代を基準とする。
    with store.transaction() as db:
        doc = db.get("doc", doc["id"])
    result = submit(client, doc, payload(doc, native))
    assert result.status_code == 201, result.text
    pending = result.json()
    draft = view(client, pending, True).json()
    canonical = Workbook.model_validate(native).model_dump()
    assert draft["id"] == pending["draft"] and draft["spreadsheet"] == canonical
    assert draft["sections"] == [{"heading": "明細", "text": ""}] and draft["attachments"] == []
    login("reader")
    assert view(client, pending, True).status_code == 403
    assert view(client, pending).json()["id"] == legacy
    doc = approve(client, pending)
    login("reader")
    first = view(client, doc).json()
    assert first["spreadsheet"] == canonical and first["id"] == doc["published"]
    old_id = first["id"]
    old_bytes = (tmp_path / "objects" / old_id).read_bytes()
    login("owner")
    revised = workbook(doc["id"], amount=2500)
    next_version = submit(client, doc, payload(doc, revised))
    assert next_version.status_code == 201
    pending = next_version.json()
    login("reader")
    assert view(client, pending).json()["spreadsheet"] == canonical
    new = approve(client, pending)
    login("reader")
    latest = view(client, new).json()
    assert latest["spreadsheet"] == Workbook.model_validate(revised).model_dump()
    assert latest["id"] != old_id and latest["document"] == doc["id"]
    assert (tmp_path / "objects" / old_id).read_bytes() == old_bytes
    assert (tmp_path / "objects" / legacy).read_bytes() == legacy_bytes
    login("outsider")
    assert view(client, new).status_code == 404


def invalid_table(data, mutation):
    first = data["tables"][0]
    sheet = first["sheets"][0]

    def oversized():
        sheet["rows"].extend({"id": f"extra{i}"} for i in range(6))
        sheet["cells"].extend(
            {"row": f"extra{i}", "column": "c1", "input": {"kind": "text", "value": "あ" * 8000}} for i in range(6)
        )

    mutations = {
        "version": lambda: data.update(format_version=2),
        "version-bool": lambda: data.update(format_version=True),
        "version-float": lambda: data.update(format_version=1.0),
        "foreign-id": lambda: first.update(id="f" * 32 + "/one"),
        "duplicate-table": lambda: data["tables"].append(copy.deepcopy(first)),
        "duplicate-placement": lambda: data["placements"].append(data["placements"][0]),
        "unknown-placement": lambda: data["placements"][0].update(table=data["document"] + "/unknown"),
        "section": lambda: data["placements"][0].update(section=2),
        "duplicate-sheet": lambda: first["sheets"].append(copy.deepcopy(sheet)),
        "duplicate-row": lambda: sheet["rows"].append(sheet["rows"][0]),
        "duplicate-column": lambda: sheet["columns"].append(sheet["columns"][0]),
        "duplicate-cell": lambda: sheet["cells"].append(sheet["cells"][0]),
        "invalid-cell": lambda: sheet["cells"][0].update(row="unknown"),
        "invalid-type": lambda: sheet["cells"][1]["input"].update(value="2"),
        "invalid-number": lambda: sheet["cells"][1]["input"].update(value=10**20),
        "invalid-date": lambda: sheet["cells"][1].update(input={"kind": "date", "value": "2026-13-01"}),
        "oversized-value": lambda: sheet["cells"][0]["input"].update(value="a" * 8001),
        "oversized-workbook": oversized,
        "invalid-formula": lambda: sheet["cells"][2].update(result=None),
        "invalid-range": lambda: sheet["merges"][0].update(last_column="unknown"),
        "reverse-range": lambda: sheet["pivots"][0]["source"].update(first_row="r2", last_row="r1"),
        "overlap": lambda: sheet["merges"].append(sheet["merges"][0]),
        "invalid-pivot": lambda: sheet["pivots"][0].update(value_column="unknown"),
        "invalid-chart": lambda: sheet["charts"][0].update(pivot="unknown"),
        "chart-two-sources": lambda: sheet["charts"][0].update(source=sheet["pivots"][0]["source"]),
        "duplicate-analytic": lambda: sheet["charts"][0].update(id="pivot"),
    }
    mutations[mutation]()
    return data


@pytest.mark.parametrize(
    "mutation",
    [
        "version",
        "version-bool",
        "version-float",
        "foreign-id",
        "duplicate-table",
        "duplicate-placement",
        "unknown-placement",
        "section",
        "duplicate-sheet",
        "duplicate-row",
        "duplicate-column",
        "duplicate-cell",
        "invalid-cell",
        "invalid-type",
        "invalid-number",
        "invalid-date",
        "oversized-value",
        "oversized-workbook",
        "invalid-formula",
        "invalid-range",
        "reverse-range",
        "overlap",
        "invalid-pivot",
        "invalid-chart",
        "chart-two-sources",
        "duplicate-analytic",
    ],
)
def test_native_spreadsheet_invalid_references(table_client, monkeypatch, mutation):
    """不明な形式、重複したID、別文書、セルと範囲・集計の不正参照は公開・保存の前に拒否する。"""
    client = table_client
    doc = create(client, approval=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    initial = submit(client, doc, payload(doc))
    assert initial.status_code == 201
    doc = initial.json()
    before = database()
    invalid = invalid_table(workbook(doc["id"]), mutation)
    response = submit(client, doc, payload(doc, invalid))
    assert response.status_code == 422, response.text
    assert database() == before
    assert "spreadsheet" not in view(client, doc).json()
    if mutation == "foreign-id":
        cross_document = workbook("f" * 32)
        denied = submit(client, doc, payload(doc, cross_document))
        assert denied.status_code == 422, denied.text
        assert database()["doc"][0]["published"] == doc["published"]


@pytest.mark.parametrize("stage", ["object", "rev", "doc"])
def test_native_spreadsheet_atomic_retry(table_client, monkeypatch, tmp_path, stage):
    """本文・表のオブジェクト保存または版・文書の確定途中に停止しても、旧版を保持し再送で版を増やさない。"""
    client = table_client
    doc = create(client, approval=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    initial_data = workbook(doc["id"])
    initial = submit(client, doc, payload(doc, initial_data))
    assert initial.status_code == 201, initial.text
    doc = initial.json()
    old_id = doc["published"]
    before = database()
    old_bytes = (tmp_path / "objects" / old_id).read_bytes()
    revised = payload(doc, workbook(doc["id"], amount=3000))
    with monkeypatch.context() as m:
        if stage == "object":
            original_save = store.Objects.save

            def interrupted(objects, revision, data):
                original_save(objects, revision, data)
                raise TimeoutError("synthetic object interruption")

            m.setattr(store.Objects, "save", interrupted)
        else:
            original_put = store.Store.put

            def interrupted(db, kind, data):
                saved = original_put(db, kind, data)
                if kind == stage:
                    raise TimeoutError("synthetic DB interruption")
                return saved

            m.setattr(store.Store, "put", interrupted)
        assert submit(client, doc, revised).status_code == 500
    assert database() == before
    assert (tmp_path / "objects" / old_id).read_bytes() == old_bytes
    assert view(client, doc).json()["spreadsheet"] == Workbook.model_validate(initial_data).model_dump()
    retry = submit(client, doc, revised)
    assert retry.status_code == 201, retry.text
    saved = retry.json()
    assert saved["sequence"] == doc["sequence"] + 1 and saved["published"] != old_id
    before_conflict = database()
    assert submit(client, doc, revised).status_code == 409
    assert database() == before_conflict
    assert len(before_conflict["rev"]) == 2
    from packages.backend.src.outbox import unreferenced

    candidates = {path.name for path in (tmp_path / "objects").iterdir()}
    with store.transaction() as db:
        orphans = unreferenced(db, candidates)
    assert len(orphans) == 1
    assert client.get(f"/api/documents/{doc['id']}", params={"revision": next(iter(orphans))}).status_code == 404

    assert (
        view(client, saved).json()["spreadsheet"] == Workbook.model_validate(revised["spreadsheet"]).model_dump()
    )


def test_native_spreadsheet_draft_and_recovery(table_client, monkeypatch, tmp_path):
    """本人の表付き下書きを世代で保護し、旧クライアント・無効化時・破損時の空表上書きを防ぐ。"""
    client = table_client
    doc = create(client, approval=False)
    native = workbook(doc["id"])
    native_payload = payload(doc, native)
    assert submit(client, doc, native_payload).status_code == 409
    assert database()["rev"] == []
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    result = submit(client, doc, native_payload)
    assert result.status_code == 201
    doc = result.json()
    route = f"/api/documents/{doc['id']}/personal-draft"
    draft = {
        "title": "旅費精算",
        "text": "## 明細",
        "expected": doc["sequence"],
        "generation": 0,
        "spreadsheet": native,
    }
    saved = client.put(route, json=draft)
    assert saved.status_code == 200, saved.text
    assert saved.json()["spreadsheet"] == Workbook.model_validate(native).model_dump()
    login("editor")
    assert client.get(route).json() == {"draft": None}
    login("reader")
    assert client.get(route).status_code == 403
    login("owner")
    changed = {**draft, "generation": 1, "spreadsheet": workbook(doc["id"], 5000)}
    assert client.put(route, json=changed).status_code == 200
    before_conflict = database()
    assert client.put(route, json=draft).status_code == 409
    assert (
        client.put(
            route, json={k: v for k, v in changed.items() if k != "spreadsheet"} | {"generation": 2}
        ).status_code
        == 409
    )
    assert submit(client, doc, payload(doc)).status_code == 409
    assert database() == before_conflict
    assert (
        client.get(route).json()["draft"]["spreadsheet"]
        == Workbook.model_validate(changed["spreadsheet"]).model_dump()
    )
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS")
    assert submit(client, doc, payload(doc, native)).status_code == 409
    assert view(client, doc).json()["spreadsheet"] == Workbook.model_validate(native).model_dump()
    # 破損したimmutable blobは空表へ変換せず読込・再保存を拒否する。
    body_path = tmp_path / "objects" / doc["published"]
    original = body_path.read_bytes()
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    damaged = json.loads(original)
    damaged["spreadsheet"]["format_version"] = 2
    other = json.loads(original)
    other["spreadsheet"]["tables"][0]["sheets"][0]["cells"][0]["input"]["value"] = "改変"
    for bad in (damaged, other, {"sections": []}, []):
        body_path.write_text(json.dumps(bad))
        assert view(client, doc).status_code == 409
        assert submit(client, doc, native_payload | {"expected": doc["sequence"]}).status_code == 409
        assert database()["doc"][0]["published"] == doc["published"]
    body_path.write_text("{")
    assert view(client, doc).status_code == 409
    body_path.write_bytes(original)
    assert view(client, doc).json()["spreadsheet"] == Workbook.model_validate(native).model_dump()


def test_native_spreadsheet_production_flag_denied(table_client, monkeypatch):
    """共同床の実配備確認までは配備版でflagを指定しても活性化せず、旧クライアントの省略を拒否する。"""
    client = table_client
    doc = create(client, approval=False)
    native = workbook(doc["id"])
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    from packages.backend.src.spreadsheet import native_enabled

    with monkeypatch.context() as environment:
        environment.setenv("BODY_BUCKET", "synthetic-should-not-contact")
        assert not native_enabled()
    with monkeypatch.context() as environment:
        environment.delenv("WIKI_OBJECTS")
        assert not native_enabled()
    monkeypatch.setenv("FUMITSUGI_SOURCE_SHA", "a" * 40)
    assert "native_spreadsheets" not in client.get("/api/me").json()
    assert submit(client, doc, payload(doc, native)).status_code == 409
    assert database()["rev"] == []
    monkeypatch.delenv("FUMITSUGI_SOURCE_SHA")
    assert client.get("/api/me").json()["native_spreadsheets"] is True
    response = submit(client, doc, payload(doc, native))
    assert response.status_code == 201
    latest = response.json()
    login("editor")
    before = database()
    assert (
        client.put(
            f"/api/documents/{doc['id']}/personal-draft",
            json={
                "title": "旧クライアント",
                "text": "## 明細\n本文のみ",
                "generation": 0,
                "expected": latest["sequence"],
            },
        ).status_code
        == 409
    )
    assert database() == before
