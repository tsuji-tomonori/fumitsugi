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


def managed_workbook(document, amount=2000):
    """公開用の同じ二表・式・集計・グラフを、偽のcacheを使わず正しい値で構成する。"""
    from packages.model.src.spreadsheet_chart import fields
    from packages.model.src.spreadsheet_formula import recalculate

    result = workbook(document, amount)
    result["chart_views"] = []
    result["chart_placements"] = []
    for table in result["tables"]:
        sheet = table["sheets"][0]
        sheet["cells"][1]["input"]["value"] = amount / 1000
        sheet["pivots"] = []
        sheet["charts"] = []
        sheet["calculation_version"] = 1
        sheet["rows"].extend({"id": f"r{i}"} for i in range(3, 9))
        sheet["columns"].append({"id": "c3"})
        sheet["pivot_views"] = [
            {
                "id": "pivot",
                "source": {"first_row": "r1", "last_row": "r2", "first_column": "c1", "last_column": "c2"},
                "destination": {"row": "r4", "column": "c1"},
                "rows": [{"column": "c1", "group": "value", "direction": "asc"}],
                "columns": [],
                "values": [{"column": "c2", "aggregate": "sum", "ratio": "none"}],
                "filters": [],
                "scope": "all",
                "row_depth": 1,
                "column_depth": 0,
            }
        ]
        table["sheets"][0] = recalculate(sheet)[0]
        chart = {
            "id": document + "/chart-" + table["id"].split("/")[-1],
            "table": table["id"],
            "sheet": "sheet",
            "pivot": "pivot",
            "scope": "all",
            "orientation": "columns",
        }
        series = fields(result, chart)
        chart.update(
            kind="bar",
            category=series[0][0],
            series=[
                {"field": series[1][0], "name": "金額", "color": "#2458b8", "stroke": "solid", "marker": "circle"}
            ],
            title="月別",
            alt="旅費集計",
        )
        result["chart_views"].append(chart)
        result["chart_placements"].append({"section": 1, "chart": chart["id"]})
    return result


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
        if table.get("chart_views"):
            from packages.frontend.src.web_app.native_tables import chart_marker, marker

            data["sections"][0]["text"] = "\n".join(
                [
                    *[marker(t["id"]) for t in table["tables"]],
                    *[chart_marker(c["id"]) for c in table["chart_views"]],
                ]
            )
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
    native = managed_workbook(doc["id"])
    # 閲覧承認により文書世代が変わる場合は作業版の最新世代を基準とする。
    with store.transaction() as db:
        doc = db.get("doc", doc["id"])
    result = submit(client, doc, payload(doc, native))
    assert result.status_code == 201, result.text
    pending = result.json()
    draft = view(client, pending, True).json()
    canonical = Workbook.model_validate(native).model_dump()
    assert draft["id"] == pending["draft"] and draft["spreadsheet"] == canonical
    assert draft["sections"] == payload(doc, native)["sections"] and draft["attachments"] == []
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
    revised = managed_workbook(doc["id"], amount=2500)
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
    initial_data = managed_workbook(doc["id"])
    initial = submit(client, doc, payload(doc, initial_data))
    assert initial.status_code == 201, initial.text
    doc = initial.json()
    old_id = doc["published"]
    before = database()
    old_bytes = (tmp_path / "objects" / old_id).read_bytes()
    revised = payload(doc, managed_workbook(doc["id"], amount=3000))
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
    from tests.storage_trace97 import unreferenced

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
    native = managed_workbook(doc["id"])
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
    changed = {**draft, "generation": 1, "spreadsheet": managed_workbook(doc["id"], 5000)}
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
    native = managed_workbook(doc["id"])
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


def test_native_managed_formula_authoritative_http(table_client, monkeypatch):
    """同じ式正本で再計算し、虚偽結果・遅延結果・旧形式への降格をHTTPと確定行で拒否する。"""
    from packages.model.src.spreadsheet_formula import recalculate

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    data = workbook(doc["id"])
    data["tables"] = data["tables"][:1]
    data["placements"] = data["placements"][:1]
    sheet = data["tables"][0]["sheets"][0]
    sheet["pivots"] = []
    sheet["charts"] = []
    sheet["calculation_version"] = 1
    data["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    result = submit(client, doc, payload(doc, data))
    assert result.status_code == 201, result.text
    doc = result.json()
    existing = view(client, doc).json()["spreadsheet"]
    assert existing["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] == 2000
    before = database()
    for change in ("forged-result", "stale-result", "downgrade", True, 1.0, 2, "1", None):
        bad = copy.deepcopy(existing)
        target = bad["tables"][0]["sheets"][0]
        if change == "forged-result":
            target["cells"][2]["result"]["value"] = 999
        elif change == "stale-result":
            target["cells"][1]["input"]["value"] = 3
        elif change == "downgrade":
            target.pop("calculation_version")
        else:
            target["calculation_version"] = change
        failure = submit(client, doc, payload(doc, bad))
        assert failure.status_code == (409 if change == "downgrade" or change is None else 422), failure.text
        after = database()
        assert {k: after[k] for k in ("doc", "rev", "personal-draft")} == {
            k: before[k] for k in ("doc", "rev", "personal-draft")
        }
    valid = copy.deepcopy(existing)
    changed = valid["tables"][0]["sheets"][0]
    changed["cells"][1]["input"]["value"] = 3
    valid["tables"][0]["sheets"][0] = recalculate(changed)[0]
    accepted = submit(client, doc, payload(doc, valid))
    assert accepted.status_code == 201, accepted.text
    latest = view(client, accepted.json()).json()["spreadsheet"]
    assert latest["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] == 3000
    assert latest["tables"][0]["id"] == existing["tables"][0]["id"]


def test_native_clock_formula_revision_snapshot_http(table_client, monkeypatch):
    """計算時点・時刻帯を公開版に固定し、欠落・未来・偽結果を実HTTPで拒否する。"""
    from packages.model.src.spreadsheet_formula import recalculate

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    data = workbook(doc["id"])
    data["tables"] = data["tables"][:1]
    data["placements"] = data["placements"][:1]
    sheet = data["tables"][0]["sheets"][0]
    sheet["pivots"] = []
    sheet["charts"] = []
    sheet.update(calculation_version=1, calculation_at="2000-02-29T15:00:00Z", calculation_zone="Asia/Tokyo")
    sheet["cells"][2]["formula"] = "=NOW()"
    data["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    result = submit(client, doc, payload(doc, data))
    assert result.status_code == 201, result.text
    doc = result.json()
    saved = view(client, doc).json()["spreadsheet"]
    assert saved["tables"][0]["sheets"][0]["cells"][2]["result"] == {
        "kind": "datetime",
        "value": "2000-03-01T00:00:00",
    }
    assert view(client, doc).json()["spreadsheet"] == saved
    before = database()
    for mode in ("missing", "wrong-zone", "future", "forged", "orphan", "bad-time"):
        proposed = copy.deepcopy(saved)
        candidate = proposed["tables"][0]["sheets"][0]
        if mode == "missing":
            candidate.pop("calculation_at")
        elif mode == "wrong-zone":
            candidate["calculation_zone"] = "Europe/London"
        elif mode == "future":
            candidate["calculation_at"] = "2999-12-31T15:00:00Z"
            proposed["tables"][0]["sheets"][0] = recalculate(candidate)[0]
        elif mode == "forged":
            candidate["cells"][2]["result"]["value"] = "2000-02-29T15:00:00"
        elif mode == "orphan":
            candidate.pop("calculation_version")
        else:
            candidate["calculation_at"] = "2000-02-29T24:00:00Z"
        failure = submit(client, doc, payload(doc, proposed))
        assert failure.status_code == 422, failure.text
        after = database()
        assert {k: after[k] for k in ("doc", "rev", "personal-draft")} == {
            k: before[k] for k in ("doc", "rev", "personal-draft")
        }


def test_native_value_schema_contract():
    """値のkind別の制約と正規化後UTF8容量をOpenAPI正本に露出し、型契約を維持する。"""
    from packages.backend.src.spreadsheet import DATETIME_PATTERN, MAX_BYTES, TIME_PATTERN, VALUE_TYPES, Value

    schema = Value.model_json_schema()
    observed = {
        item["if"]["properties"]["kind"]["const"]: item["then"]["properties"]["value"] for item in schema["allOf"]
    }
    assert observed == VALUE_TYPES
    assert observed["blank"] == {"type": "null"}
    assert observed["text"]["maxLength"] == 8000 and observed["error"]["maxLength"] == 8000
    assert observed["number"] == {"type": "number", "minimum": -(10**15), "maximum": 10**15}
    assert observed["boolean"] == {"type": "boolean"}
    assert observed["time"]["pattern"] == TIME_PATTERN and observed["datetime"]["pattern"] == DATETIME_PATTERN
    assert observed["date"]["x-calendar-validation"] == "date.fromisoformat"
    assert Value.model_validate({"kind": "date", "value": "20240229"}).value == "20240229"
    assert Workbook.model_json_schema()["x-normalized-max-bytes"] == MAX_BYTES == 100_000
    from packages.backend.src.spreadsheet import Sheet

    clock = Sheet.model_json_schema()
    assert {tuple(item["if"]["required"]): tuple(item["then"]["required"]) for item in clock["allOf"]} == {
        ("calculation_at",): ("calculation_zone", "calculation_version"),
        ("calculation_zone",): ("calculation_at", "calculation_version"),
        ("table_formula",): ("calculation_version",),
    }
    cross_sheet = next(item for item in clock["allOf"] if item["if"]["required"] == ["table_formula"])
    assert cross_sheet["if"]["properties"] == {"table_formula": {"const": True}}
    assert cross_sheet["then"]["properties"] == {"calculation_version": {"type": "integer", "const": 1}}
    assert clock["x-clock-formula"]["future_tolerance_seconds"] == 300


def test_native_named_data_table_http(table_client, monkeypatch):
    """明細の範囲・条件・式を正本の版と一体で保存し、偽cache・不正見出し・定義降格を拒否する。"""
    from packages.frontend.src.web_app.native_grid import Grid
    from tests.test_spreadsheet_data_table import model

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    grid, identifier = model()
    grid.table["id"] = doc["id"] + "/data"
    data = {
        "format_version": 1,
        "document": doc["id"],
        "tables": [grid.table],
        "placements": [{"section": 1, "table": grid.table["id"]}],
    }
    result = submit(client, doc, payload(doc, data))
    assert result.status_code == 201, result.text
    doc = result.json()
    original = view(client, doc).json()["spreadsheet"]
    original_sheet = original["tables"][0]["sheets"][0]
    assert original_sheet["data_tables"][0]["id"] == identifier
    before = database()
    sales = {
        "column": original_sheet["columns"][0]["id"],
        "mode": "values",
        "values": [{"kind": "text", "value": "営業"}],
    }
    for mode in ("header", "stale", "formula-filter", "downgrade"):
        bad = copy.deepcopy(original)
        sheet = bad["tables"][0]["sheets"][0]
        if mode == "header":
            sheet["cells"][0]["input"] = {"kind": "blank", "value": None}
        elif mode == "stale":
            sheet["data_tables"][0]["filters"] = [sales]  # フィルター適用後のSUBTOTALに更新していない。
        elif mode == "formula-filter":
            sheet["data_tables"][0]["filters"] = [
                {"column": sheet["columns"][4]["id"], "mode": "number", "lower": {"kind": "number", "value": 1}}
            ]
        else:
            sheet.pop("data_tables")
        failure = submit(client, doc, payload(doc, bad))
        assert failure.status_code == (409 if mode == "downgrade" else 422), failure.text
        after = database()
        assert {k: after[k] for k in ("doc", "rev", "personal-draft")} == {
            k: before[k] for k in ("doc", "rev", "personal-draft")
        }
    editor = Grid(original["tables"][0])
    editor.filter_named(identifier, sales)
    editor.sort_named(
        identifier, [{"column": original_sheet["columns"][4]["id"], "kind": "number", "direction": "asc"}]
    )
    changed = copy.deepcopy(original)
    changed["tables"][0] = editor.table
    accepted = submit(client, doc, payload(doc, changed))
    assert accepted.status_code == 201, accepted.text
    latest = view(client, accepted.json()).json()["spreadsheet"]
    reader = Grid(latest["tables"][0])
    assert reader.cell(5, 3)["result"]["value"] == 6500
    assert reader.cell(5, 4)["result"]["value"] == 3500
    reader.filter_named(identifier, clear_all=True, temporary=True)
    assert reader.cell(5, 4)["result"]["value"] == 6500
    assert view(client, accepted.json()).json()["spreadsheet"] == latest


def test_native_pivot_revision_http(table_client, monkeypatch):
    """同じ原本・版・権限下の集計定義、出力衝突、旧形式、改変をHTTPで検証する。"""
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.model.src.spreadsheet_pivot import observations
    from tests.test_spreadsheet_pivot import fixture

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    grid, cfg = fixture()
    grid.table["id"] = doc["id"] + "/pivot"
    grid.save_pivot(cfg)
    book = {
        "format_version": 1,
        "document": doc["id"],
        "tables": [grid.table],
        "placements": [{"section": 1, "table": grid.table["id"]}],
    }
    result = submit(client, doc, payload(doc, book))
    assert result.status_code == 201, result.text
    doc = result.json()
    original = view(client, doc).json()["spreadsheet"]
    sheet = original["tables"][0]["sheets"][0]
    assert observations(sheet)[0]["pivot"]["matrix"][0][1]["value"] == 3500
    before = database()
    for mode in ("destination", "direct", "downgrade", "unknown"):
        bad = copy.deepcopy(original)
        s = bad["tables"][0]["sheets"][0]
        if mode == "destination":
            s["pivot_views"][0]["destination"]["row"] = s["rows"][0]["id"]
        elif mode == "direct":
            s["cells"].append(
                {
                    "row": s["rows"][8]["id"],
                    "column": s["columns"][0]["id"],
                    "input": {"kind": "text", "value": "上書き"},
                }
            )
        elif mode == "unknown":
            s["pivot_views"][0]["values"][0]["column"] = "missing"
        else:
            s.pop("pivot_views")
        res = submit(client, doc, payload(doc, bad))
        assert res.status_code == (409 if mode == "downgrade" else 422), res.text
        assert {k: database()[k] for k in ("doc", "rev", "personal-draft")} == {
            k: before[k] for k in ("doc", "rev", "personal-draft")
        }
    editor = Grid(original["tables"][0])
    editor.select(1, 3)
    editor.write("2000", kind="number")
    change = copy.deepcopy(original)
    change["tables"][0] = editor.table
    accepted = submit(client, doc, payload(doc, change))
    assert accepted.status_code == 201, accepted.text
    latest = view(client, accepted.json()).json()["spreadsheet"]
    assert observations(latest["tables"][0]["sheets"][0])[0]["pivot"]["matrix"][0][1]["value"] == 4500
    assert observations(sheet)[0]["pivot"]["matrix"][0][1]["value"] == 3500
    login("unknown")
    assert submit(client, accepted.json(), payload(accepted.json(), change)).status_code == 403


def test_native_chart_version_and_placement_http(table_client, monkeypatch):
    """本文・グラフの同一版、本文移動、欠損・旧形式拒否、明示削除を実HTTPとDBで確認する。"""
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import chart_marker, marker
    from packages.model.src.spreadsheet_chart import observation
    from tests.test_spreadsheet_chart import chart_fixture

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    grid, book, conf, _ = chart_fixture()
    table_id = doc["id"] + "/source"
    chart_id = doc["id"] + "/chart"
    grid.table["id"] = table_id
    book.update(
        document=doc["id"],
        tables=[grid.table],
        placements=[{"section": 1, "table": table_id}],
        chart_views=[conf | {"id": chart_id, "table": table_id}],
        chart_placements=[{"section": 1, "chart": chart_id}],
    )

    def body(document, workbook, section=1, marker_chart=True):
        item = payload(document, workbook)
        item["sections"] = [
            {
                "heading": "明細",
                "text": marker(table_id)
                + "\n"
                + (chart_marker(chart_id) if marker_chart and section == 1 else "前"),
            },
            {"heading": "次節", "text": chart_marker(chart_id) if marker_chart and section == 2 else "後"},
        ]
        return item

    created = submit(client, doc, body(doc, book))
    assert created.status_code == 201, created.text
    doc = created.json()
    original = view(client, doc).json()["spreadsheet"]
    assert observation(original, original["chart_views"][0])["items"][0]["values"] == [3500]
    before = database()
    for mode in ("placement", "foreign", "axis", "removed"):
        bad = copy.deepcopy(original)
        if mode == "placement":
            bad["chart_placements"][0]["section"] = 2
        elif mode == "foreign":
            bad["chart_views"][0]["table"] = "e" * 32 + "/foreign"
        elif mode == "axis":
            bad["chart_views"][0]["y_max"] = 10
        else:
            bad.pop("chart_views")
            bad.pop("chart_placements")
        res = submit(client, doc, body(doc, bad, marker_chart=mode != "removed"))
        assert res.status_code == (409 if mode == "removed" else 422), res.text
        assert {key: database()[key] for key in ("doc", "rev", "personal-draft")} == {
            key: before[key] for key in ("doc", "rev", "personal-draft")
        }
    updated = copy.deepcopy(original)
    editor = Grid(updated["tables"][0])
    editor.select(1, 3)
    editor.write("1500", kind="number")
    updated["tables"][0] = editor.table
    updated["chart_placements"][0]["section"] = 2
    moved = submit(client, doc, body(doc, updated, section=2))
    assert moved.status_code == 201, moved.text
    doc = moved.json()
    latest = view(client, doc).json()["spreadsheet"]
    assert observation(latest, latest["chart_views"][0])["items"][0]["values"] == [4000]
    assert observation(original, original["chart_views"][0])["items"][0]["values"] == [3500]
    removed = copy.deepcopy(latest)
    removed.pop("chart_views")
    removed.pop("chart_placements")
    removed["removed_charts"] = [chart_id]
    accepted = submit(client, doc, body(doc, removed, marker_chart=False))
    assert accepted.status_code == 201, accepted.text
    final = view(client, accepted.json()).json()["spreadsheet"]
    assert final["tables"] == latest["tables"]
    assert not final.get("chart_views")


def test_native_publish_blocks_unmanaged_errors_and_draft_kept(table_client, monkeypatch):
    """計算エラーと未計算を新規公開で拒否する一方、同じ下書きと確定版・保存行を保持する。"""
    from packages.model.src.spreadsheet_formula import recalculate

    client = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(client, approval=False)
    valid = managed_workbook(doc["id"])
    published = submit(client, doc, payload(doc, valid))
    assert published.status_code == 201, published.text
    doc = published.json()
    original = view(client, doc).json()["spreadsheet"]
    changed = copy.deepcopy(original)
    sheet = changed["tables"][0]["sheets"][0]
    sheet["cells"][2]["formula"] = "=1/0"
    changed["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    route = f"/api/documents/{doc['id']}/personal-draft"
    text = "## 明細\n" + payload(doc, changed)["sections"][0]["text"]
    saved = client.put(
        route,
        json={
            "title": "エラーを修正中",
            "text": text,
            "expected": doc["sequence"],
            "generation": 0,
            "spreadsheet": changed,
        },
    )
    assert saved.status_code == 200, saved.text
    draft = saved.json()
    before = database()
    failed = submit(client, doc, payload(doc, changed))
    assert failed.status_code == 422, failed.text
    assert "#DIV/0!" in failed.json()["detail"] and "B2" in failed.json()["detail"]
    assert database() == before
    assert client.get(route).json()["draft"] == draft
    assert view(client, doc).json()["spreadsheet"] == original
    # 未管理・誤った旧式は新規文書にも書込めないが、型定義の旧形式は読取互換を保つ。
    other = create(client, approval=False)
    invalid = workbook(other["id"], amount=999)
    failure = submit(client, other, payload(other, invalid))
    assert failure.status_code == 422
    assert "未検証の数式" in failure.json()["detail"]


def test_native_review_same_amount_approval_rejection_and_archive(table_client, monkeypatch):
    """同額の式変更、差戻し、再承認、固定履歴、現在の権限と読取監査を実HTTPで照合する。"""
    from packages.model.src.spreadsheet_formula import recalculate

    client = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(client, restricted=True)
    first = submit(client, doc, payload(doc, managed_workbook(doc["id"])))
    assert first.status_code == 201, first.text
    doc = approve(client, first.json())
    published_id = doc["published"]
    old = view(client, doc).json()["spreadsheet"]
    login("reader")
    grant = client.post(f"/api/documents/{doc['id']}/access-requests").json()
    login("lead")
    assert (
        client.post(
            f"/api/access-requests/{grant['id']}/votes", json={"expected": grant["generation"], "accept": True}
        ).status_code
        == 200
    )
    login("owner")
    with store.transaction() as db:
        doc = db.get("doc", doc["id"])
    changed = copy.deepcopy(old)
    sheet = changed["tables"][0]["sheets"][0]
    sheet["cells"][2]["formula"] = "=A2*500+A2*500"
    sheet["cells"].append(
        {
            "row": "r2",
            "column": "c3",
            "input": {"kind": "blank", "value": None},
            "formula": "=NOW()",
            "result": {"kind": "datetime", "value": "2001-01-01T09:00:00"},
        }
    )
    sheet.update(calculation_at="2001-01-01T00:00:00Z", calculation_zone="Asia/Tokyo")
    changed["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    next_ = submit(client, doc, payload(doc, changed))
    assert next_.status_code == 201, next_.text
    pending = next_.json()
    login("lead")
    diff = view(client, pending, True).json()["publication_comparison"]["spreadsheet_changes"]
    same = next(c for c in diff if c["kind"] == "セル" and c["target"].endswith("B2"))
    assert same["before"]["formula"] == "=A2*1000" and same["after"]["formula"] == "=A2*500+A2*500"
    assert same["before"]["result"] == same["after"]["result"] == {"kind": "number", "value": 2000}
    assert any(c["kind"] == "計算時点" for c in diff)
    login("reader")
    assert view(client, pending).json()["spreadsheet"] == old
    path = f"/api/documents/{doc['id']}/versions/"
    assert client.get(path + published_id).status_code == 403
    login("lead")
    assert client.get(path + pending["draft"]).status_code == 404
    # 承認中の再編集と取下げで公開版を変えない。
    login("owner")
    replaced = submit(client, pending, payload(pending, changed))
    assert replaced.status_code == 201, replaced.text
    replaced_doc = replaced.json()
    login("lead")
    stale = client.post(
        f"/api/documents/{doc['id']}/votes",
        json={"revision": pending["draft"], "expected": pending["sequence"], "accept": True},
    )
    assert stale.status_code == 409
    login("owner")
    withdrawal = client.post(f"/api/documents/{doc['id']}/withdrawal", json={"expected": replaced_doc["sequence"]})
    assert withdrawal.status_code == 200, withdrawal.text
    withdrawn = withdrawal.json()
    login("reader")
    assert view(client, withdrawn).json()["spreadsheet"] == old
    login("owner")
    resubmitted = submit(client, withdrawn, payload(withdrawn, changed))
    assert resubmitted.status_code == 201, resubmitted.text
    pending = resubmitted.json()
    login("lead")
    denied = client.post(
        f"/api/documents/{doc['id']}/votes",
        json={
            "revision": pending["draft"],
            "expected": pending["sequence"],
            "accept": False,
            "reason": "変更を確認",
        },
    )
    assert denied.status_code == 200, denied.text
    rejected = denied.json()
    login("reader")
    assert view(client, rejected).json()["spreadsheet"] == old
    login("owner")
    again = submit(client, rejected, payload(rejected, changed))
    assert again.status_code == 201, again.text
    approved = approve(client, again.json())
    current = view(client, approved).json()["spreadsheet"]
    assert current == Workbook.model_validate(changed).model_dump()
    archive = client.get(path + published_id)
    assert archive.status_code == 200
    assert archive.json()["spreadsheet"] == old
    assert archive.json()["id"] == published_id
    assert any(
        a["kind"] == "公開履歴閲覧" and a["revision"] == published_id and a["actor"] == "owner"
        for a in database()["audit"]
    )
    login("reader")
    assert view(client, approved).json()["spreadsheet"] == current
    assert client.get(f"/api/documents/{doc['id']}", params={"revision": published_id}).status_code == 404
    login("editor")
    assert client.get(path + published_id).status_code == 200
    login("owner")
    group = next(g for g in client.get("/api/groups").json() if g["id"] == doc["project"])
    removed = client.put(
        f"/api/groups/{group['id']}",
        json={
            "kind": group["kind"],
            "name": group["name"],
            "leaders": group["leaders"],
            "members": [],
            "expected": group["generation"],
        },
    )
    assert removed.status_code == 200, removed.text
    login("editor")
    assert client.get(path + published_id).status_code == 403


def test_native_legacy_publication_read_is_not_recomputed(table_client, monkeypatch, tmp_path):
    """配備済み旧版をそのまま読み、旧式の虚偽結果を新規公開として再利用しない。"""
    from packages.backend.src.spreadsheet import digest

    client = table_client
    doc = create(client, approval=False)
    published = submit(client, doc, payload(doc))
    assert published.status_code == 201
    doc = published.json()
    revision = doc["published"]
    legacy = Workbook.model_validate(workbook(doc["id"], amount=999)).model_dump()
    path = tmp_path / "objects" / revision
    body = json.loads(path.read_bytes())
    body["spreadsheet"] = legacy
    path.write_text(json.dumps(body, ensure_ascii=False))
    with store.transaction() as db:
        rev = db.get("rev", revision)
        rev["spreadsheet_digest"] = digest(legacy)
        db.put("rev", rev)
    before = path.read_bytes()
    snapshot = view(client, doc)
    assert snapshot.status_code == 200, snapshot.text
    assert snapshot.json()["spreadsheet"] == legacy
    assert client.get(f"/api/documents/{doc['id']}/versions/{revision}").json()["spreadsheet"] == legacy
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    failure = submit(client, doc, payload(doc, legacy))
    assert failure.status_code == 422
    assert path.read_bytes() == before


def test_native_derivation_digest_fixed_and_tamper_rejected(table_client, monkeypatch, tmp_path):
    """新規公開の派生方式・結果指紋を固定し、改変や未知計算方式と旧版互換を区別する。"""
    from packages.backend.src import native_review

    client = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(client, approval=False)
    published = submit(client, doc, payload(doc, managed_workbook(doc["id"])))
    assert published.status_code == 201, published.text
    doc = published.json()
    revision = doc["published"]
    target = tmp_path / "objects" / revision
    original = target.read_bytes()
    body = json.loads(original)
    native = body["spreadsheet"]
    receipt = native_review.derivation_receipt(native)
    assert body["native_derivation"] == receipt
    with store.transaction() as db:
        row = db.get("rev", revision)
        assert row["native_derivation"] == receipt
    assert view(client, doc).json()["spreadsheet"] == native
    with monkeypatch.context() as other:
        other.setitem(native_review.DERIVATIONS, 1, lambda _: "f" * 64)
        assert view(client, doc).status_code == 409
        assert client.get(f"/api/documents/{doc['id']}/versions/{revision}").status_code == 409
    for marker in ({"version": True, "digest": receipt["digest"]}, {"version": 1, "digest": "a" * 64}, None):
        modified = copy.deepcopy(body)
        if marker is None:
            modified.pop("native_derivation")
        else:
            modified["native_derivation"] = marker
        target.write_text(json.dumps(modified, ensure_ascii=False))
        assert view(client, doc).status_code == 409
    unknown = {"version": 2, "digest": receipt["digest"]}
    target.write_text(json.dumps(body | {"native_derivation": unknown}, ensure_ascii=False))
    with store.transaction() as db:
        altered = db.get("rev", revision)
        altered["native_derivation"] = unknown
        db.put("rev", altered)
    assert view(client, doc).status_code == 409
    target.write_bytes(original)
    with store.transaction() as db:
        restored = db.get("rev", revision)
        restored["native_derivation"] = row["native_derivation"]
        db.put("rev", restored)
    updated = submit(client, doc, payload(doc, managed_workbook(doc["id"], 3000)))
    assert updated.status_code == 201, updated.text
    next_id = updated.json()["published"]
    next_body = json.loads((tmp_path / "objects" / next_id).read_bytes())
    assert next_body["native_derivation"] != receipt
    assert target.read_bytes() == original
    assert client.get(f"/api/documents/{doc['id']}/versions/{revision}").json()["spreadsheet"] == native

    approval = create(client, approval=True)
    proposed = submit(client, approval, payload(approval, managed_workbook(approval["id"])))
    assert proposed.status_code == 201
    pending = proposed.json()
    staged = tmp_path / "objects" / pending["draft"]
    safe_bytes = staged.read_bytes()
    safe_body = json.loads(safe_bytes)
    modified = safe_body | {"native_derivation": {"version": 1, "digest": "a" * 64}}
    staged.write_text(json.dumps(modified, ensure_ascii=False))
    login("lead")
    before_vote = database()
    refused = client.post(
        f"/api/documents/{approval['id']}/votes",
        json={"revision": pending["draft"], "expected": pending["sequence"], "accept": True},
    )
    assert refused.status_code == 409
    assert database() == before_vote
    staged.write_bytes(safe_bytes)
    approved = approve(client, pending)
    assert approved["published"] == pending["draft"]
