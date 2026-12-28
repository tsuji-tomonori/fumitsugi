"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""

import copy
import json

import pytest
from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.backend.src.spreadsheet import Workbook
from packages.database.src import store
from packages.database.src.objects import Objects as RevisionObjects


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
            original_save = RevisionObjects.save

            def interrupted(objects, revision, data):
                original_save(objects, revision, data)
                raise TimeoutError("synthetic object interruption")

            m.setattr(RevisionObjects, "save", interrupted)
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


def test_native_spreadsheet_production_flag_denied(table_client, monkeypatch, tmp_path):
    """共同床G6配布資材のないflag・異なる実行を拒み、隔離実HTTPで許可済み資材と旧クライアントの省略拒否を照合する。"""
    client = table_client
    doc = create(client, approval=False)
    native = managed_workbook(doc["id"])
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    from packages.backend.src.spreadsheet import native_enabled

    with monkeypatch.context() as environment:
        production = {
            "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
            "FUMITSUGI_NATIVE_SPREADSHEET_FORMAT": "2",
            "FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN": "17",
            "FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN": "18",
            "FUMITSUGI_SOURCE_SHA": "a" * 40,
            "FUMITSUGI_SHARED_READER_SHA256": "1" * 64,
            "DSQL_HOST": "synthetic.invalid",
            "BODY_BUCKET": "synthetic-should-not-contact",
        }
        for key, value in production.items():
            environment.setenv(key, value)
        assert not native_enabled()
        environment.delenv("WIKI_DB")
        environment.delenv("WIKI_OBJECTS")
        # 環境値だけでは真正な配布資材を確認できない。
        assert not native_enabled()
        for key, value in production.items():
            environment.delenv(key)
            assert not native_enabled()
            environment.setenv(key, value)
        for key, invalid in (
            ("FUMITSUGI_NATIVE_SPREADSHEETS", "0"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FORMAT", "1"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "0"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "17"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "18.0"),
            ("FUMITSUGI_SOURCE_SHA", "x" * 40),
            ("FUMITSUGI_SHARED_READER_SHA256", "a" * 63),
        ):
            environment.setenv(key, invalid)
            assert not native_enabled()
            environment.setenv(key, production[key])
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

    # 同じHTTP入口とSQLiteの実トランザクションを利用し、外部ストレージのみ合成に置く。
    # DSQL/S3の識別子は無効な合成名。環境からの裸flagだけでは許可しない。
    import os
    import sqlite3
    from pathlib import Path

    import boto3

    from packages.backend.src import authentication
    from packages.backend.src import native_activation as activation
    from tests.test_native_spreadsheet_floor import activation_fixture

    db_path, objects_path = os.environ["WIKI_DB"], Path(os.environ["WIKI_OBJECTS"])
    with monkeypatch.context() as fixture:
        root = tmp_path / "deployment"
        _, _, asset, environ, _, _ = activation_fixture(root, fixture, graph_active=True)
        (root / activation.MANIFEST).write_text(json.dumps(asset), encoding="utf-8")

        def connect(admin=False):
            conn = sqlite3.connect(db_path, timeout=5, check_same_thread=False)
            conn.execute(store.SCHEMA)
            return conn

        class SyntheticObjects:
            def save(self, revision, data):
                with (objects_path / revision).open("xb") as target:
                    target.write(json.dumps(data, ensure_ascii=False).encode())

            def read(self, revision):
                return json.loads((objects_path / revision).read_bytes())

        def no_aws(*args, **kwargs):
            raise AssertionError("合成試験でAWSにアクセスしてはいけません。")

        fixture.setattr(store, "connect", connect)
        fixture.setattr(authentication, "Objects", SyntheticObjects)
        fixture.setattr(boto3, "client", no_aws)
        fixture.setattr(activation, "ASSET_ROOT", root)
        activation.immutable_activation.cache_clear()
        for key in ("WIKI_DB", "WIKI_OBJECTS"):
            fixture.delenv(key)
        for key, value in environ.items():
            fixture.setenv(key, value)
        login("owner")
        assert client.get("/api/me").json()["native_spreadsheets"] is True
        for invalid in ("0", "13", "12", "11.0"):
            fixture.setenv("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", invalid)
            assert "native_spreadsheets" not in client.get("/api/me").json()
        fixture.delenv("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN")
        assert "native_spreadsheets" not in client.get("/api/me").json()
        fixture.setenv("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "11")
        assert client.get("/api/me").json()["native_spreadsheets"] is True
        saved = submit(client, doc, payload(doc, native) | {"expected": latest["sequence"]})
        assert saved.status_code == 201, saved.text
        candidate = saved.json()
        stable = database()
        originals = {file.name: file.read_bytes() for file in objects_path.iterdir() if file.is_file()}
        # 旧client省略と改竄したrelease runは原本の行・バイトを変えない。
        assert submit(client, doc, payload(doc) | {"expected": candidate["sequence"]}).status_code == 409
        fixture.setenv("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "14")
        assert "native_spreadsheets" not in client.get("/api/me").json()
        assert submit(client, doc, payload(doc, native) | {"expected": candidate["sequence"]}).status_code == 409
        assert database() == stable
        assert {file.name: file.read_bytes() for file in objects_path.iterdir() if file.is_file()} == originals
        fixture.setenv("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "13")
        assert client.get("/api/me").json()["native_spreadsheets"] is True
        assert view(client, doc).json()["spreadsheet"] == Workbook.model_validate(native).model_dump()
        after_read = database()
        assert {kind: rows for kind, rows in after_read.items() if kind != "audit"} == {
            kind: rows for kind, rows in stable.items() if kind != "audit"
        }
        assert all(row in after_read["audit"] for row in stable["audit"])
        login("outsider")
        assert submit(client, doc, payload(doc, native) | {"expected": candidate["sequence"]}).status_code == 403
        assert database() == after_read
        assert {file.name: file.read_bytes() for file in objects_path.iterdir() if file.is_file()} == originals
        login("owner")
        activation.immutable_activation.cache_clear()


def test_native_managed_formula_authoritative_http(table_client, monkeypatch, tmp_path):
    """同じ式正本で再計算し、虚偽結果・時間切れ・遅延結果・旧形式への降格をHTTPと確定行で拒否する。"""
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
    from packages.model.src import spreadsheet_formula as formula

    objects = tmp_path / "objects"
    old_files = {p.relative_to(objects): p.read_bytes() for p in objects.rglob("*") if p.is_file()}
    old_database = database()
    tick = iter((100.0, 105.0))
    with monkeypatch.context() as m:
        m.setattr(formula, "monotonic", lambda: next(tick, 105.0))
        timed_out = submit(client, doc, payload(doc, valid))
    assert timed_out.status_code == 422 and "計算時間" in timed_out.text
    assert database() == old_database
    assert {p.relative_to(objects): p.read_bytes() for p in objects.rglob("*") if p.is_file()} == old_files
    assert view(client, doc).json()["spreadsheet"] == existing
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
    assert Workbook.model_json_schema()["x-normalized-max-bytes"] == MAX_BYTES == 500_000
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
    # 表示用の省略を保存値やグラフ出力の元データに適用しない。
    long_label = "長い日本語の品質保証部門選択肢分類名前を確認する"
    with_long = copy.deepcopy(latest)
    editor = Grid(with_long["tables"][0])
    editor.select(1, 1)
    editor.write(long_label, kind="text")
    with_long["tables"][0] = editor.table
    graph = with_long["chart_views"][0]
    columns = editor.sheet["columns"]
    graph.update(
        kind="horizontal",
        named=editor.sheet["data_tables"][0]["id"],
        pivot=None,
        category=columns[1]["id"],
        series=[graph["series"][0] | {"field": columns[4]["id"]}],
    )
    long_revision = submit(client, doc, body(doc, with_long, section=2))
    assert long_revision.status_code == 201, long_revision.text
    doc = long_revision.json()
    latest = view(client, doc).json()["spreadsheet"]
    assert latest == Workbook.model_validate(with_long).model_dump()
    actual = observation(latest, latest["chart_views"][0])
    assert actual["items"][0] == {"label": long_label, "x": None, "values": [1500]}
    assert any(
        tag == "text" and attrs.get("aria-label") == long_label and text.endswith("…")
        for tag, attrs, text in actual["geometry"]["shapes"]
    )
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
        other.setitem(native_review.DERIVATIONS, receipt["version"], lambda _: "f" * 64)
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
    unknown = {"version": 999, "digest": receipt["digest"]}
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


@pytest.mark.parametrize("mode", ["publication", "personal"])
def test_native_spreadsheet_two_tab_binding_and_recovery(table_client, monkeypatch, tmp_path, mode):
    """同一版を二つの独立HTTP入口で編集しても本文・二表・参照位置が混ざらず、競合・旧形式・破損時に原本と確定値を保持する。"""
    import asyncio
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier, Lock

    from packages.backend.src.spreadsheet import digest
    from packages.frontend.src.web_app.native_tables import chart_marker, marker
    from tests.test_governance import session111

    client = table_client
    doc = create(client, approval=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-test-origin")
    original = managed_workbook(doc["id"])
    published = submit(client, doc, payload(doc, original))
    assert published.status_code == 201
    doc = published.json()
    key, old_id = doc["id"], doc["published"]
    route = "/api/documents/" + key
    old_obj = (tmp_path / "objects" / old_id).read_bytes()

    def snapshot():
        with store.transaction() as db:
            rows = db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
        return rows, {p.name: p.read_bytes() for p in (tmp_path / "objects").iterdir() if p.is_file()}

    def edition(label, one, two):
        book = managed_workbook(key, amount=one)
        book["tables"][1] = managed_workbook(key, amount=two)["tables"][1]
        for placement in ("placements", "chart_placements"):
            book[placement][1]["section"] = 2
        sections = [
            {
                "heading": "比較する本文",
                "text": label
                + "\n"
                + marker(book["tables"][0]["id"])
                + "\n"
                + chart_marker(book["chart_views"][0]["id"]),
            },
            {
                "heading": "表だけの節",
                "text": marker(book["tables"][1]["id"]) + "\n" + chart_marker(book["chart_views"][1]["id"]),
            },
        ]
        return {"title": label, "expected": doc["sequence"], "sections": sections, "spreadsheet": book}

    def personal(revision, generation, retry):
        return {
            "title": revision["title"],
            "expected": revision["expected"],
            "generation": generation,
            "retry_id": retry,
            "text": "\n".join("## " + item["heading"] + "\n" + item["text"] for item in revision["sections"]),
            "spreadsheet": revision["spreadsheet"],
        }

    edits = [edition("別タブA", 3100, 4200), edition("別タブB", 8100, 9200)]
    target = route + ("/revisions" if mode == "publication" else "/personal-draft")
    verb = "POST" if mode == "publication" else "PUT"
    if mode == "personal":
        start = personal(edition("初期作業", 2100, 2200), 0, "a" * 32)
        first_draft = client.put(target, json=start)
        assert first_draft.status_code == 200
        edits = [personal(edit, 1, ch * 32) for edit, ch in zip(edits, ("b", "c"), strict=True)]
    app.dependency_overrides.pop(principal, None)
    # 両タブは同じ保存済み版/下書き世代を受け取ってから別内容を送る。
    shared_route = route + ("?workspace=true" if mode == "publication" else "/personal-draft")
    left = session111("owner", shared_route)
    right = session111("owner", shared_route)
    assert left[0] == right[0] == 200 and left[1] == right[1]
    before = snapshot()
    barrier, lock = Barrier(2, timeout=10), Lock()
    connected = []
    original_connect = store.connect

    def synchronized(*args, **kwargs):
        with lock:
            connected.append(True)
        barrier.wait()
        return original_connect(*args, **kwargs)

    def send(edit):
        loop = asyncio.new_event_loop()
        try:
            asyncio.set_event_loop(loop)
            return session111("owner", target, method=verb, body=edit)
        finally:
            asyncio.set_event_loop(None)
            loop.close()

    with monkeypatch.context() as patch, ThreadPoolExecutor(max_workers=2) as pool:
        patch.setattr(store, "connect", synchronized)
        jobs = [pool.submit(send, edit) for edit in edits]
        responses = [job.result(timeout=15) for job in jobs]
    assert len(connected) == 2
    accepted_status = 201 if mode == "publication" else 200
    assert sorted(response[0] for response in responses) == [accepted_status, 409], (
        "[native-two-tab-single-commit] 同一世代への二つの表付き保存は片方だけ確定する"
    )
    winner = next(i for i, response in enumerate(responses) if response[0] == accepted_status)
    rejected = 1 - winner
    saved = responses[winner][1]
    canonical = Workbook.model_validate(edits[winner]["spreadsheet"]).model_dump()
    prior_records = {(row[0], row[1]): row for row in before[0]}
    after = snapshot()
    rows = {(row[0], row[1]): row for row in after[0]}
    changed = {ref for ref in prior_records.keys() | rows.keys() if prior_records.get(ref) != rows.get(ref)}
    with store.transaction() as db:
        document = db.get("doc", key)
        if mode == "publication":
            assert document["sequence"] == doc["sequence"] + 1 and document["published"] == saved["published"]
            assert len(db.rows("rev")) == 2
            raw = json.loads(after[1][saved["published"]])
            assert raw["sections"] == edits[winner]["sections"] and raw["spreadsheet"] == canonical
            assert db.get("rev", saved["published"])["spreadsheet_digest"] == digest(canonical)
            assert set(after[1]) - set(before[1]) == {saved["published"]}
            assert {ref[1] for ref in changed if ref[0] == "rev"} == {saved["published"]}
            assert rows[("rev", old_id)] == prior_records[("rev", old_id)]
        else:
            assert document == doc and len(db.rows("rev")) == 1
            record = db.rows("personal-draft")[0]
            assert (
                record["generation"] == 2
                and record["text"] == edits[winner]["text"]
                and record["spreadsheet"] == canonical
            )
            assert record["spreadsheet_digest"] == digest(canonical)
            assert record["title"] == saved["title"] == edits[winner]["title"]
            assert after[1] == before[1]
            assert sorted(ref[0] for ref in changed) == ["doc", "group", "personal-draft", "policy"]
            for ref in changed:
                if ref[0] != "personal-draft":
                    assert rows[ref][2] == prior_records[ref][2] + 1
                    assert rows[ref][3] == prior_records[ref][3]
    assert after[1][old_id] == old_obj
    before_retry = snapshot()
    assert session111("owner", target, method=verb, body=edits[rejected])[0] == 409
    assert snapshot() == before_retry
    if mode == "personal":
        replay = session111("owner", target, method=verb, body=edits[winner])
        assert replay[:2] == (200, saved) and snapshot() == before_retry
        latest = session111("owner", target)
        assert latest[0] == 200 and latest[1]["draft"]["spreadsheet"] == canonical
        assert latest[1]["draft"]["text"] == edits[winner]["text"]
    else:
        live = session111("reader", route)
        assert live[0] == 200 and live[1]["id"] == saved["published"]
        assert live[1]["sections"] == edits[winner]["sections"] and live[1]["spreadsheet"] == canonical
        archived = session111("owner", route + "/versions/" + old_id)
        assert archived[0] == 200 and archived[1]["spreadsheet"] == Workbook.model_validate(original).model_dump()
    # OFFでも新旧版を同じ値で読み、旧クライアントの省略や書き込みを拒否する。
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS")
    public = session111("reader", route)
    assert public[0] == 200 and public[1]["spreadsheet"] == (
        canonical if mode == "publication" else Workbook.model_validate(original).model_dump()
    )
    if mode == "personal":
        retained = session111("owner", target)
        assert retained[0] == 200 and retained[1]["draft"]["spreadsheet"] == canonical
    current = doc["sequence"] + (mode == "publication")
    candidate = edition("切戻し拒否", 5100, 6200) | {"expected": current}
    if mode == "personal":
        candidate = personal(candidate, 2, "d" * 32)
    before_off = snapshot()
    assert session111("owner", target, method=verb, body=candidate)[0] == 409
    omitted = {k: v for k, v in candidate.items() if k != "spreadsheet"}
    if mode == "publication":
        omitted["sections"] = [{"heading": "旧画面", "text": "本文だけ"}]
    else:
        omitted["text"] = "## 旧画面\n本文だけ"
    assert session111("owner", target, method=verb, body=omitted)[0] == 409
    assert snapshot() == before_off
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    if mode == "personal":
        # 明示参照を違う表へ結び付ける旧/偽クライアントは正しい下書きを置換できない。
        valid = personal(edition("参照整合", 5100, 6200), 2, "e" * 32)
        broken = valid | {"text": valid["text"].replace(marker(key + "/one"), marker("f" * 32 + "/foreign"))}
        before_bad = snapshot()
        assert session111("owner", target, method="PUT", body=broken)[0] == 422, (
            "[native-draft-reference-binding] 明示された別文書の表を下書きに保存しない"
        )
        assert snapshot() == before_bad
        invalid_texts = [
            valid["text"].replace(marker(key + "/one"), marker(key + "/two")),
            valid["text"].replace(marker(key + "/two"), ""),
            valid["text"].replace(chart_marker(key + "/chart-two"), chart_marker(key + "/chart-one")),
            valid["text"].replace("## 表だけの節\n", ""),
            "## 全参照を失った旧画面\n本文のみ",
            marker(key + "/one") + "\n" + valid["text"],
        ]
        for value in invalid_texts:
            assert session111("owner", target, method="PUT", body=valid | {"text": value})[0] == 422
            assert snapshot() == before_bad
        # フェンス中の文字列は参照ではない。正常な本文/表/グラフはそのまま再保存できる。
        fenced = valid | {"text": valid["text"] + "\n~~~md\n## 説明用\n" + marker("f" * 32 + "/foreign") + "\n~~~"}
        accepted = session111("owner", target, method="PUT", body=fenced)
        assert accepted[0] == 200 and accepted[1]["generation"] == 3
        assert accepted[1]["text"] == fenced["text"]
        with store.transaction() as db:
            authentic = db.rows("personal-draft")[0]
        with store.transaction(write=True) as db:
            assert db.get("personal-draft", authentic["id"]) == authentic
            db.put("personal-draft", authentic | {"text": broken["text"]})
        damaged = snapshot()
        assert session111("owner", target)[0] == 409, (
            "[native-draft-corrupt-reference] 保存済みの異なる参照を空表として読まない"
        )
        assert (
            session111("owner", target, method="PUT", body=fenced | {"generation": 3, "retry_id": "f" * 32})[0]
            == 409
        )
        assert snapshot() == damaged
        with store.transaction(write=True) as db:
            assert db.get("personal-draft", authentic["id"])["text"] == broken["text"]
            db.put("personal-draft", authentic)
        restored = session111("owner", target)
        assert restored[0] == 200 and restored[1]["draft"] == accepted[1]
    else:
        original_raw = after[1][saved["published"]]
        path = tmp_path / "objects" / saved["published"]
        broken = json.loads(original_raw)
        broken["sections"][0]["text"] = broken["sections"][0]["text"].replace(
            marker(key + "/one"), marker(key + "/two")
        )
        path.write_text(json.dumps(broken, ensure_ascii=False))
        try:
            assert session111("reader", route)[0] == 409
            with store.transaction() as db:
                assert db.get("doc", key)["published"] == saved["published"]
        finally:
            path.write_bytes(original_raw)
        restored = session111("reader", route)
        assert restored[0] == 200 and restored[1]["spreadsheet"] == canonical
    assert (tmp_path / "objects" / old_id).read_bytes() == old_obj


def test_native_markdown_emphasis_http_contract(table_client, monkeypatch, tmp_path):
    """部分強調の明示表示書式だけを保存し、公開版・引用・CSV/XLSXの型と原本を保持し、式や旧UIで誤解釈しない。"""
    import csv
    import io
    import zipfile
    from xml.etree import ElementTree as ET

    from packages.backend.src import native_evidence, worker
    from packages.frontend.src.web_app.native_format import MARKDOWN_EMPHASIS, marked_text_runs
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import candidates, from_markdown, marker
    from packages.model.src import spreadsheet_export as export
    from packages.model.src import spreadsheet_import as intake

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    client = table_client
    doc = create(client, approval=False)
    raw = "前**強調対象252**後"
    source = "|変換|旧文字列|数値|参照式|\n|---|---|---:|---|\n|" + raw + "|" + raw + "|12.5||"
    table = from_markdown(doc["id"], "部分強調契約", candidates(source)[0], [3])
    # A legacy literal is the exact same text without explicit display intent.
    plain = next(c for c in table["sheets"][0]["cells"] if c["row"] == "r2" and c["column"] == "c2")
    plain["style"].pop("number_format")
    grid = Grid(table)
    grid.select(1, 3)
    grid.write("=A2", kind="formula")
    grid.format({"number_format": MARKDOWN_EMPHASIS})
    table = grid.table
    tid, sid = table["id"], table["sheets"][0]["id"]
    book = {
        "format_version": 1,
        "document": doc["id"],
        "tables": [table],
        "placements": [{"section": 1, "table": tid}],
    }
    body = {
        "title": "部分強調の公開版",
        "expected": doc["sequence"],
        "sections": [{"heading": "明細", "text": marker(tid)}],
        "spreadsheet": book,
    }
    response = submit(client, doc, body)
    assert response.status_code == 201, response.text
    current = response.json()
    revision = current["published"]
    saved = view(client, current).json()["spreadsheet"]
    old_bytes = (tmp_path / "objects" / revision).read_bytes()
    sheet = saved["tables"][0]["sheets"][0]
    by_cell = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}
    marked, legacy, numeric, formula = [by_cell["r2", f"c{i}"] for i in range(1, 5)]
    assert marked["input"] == legacy["input"] == {"kind": "text", "value": raw}
    assert marked["style"]["number_format"] == MARKDOWN_EMPHASIS
    assert marked_text_runs(marked) == [("span", "前"), ("strong", "強調対象252"), ("span", "後")]
    assert not marked_text_runs(legacy) and not marked_text_runs(formula) and not marked_text_runs(numeric)
    assert formula["result"] == {"kind": "text", "value": raw}
    assert numeric["input"] == {"kind": "number", "value": 12.5}
    # Actual same-version index/query and explicit cell location keep the raw evidence string.
    monkeypatch.setattr(worker, "vectors", lambda texts, prefix: [])
    worker.process(revision)
    expected = next(q for q in native_evidence.projections(saved) if q["native"].get("range") == "A2")
    assert expected["text"].endswith("A2: " + raw)
    # HTTP omits null optional locator fields but all real coordinates remain exact.
    locator = {key: value for key, value in expected["native"].items() if value is not None}
    login("reader")
    found = client.post("/api/search", json={"query": "A2 強調対象252"})
    assert found.status_code == 200, found.text
    hit = next(h for h in found.json() if h.get("native", {}).get("range") == "A2")
    assert hit["revision"] == revision and hit["native"] == locator
    assert raw in json.dumps(hit, ensure_ascii=False)
    answer = client.post("/api/answers", json={"document": doc["id"], "query": "A2 強調対象252"})
    assert answer.status_code == 200, answer.text
    assert any(q["revision"] == revision and q.get("native") == locator for q in answer.json()["citations"]), (
        answer.text
    )
    # Export the displayed version: CSV/XLSX keep typed raw values; print has only explicit text emphasis.
    prior = copy.deepcopy(saved)
    projected = export.projection(saved, tid, sid, "A1:D2", preserve_formulas=False)
    assert "Excel・CSVではMarkdown強調の表示を再現せず" in " ".join(projected["issues"])
    assert marked_text_runs(projected["cells"][1, 0]) == marked_text_runs(marked)
    assert not marked_text_runs(projected["cells"][1, 1])
    assert not marked_text_runs(projected["cells"][1, 3])
    assert projected["cells"][1, 3]["input"] == {"kind": "text", "value": raw}
    assert export.text_at(projected, 1, 0) == raw
    pages = export.print_pages(projected, "A4", "portrait", 10, True, [], False)
    assert any(1 in rows for rows in pages["pages"])
    for encoding, delimiter in (("utf-8-sig", ","), ("cp932", ";")):
        records = list(
            csv.reader(
                io.StringIO(export.csv_bytes(projected, encoding, delimiter).decode(encoding)), delimiter=delimiter
            )
        )
        assert records[1] == [raw, raw, "12.5", raw]
    xlsx = export.xlsx_bytes(projected)
    with zipfile.ZipFile(io.BytesIO(xlsx)) as archive:
        ns = "{" + export.NS + "}"
        xml = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        cells = {cell.get("r"): cell for cell in xml.iter(ns + "c")}
        for cell in ("A2", "B2", "D2"):
            assert cells[cell].get("t") == "inlineStr" and cells[cell].find(ns + "f") is None
            assert "".join(t.text or "" for t in cells[cell].iter(ns + "t")) == raw
        assert MARKDOWN_EMPHASIS.encode() not in archive.read("xl/styles.xml")
    imported = intake.Xlsx(xlsx).preview(sheet["name"], "A1:D2")
    converted = intake.accepted(imported, True)
    reread = {(c["row"], c["column"]): c for c in converted["cells"]}
    assert [reread["r2", f"c{i}"]["input"]["value"] for i in range(1, 5)] == [raw, raw, 12.5, raw]
    assert not any(marked_text_runs(cell) for cell in converted["cells"])
    assert saved == prior
    # OFF fallback may read raw stored intent, but cannot write an upgraded workbook.
    login("owner")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "0")
    assert view(client, current).json()["spreadsheet"] == saved
    records = database()
    denied = submit(client, current, body | {"expected": current["sequence"], "spreadsheet": saved})
    assert denied.status_code == 409, denied.text
    assert {k: database()[k] for k in ("doc", "rev")} == {k: records[k] for k in ("doc", "rev")}
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    revised = copy.deepcopy(saved)
    revised_mark = next(
        c for c in revised["tables"][0]["sheets"][0]["cells"] if c["row"] == "r2" and c["column"] == "c1"
    )
    revised_mark["style"]["number_format"] = "text"
    next_version = submit(client, current, body | {"expected": current["sequence"], "spreadsheet": revised})
    assert next_version.status_code == 201, next_version.text
    new = next_version.json()
    worker.process(new["published"])
    login("reader")
    assert client.get("/api/documents/" + doc["id"], params={"revision": revision}).status_code == 404
    updated = client.post("/api/search", json={"query": "A2 強調対象252"})
    assert updated.status_code == 200
    later = next(h for h in updated.json() if h.get("native", {}).get("range") == "A2")
    assert later["revision"] == new["published"] and later["native"] == locator
    assert raw in json.dumps(later, ensure_ascii=False)
    assert (tmp_path / "objects" / revision).read_bytes() == old_bytes


@pytest.mark.parametrize("stage", ["intermediate", "final"])
def test_native_each_approval_checks_fixed_submission(table_client, monkeypatch, tmp_path, record_property, stage):
    """中間と最終の承認票で同じ申請原本・派生証跡を検証し、破損時の票・公開・下書きを確定させない。"""
    from hashlib import sha256

    from tests.test_http_contracts import db_snapshot

    client = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(client, approval=False)
    first = submit(client, doc, payload(doc, managed_workbook(doc["id"], 2000)))
    assert first.status_code == 201
    doc = first.json()
    previous = doc["published"]
    objects = tmp_path / "objects"
    old_bytes = (objects / previous).read_bytes()
    old_book = view(client, doc).json()["spreadsheet"]
    path = f"/api/documents/{doc['id']}"
    settings = client.put(
        path + "/settings",
        json={
            "project": doc["project"],
            "expected": doc["sequence"],
            "steps": ["project_leader", "person/editor"],
            "viewers": [],
        },
    )
    assert settings.status_code == 200, settings.text
    doc = settings.json()
    proposed = managed_workbook(doc["id"], 3000)
    form = payload(doc, proposed)
    save = client.put(
        path + "/personal-draft",
        json={
            "title": "申請前の原本",
            "text": "## 明細\n" + form["sections"][0]["text"],
            "expected": doc["sequence"],
            "generation": 0,
            "spreadsheet": proposed,
        },
    )
    assert save.status_code == 200, save.text
    pending = submit(client, doc, form)
    assert pending.status_code == 201, pending.text
    pending = pending.json()
    revision = pending["draft"]
    target = objects / revision
    original = target.read_bytes()
    body = json.loads(original)
    with store.transaction() as db:
        original_row = db.get("rev", revision)
    assert pending["published"] == previous
    assert original_row["native_derivation"] == body["native_derivation"]
    actor = "lead"
    if stage == "final":
        login(actor)
        first_vote = client.post(
            path + "/votes",
            json={
                "revision": revision,
                "expected": pending["sequence"],
                "accept": True,
            },
        )
        assert first_vote.status_code == 200, first_vote.text
        pending = first_vote.json()
        assert pending["published"] == previous and pending["draft"] == revision
        with store.transaction() as db:
            original_row = db.get("rev", revision)
        assert original_row["votes"] == ["lead"]
        actor = "editor"
    login(actor)
    observed = view(client, pending, workspace=True)
    assert observed.status_code == 200 and observed.json()["spreadsheet"] == body["spreadsheet"]
    assert observed.json()["publication_comparison"]["proposed"] == revision
    assert observed.json()["publication_comparison"]["base"] == previous
    assert {c["kind"] for c in observed.json()["publication_comparison"]["spreadsheet_changes"]} >= {
        "セル",
        "ピボット結果",
        "グラフ系列",
    }

    def snapshot():
        return db_snapshot(), {
            p.name: sha256(p.read_bytes()).hexdigest() for p in objects.iterdir() if p.is_file()
        }

    def set_row(row):
        with store.transaction(True) as db:
            db.get("rev", revision)
            db.put("rev", row)

    receipt = {
        "stage": stage,
        "actor": actor,
        "previous": previous,
        "proposed": revision,
        "body_sha": sha256(original).hexdigest(),
        "rejections": [],
    }
    faults = (
        "missing-markers",
        "changed-body-receipt",
        "unknown-version",
        "legacy-unverified",
        "changed-result",
        "missing-object",
        "missing-workbook-with-reference",
        "wrong-document",
    )
    for fault in faults:
        row, modified = copy.deepcopy(original_row), copy.deepcopy(body)
        if fault == "missing-markers":
            row.pop("spreadsheet_digest")
            row.pop("native_derivation")
        elif fault == "changed-body-receipt":
            modified["native_derivation"]["digest"] = "a" * 64
        elif fault == "unknown-version":
            row["native_derivation"]["version"] = modified["native_derivation"]["version"] = 999
        elif fault == "legacy-unverified":
            del row["native_derivation"]
            del modified["native_derivation"]
        elif fault == "changed-result":
            modified["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] = 0
        elif fault == "missing-workbook-with-reference":
            row.pop("spreadsheet_digest")
            row.pop("native_derivation")
            modified.pop("spreadsheet")
            modified.pop("native_derivation")
        elif fault == "wrong-document":
            row["document"] = "0" * 32
        if fault == "missing-object":
            target.unlink()
        else:
            target.write_text(json.dumps(modified, ensure_ascii=False))
        set_row(row)
        before = snapshot()
        rejected = client.post(
            path + "/votes",
            json={
                "revision": revision,
                "expected": pending["sequence"],
                "accept": True,
                "reason": "同一版の確認",
            },
        )
        assert rejected.status_code == 409, (stage, fault, rejected.status_code, rejected.text)
        assert rejected.json()["detail"]
        assert snapshot() == before
        assert (objects / previous).read_bytes() == old_bytes
        receipt["rejections"].append({"case": fault, "status": rejected.status_code, "body_unchanged": True})
        # 隔離fixtureの故障注入を戻すだけ。製品処理は原本を復元・再計算しない。
        target.write_bytes(original)
        set_row(original_row)
    vote = client.post(
        path + "/votes",
        json={
            "revision": revision,
            "expected": pending["sequence"],
            "accept": True,
            "reason": "確認済み",
        },
    )
    assert vote.status_code == 200, vote.text
    pending = vote.json()
    if stage == "intermediate":
        assert pending["draft"] == revision and pending["published"] == previous
        login("editor")
        next_vote = client.post(
            path + "/votes",
            json={
                "revision": revision,
                "expected": pending["sequence"],
                "accept": True,
            },
        )
        assert next_vote.status_code == 200, next_vote.text
        pending = next_vote.json()
    assert pending["published"] == revision and pending["draft"] is None
    login("reader")
    current = view(client, pending)
    assert current.status_code == 200 and current.json()["spreadsheet"] == body["spreadsheet"]
    login("owner")
    archived = client.get(path + "/versions/" + previous)
    assert archived.status_code == 200 and archived.json()["spreadsheet"] == old_book
    assert (objects / previous).read_bytes() == old_bytes and target.read_bytes() == original
    with store.transaction() as db:
        events = list(db.document_audit(doc["id"]))
        assert {(ev["actor"], ev["revision"]) for ev in events if ev["kind"] == "承認"} == {
            ("lead", revision),
            ("editor", revision),
        }
        assert {ev["revision"] for ev in events if ev["kind"] == "公開"} == {previous, revision}
    receipt["published"] = pending["published"]
    receipt["old_body_sha"] = sha256(old_bytes).hexdigest()
    receipt["new_body_sha"] = sha256(target.read_bytes()).hexdigest()
    record_property("approval_fixed284", json.dumps(receipt, ensure_ascii=False, sort_keys=True))


@pytest.mark.parametrize("mode", ["revision", "personal"])
@pytest.mark.parametrize("source", ["published", "pending"])
@pytest.mark.parametrize(
    "fault",
    [
        "missing-markers",
        "missing-workbook-with-reference",
        "wrong-document",
        "changed-derivation",
        "missing-row",
        "missing-object-without-marker",
        "empty-body-without-marker",
    ],
)
def test_native_previous_revision_recovery_boundary(
    table_client, monkeypatch, tmp_path, request, mode, source, fault
):
    """直前版の原本・識別・派生証跡を失ったときは、本文だけの再編集で表を消失させず復旧後にのみ保存できる。"""
    from hashlib import sha256

    client = table_client
    doc = create(client, approval=source == "pending")
    legacy = submit(client, doc, payload(doc))
    assert legacy.status_code == 201
    doc = approve(client, legacy.json()) if source == "pending" else legacy.json()
    old_id = doc["published"]
    old_file = tmp_path / "objects" / old_id
    old_bytes = old_file.read_bytes()
    login("owner")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    initial = managed_workbook(doc["id"])
    result = submit(client, doc, payload(doc, initial))
    assert result.status_code == 201
    doc = result.json()
    active = doc["draft"] if source == "pending" else doc["published"]
    assert active and active != old_id
    key = doc["id"]
    url = "/api/documents/" + key
    objects = tmp_path / "objects"
    file = objects / active
    original_bytes = file.read_bytes()
    original_body = json.loads(original_bytes)
    with store.transaction() as db:
        original_row = db.get("rev", active)

    def snapshot():
        with store.transaction() as db:
            rows = {
                (kind, identifier): (version, data)
                for kind, identifier, version, data in db.sql(
                    "SELECT kind,id,version,payload FROM entries ORDER BY kind,id"
                ).fetchall()
            }
        return rows, {item.name: item.read_bytes() for item in objects.iterdir() if item.is_file()}

    def set_row(row):
        with store.transaction(write=True) as db:
            db.get("rev", active)
            db.put("rev", row)

    damaged, row = copy.deepcopy(original_body), copy.deepcopy(original_row)
    if fault in (
        "missing-markers",
        "missing-workbook-with-reference",
        "missing-object-without-marker",
        "empty-body-without-marker",
    ):
        row.pop("spreadsheet_digest")
        row.pop("native_derivation")
    if fault == "missing-workbook-with-reference":
        damaged.pop("spreadsheet")
        damaged.pop("native_derivation")
    if fault == "empty-body-without-marker":
        damaged = {"sections": []}
    if fault == "wrong-document":
        row["document"] = "f" * 32
    if fault == "changed-derivation":
        damaged["native_derivation"]["digest"] = "f" * 64
    if fault == "missing-object-without-marker":
        file.unlink()
    else:
        file.write_text(json.dumps(damaged, ensure_ascii=False))
    if fault == "missing-row":
        with store.transaction(write=True) as db:
            db.remove("rev", active)
    else:
        set_row(row)

    target = url + ("/revisions" if mode == "revision" else "/personal-draft")
    method = "POST" if mode == "revision" else "PUT"
    if mode == "revision":
        changes = payload(doc) | {"title": "旧画面の誤った修正"}
    else:
        changes = {
            "title": "旧画面の誤った修正",
            "expected": doc["sequence"],
            "generation": 0,
            "retry_id": "a" * 32,
            "text": "## 旧画面\n本文だけ",
        }
    corrected = managed_workbook(key, amount=4500)
    canonical = Workbook.model_validate(corrected).model_dump()
    sections = payload(doc, corrected)["sections"]
    proposed = (
        payload(doc, corrected)
        if mode == "revision"
        else changes
        | {
            "title": "復旧後の編集",
            "text": "\n".join("## " + section["heading"] + "\n" + section["text"] for section in sections),
            "spreadsheet": corrected,
        }
    )
    before = snapshot()
    first_input = (
        changes
        if fault
        in (
            "missing-markers",
            "missing-workbook-with-reference",
            "missing-object-without-marker",
            "empty-body-without-marker",
        )
        else proposed
    )
    failed = client.request(method, target, json=first_input)
    after = snapshot()
    record = {
        "mode": mode,
        "source": source,
        "fault": fault,
        "status": failed.status_code,
        "changed": sorted(
            pair for pair in before[0].keys() | after[0].keys() if before[0].get(pair) != after[0].get(pair)
        ),
        "objects_unchanged": after[1] == before[1],
        "previous_body_sha": sha256(before[1][active]).hexdigest() if active in before[1] else None,
    }
    request.node.user_properties.append(("native_previous_recovery328", json.dumps(record, ensure_ascii=False)))
    assert failed.status_code == 409, record
    assert set(failed.json()) == {"detail"}
    assert "再取得" in failed.json()["detail"]
    assert snapshot() == before
    # 正しい型の表を送っても読めない直前版を置換せず、原本復旧を要求する。
    other = proposed if first_input is changes else changes
    assert client.request(method, target, json=other).status_code == 409 and snapshot() == before
    if fault in ("missing-workbook-with-reference", "empty-body-without-marker"):
        assert view(client, doc, workspace=source == "pending").status_code == 409
        assert snapshot() == before
    assert old_file.read_bytes() == old_bytes
    if source == "pending":
        login("reader")
        assert view(client, doc).json()["id"] == old_id
        login("owner")
    # 合成故障だけを戻す。製品は破損を空表に直したり原本を再作成したりしない。
    file.write_bytes(original_bytes)
    set_row(original_row)
    before_valid = snapshot()
    denied = client.request(method, target, json=changes)
    assert denied.status_code == 409 and snapshot() == before_valid
    if mode == "revision":
        valid = submit(client, doc, payload(doc, corrected))
        assert valid.status_code == 201
        saved = valid.json()
        assert saved["sequence"] == doc["sequence"] + 1
        actual = view(client, saved, workspace=source == "pending").json()
        assert actual["id"] == (saved["draft"] if source == "pending" else saved["published"])
        assert actual["spreadsheet"] == canonical and actual["sections"] == sections
    else:
        body = proposed
        valid = client.put(target, json=body)
        assert valid.status_code == 200
        saved = valid.json()
        assert saved["generation"] == 1 and saved["spreadsheet"] == canonical and saved["text"] == body["text"]
        readback = client.get(target)
        assert readback.status_code == 200 and readback.json()["draft"] == saved
    assert file.read_bytes() == original_bytes and old_file.read_bytes() == old_bytes


@pytest.mark.parametrize("fault", ["missing-sections", "missing-heading"])
def test_native_incomplete_revision_read_boundary(client, checked_response, monkeypatch, tmp_path, request, fault):
    """表や添付の原本だけが残った不完全な版は、本文・作業比較・履歴・添付とも部分返却せず復旧を求める。"""
    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "FUMITSUGI_NATIVE_SPREADSHEETS"):
        monkeypatch.delenv(env, raising=False)
    login("owner")
    doc = create(client, approval=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    initial_book = managed_workbook(doc["id"])
    source = payload(doc, initial_book) | {"attachments": [{"name": "manual.txt", "data": "YWJj"}]}
    published = submit(client, doc, source)
    assert published.status_code == 201
    doc = published.json()
    old_id, key = doc["published"], doc["id"]
    url = "/api/documents/" + key
    configured = client.put(
        url + "/settings",
        json={"project": doc["project"], "expected": doc["sequence"], "steps": ["project_leader"]},
    )
    assert configured.status_code == 200
    pending = submit(client, configured.json(), payload(configured.json(), managed_workbook(key, amount=4500)))
    assert pending.status_code == 201
    assert pending.json()["published"] == old_id and pending.json()["draft"] != old_id
    objects = tmp_path / "objects"
    origin = objects / old_id
    original = origin.read_bytes()

    def snapshot():
        with store.transaction() as db:
            data = db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
        return data, {file.name: file.read_bytes() for file in objects.iterdir() if file.is_file()}

    modified = json.loads(original)
    if fault == "missing-sections":
        modified.pop("sections")
    else:
        modified["sections"][0].pop("heading")
    origin.write_text(json.dumps(modified, ensure_ascii=False))
    expected = {"detail": "版の本文を復元できません。公開版を保持したまま再取得してください。"}
    for name, actor, resource in (
        ("current", "reader", url),
        ("attachment", "reader", url + "/attachments/manual.txt"),
        ("archive", "owner", url + "/versions/" + old_id),
        ("workspace", "owner", url + "?workspace=true"),
    ):
        login(actor)
        before = snapshot()
        with checked_response(name, resource) as response:
            assert response.json() == expected
            assert snapshot() == before
        assert response.status_code == 409
        assert "content-disposition" not in response.headers
        request.node.user_properties.append(
            (
                "native_incomplete_read",
                json.dumps(
                    {
                        "fault": fault,
                        "operation": name,
                        "status": 409,
                        "rows_unchanged": True,
                        "objects_unchanged": True,
                        "attachment_returned": False,
                    },
                    ensure_ascii=False,
                ),
            )
        )
    origin.write_bytes(original)
    login("reader")
    assert client.get(url).json()["id"] == old_id
    assert client.get(url + "/attachments/manual.txt").content == b"abc"
    login("owner")
    assert (
        client.get(url + "/versions/" + old_id).json()["spreadsheet"]
        == Workbook.model_validate(initial_book).model_dump()
    )
    assert client.get(url + "?workspace=true").json()["id"] == pending.json()["draft"]


def test_native_spreadsheet_markdown_line_break_roundtrip(table_client, monkeypatch, tmp_path, request):
    """実保存した表のセル内改行・表示値・縦棒を同じMarkdown列に書き出し、旧版・未変換表・閲覧取消を維持する。"""
    from hashlib import sha256

    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import (
        candidates,
        collect,
        empty_book,
        from_markdown,
        markdown,
        replace_table,
        source_with_markers,
    )

    client = table_client
    doc = create(client, approval=False, restricted=True)
    key = doc["id"]
    url = "/api/documents/" + key
    first = "|項目|識別|金額|\n|:---|---:|---:|\n|入力|001|15|\n|**強調**|=1+2||"
    unchanged = "|別表|値|\n|---|---|\n|日本語|A\\|B|"
    source = "## 明細\n前文\n" + first + "\n\n" + unchanged + "\n後文"
    sections, _ = collect(source, empty_book(key), key)
    created = submit(client, doc, {"title": "二つの表", "expected": doc["sequence"], "sections": sections})
    assert created.status_code == 201
    doc = created.json()
    initial_id = doc["published"]
    objects = tmp_path / "objects"
    initial_bytes = (objects / initial_id).read_bytes()
    assert source_with_markers(view(client, doc).json()["sections"], None) == source

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    first_candidate, preserved_candidate = candidates(source)
    assert first_candidate["raw"] == first and preserved_candidate["raw"] == unchanged
    original = from_markdown(key, "変換する表", first_candidate, [3])
    grid = Grid(original)
    multiline = "甲\r\n乙\r丙\n丁\u2028戊\u2029己|末\\"
    grid.select(1, 0)
    grid.write(multiline, kind="text")
    grid.select(1, 2)
    grid.write("=1+2", kind="formula")
    table = grid.table
    marker_source = replace_table(source, first_candidate, table)
    assert marker_source.count(unchanged) == 1
    sections, book = collect(marker_source, {**empty_book(key), "tables": [table]}, key)
    converted = submit(
        client,
        doc,
        {
            "title": "改行を含む表",
            "expected": doc["sequence"],
            "sections": sections,
            "spreadsheet": book,
        },
    )
    assert converted.status_code == 201, converted.text
    doc = converted.json()
    native_id = doc["published"]
    native_bytes = (objects / native_id).read_bytes()
    rendered = view(client, doc).json()
    persisted = rendered["spreadsheet"]
    assert source_with_markers(rendered["sections"], persisted) == marker_source
    before = copy.deepcopy(persisted)
    exported = markdown(persisted["tables"][0])
    parsed = candidates(exported)
    request.node.user_properties.append(
        (
            "markdown_roundtrip350",
            json.dumps(
                {
                    "source": native_id,
                    "exported_lines": len(exported.splitlines()),
                    "candidate_count": len(parsed),
                    "original_body_sha": sha256(native_bytes).hexdigest(),
                },
                ensure_ascii=False,
            ),
        )
    )
    assert len(parsed) == 1 and len(exported.splitlines()) == 4
    expected = [
        ["項目", "識別", "金額"],
        ["甲 乙 丙 丁 戊 己|末\\", "001", "3"],
        ["**強調**", "=1+2", ""],
    ]
    assert parsed[0]["rows"] == expected and parsed[0]["alignment"] == [":---", "---:", "---:"]
    assert persisted == before and (objects / native_id).read_bytes() == native_bytes

    # The exported projection may be converted to a new table, but never back into an edit of the original.
    with_exported = marker_source + "\n\n" + exported
    old_candidate, new_candidate = candidates(with_exported)
    assert old_candidate["raw"] == unchanged and new_candidate["raw"] == exported
    rebuilt = from_markdown(key, "Markdownから再取得", new_candidate)
    rebuilt_source = replace_table(with_exported, new_candidate, rebuilt)
    sections, combined = collect(rebuilt_source, {**persisted, "tables": [*persisted["tables"], rebuilt]}, key)
    saved = submit(
        client,
        doc,
        {"title": "再取込", "expected": doc["sequence"], "sections": sections, "spreadsheet": combined},
    )
    assert saved.status_code == 201, saved.text
    doc = saved.json()
    assert doc["published"] != native_id
    latest = view(client, doc).json()
    assert source_with_markers(latest["sections"], latest["spreadsheet"]) == rebuilt_source
    assert unchanged in rebuilt_source and latest["spreadsheet"]["tables"][0] == before["tables"][0]
    rebuilt_cells = {
        (item["row"], item["column"]): item for item in latest["spreadsheet"]["tables"][1]["sheets"][0]["cells"]
    }
    assert rebuilt_cells["r2", "c1"]["input"] == {"kind": "text", "value": expected[1][0]}
    assert rebuilt_cells["r2", "c2"]["input"] == {"kind": "text", "value": "001"}
    assert rebuilt_cells["r2", "c3"]["input"] == {"kind": "text", "value": "3"}
    assert not rebuilt_cells["r2", "c3"].get("formula")
    assert rebuilt_cells["r3", "c2"]["input"] == {"kind": "text", "value": "=1+2"}
    assert (objects / initial_id).read_bytes() == initial_bytes
    assert (objects / native_id).read_bytes() == native_bytes
    for revision, wanted in ((initial_id, source), (native_id, marker_source)):
        archived = client.get(url + "/versions/" + revision)
        assert archived.status_code == 200
        value = archived.json()
        assert source_with_markers(value["sections"], value.get("spreadsheet")) == wanted
    login("reader")
    assert view(client, doc).status_code == 404
    grant = client.post(url + "/access-requests")
    assert grant.status_code == 201
    request_id = grant.json()["id"]
    login("lead")
    approved = client.post(
        "/api/access-requests/" + request_id + "/votes",
        json={"expected": grant.json()["generation"], "accept": True},
    )
    assert approved.status_code == 200
    login("reader")
    reader = view(client, doc)
    assert reader.status_code == 200 and reader.json()["spreadsheet"] == latest["spreadsheet"]
    login("lead")
    revoked = client.post(
        "/api/access-requests/" + request_id + "/revocation", json={"expected": approved.json()["generation"]}
    )
    assert revoked.status_code == 200
    login("reader")
    assert view(client, doc).status_code == 404
    assert client.get(url + "/versions/" + native_id).status_code == 403
    assert (objects / native_id).read_bytes() == native_bytes


@pytest.mark.parametrize("mode", ["publication", "personal"])
def test_native_managed_table_explicit_removal(table_client, monkeypatch, tmp_path, request, mode, expected_error):
    """管理表の確認済削除だけを版に残し、他表・旧版・参照中グラフ・再試行・未許可操作を保護する。"""
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import (
        change_chart,
        change_table,
        chart_marker,
        collect,
        marker,
        new_table,
    )
    from tests.test_native_rules import validation, value
    from tests.test_native_sheets import cross_pivot_chart

    client = table_client
    doc = create(client, approval=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    key = doc["id"]
    url = "/api/documents/" + key
    g, _, _, book = cross_pivot_chart(key)
    g.select(7, 3)
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 10)))
    g.write("5", kind="number")
    book["tables"][0] = g.table
    target = g.table["id"]
    graph = book["chart_views"][0]["id"]
    companion = Grid(new_table(key, "保持する表", 2, 2))
    companion.write("保持原文")
    book["tables"].append(companion.table)
    source = (
        "## 明細\n前文\n"
        + marker(target)
        + "\n"
        + chart_marker(graph)
        + "\n## 保持\n保持する本文\n"
        + marker(companion.table["id"])
    )
    sections, book = collect(source, book, key)
    first = submit(
        client,
        doc,
        {"title": "管理表付き", "expected": doc["sequence"], "sections": sections, "spreadsheet": book},
    )
    assert first.status_code == 201, first.text
    doc = first.json()
    old_id = doc["published"]
    persisted = view(client, doc).json()["spreadsheet"]
    # No field is added to old canonical bytes/digests on a round trip.
    assert "removed_tables" not in persisted
    assert Workbook.model_validate(persisted | {"removed_tables": []}).model_dump() == persisted
    companion_id = companion.table["id"]
    companion_before = next(table for table in persisted["tables"] if table["id"] == companion_id)
    objects = tmp_path / "objects"
    old_bytes = (objects / old_id).read_bytes()

    def snapshot():
        with store.transaction() as db:
            rows = db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
        return rows, {item.name: item.read_bytes() for item in objects.iterdir() if item.is_file()}

    # Remove the dependent graph through its existing explicit operation; then explicitly delete the table.
    text, chart_free = change_chart(source, persisted, graph, "delete")
    removed_source, removed_book = change_table(text, chart_free, target, "delete")
    sections, removed_book = collect(removed_source, removed_book, key)
    request_url = url + ("/revisions" if mode == "publication" else "/personal-draft")
    method = "POST" if mode == "publication" else "PUT"
    if mode == "publication":
        payload_ = {
            "title": "管理表削除",
            "expected": doc["sequence"],
            "sections": sections,
            "spreadsheet": removed_book,
        }
    else:
        payload_ = {
            "title": "管理表削除",
            "expected": doc["sequence"],
            "text": removed_source,
            "generation": 0,
            "retry_id": "a" * 32,
            "spreadsheet": removed_book,
        }
    # Omitting the explicit deletion record, targeting another document, retaining a
    # reference to the deleted table, and passing an already-deleted ID are not valid.
    before = snapshot()
    omitted = {name: val for name, val in removed_book.items() if name != "removed_tables"}
    foreign = removed_book | {"removed_tables": ["f" * 32 + "/foreign"]}
    duplicate = removed_book | {"removed_tables": [target, target]}
    surviving = removed_book | {"removed_tables": [target, companion_id]}
    over_limit = removed_book | {"removed_tables": [key + "/" + str(i) for i in range(101)]}
    dangling_text = source.replace(marker(target), "")
    dangling_sections, dangling = collect(
        dangling_text,
        {**persisted, "tables": [companion_before], "removed_tables": [target]},
        key,
    )
    dangling_payload = (
        payload_
        | {"spreadsheet": dangling}
        | ({"sections": dangling_sections} if mode == "publication" else {"text": dangling_text})
    )
    rejected = [
        (payload_ | {"spreadsheet": omitted}, 409),
        (payload_ | {"spreadsheet": foreign}, 422),
        (payload_ | {"spreadsheet": duplicate}, 422),
        (payload_ | {"spreadsheet": surviving}, 422),
        (payload_ | {"spreadsheet": over_limit}, 422),
        (dangling_payload, 422),
    ]
    for invalid, status in rejected:
        response = client.request(method, request_url, json=invalid)
        assert response.status_code == status, response.text
        assert snapshot() == before

    login("reader")
    assert client.request(method, request_url, json=payload_).status_code == 403
    assert snapshot() == before
    login("owner")
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS", raising=False)
    assert client.request(method, request_url, json=payload_).status_code == 409
    assert snapshot() == before
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    accepted = client.request(method, request_url, json=payload_)
    after = snapshot()
    request.node.user_properties.append(
        (
            "managed_removal352",
            json.dumps(
                {
                    "mode": mode,
                    "status": accepted.status_code,
                    "changed": after[0] != before[0],
                    "objects_changed": after[1] != before[1],
                }
            ),
        )
    )
    assert accepted.status_code == (201 if mode == "publication" else 200), accepted.text
    assert removed_book["removed_tables"] == [target]
    assert removed_book["removed_charts"] == [graph]
    assert removed_book["tables"] == [companion_before]
    assert marker(target) not in removed_source and chart_marker(graph) not in removed_source
    assert source.count(marker(target)) == source.count(chart_marker(graph)) == 1
    assert (objects / old_id).read_bytes() == old_bytes
    if mode == "publication":
        saved = accepted.json()
        assert saved["sequence"] == doc["sequence"] + 1
        latest = view(client, saved).json()["spreadsheet"]
        assert latest == Workbook.model_validate(removed_book).model_dump()
        assert client.get(url + "/versions/" + old_id).json()["spreadsheet"] == persisted
    else:
        saved = accepted.json()
        assert saved["generation"] == 1
        latest = client.get(request_url).json()["draft"]["spreadsheet"]
        assert latest == Workbook.model_validate(removed_book).model_dump()
        assert view(client, doc).json()["spreadsheet"] == persisted
        retry = snapshot()
        assert client.put(request_url, json=payload_).json() == saved
        assert snapshot() == retry
    # A later save cannot reuse the removed ID or roll back its deletion record.
    after = snapshot()
    if mode == "publication":
        assert client.post(request_url, json=payload_).status_code == 409
        later = payload_ | {"expected": saved["sequence"]}
        original_payload = later | {"sections": collect(source, persisted, key)[0]}
    else:
        changed = payload_ | {"text": removed_source + "\n別入力"}
        assert client.put(request_url, json=changed).status_code == 409
        later = payload_ | {"generation": 1, "retry_id": "b" * 32}
        original_payload = later | {"text": source}
    assert snapshot() == after
    no_history = {name: val for name, val in removed_book.items() if name != "removed_tables"}
    assert client.request(method, request_url, json=later | {"spreadsheet": no_history}).status_code == 409
    resurrected = persisted | {"removed_tables": [target], "removed_charts": []}
    assert (
        client.request(method, request_url, json=original_payload | {"spreadsheet": resurrected}).status_code
        == 422
    )
    assert (
        client.request(method, request_url, json=original_payload | {"spreadsheet": persisted}).status_code == 409
    )
    assert snapshot() == after
    # UI deletion of a still referenced table fails before changing the editor state.
    baseline = copy.deepcopy(persisted)
    with expected_error(ValueError, match="グラフ"):
        change_table(source, persisted, target, "delete")
    assert persisted == baseline

    # Old clients can still remove an unmanaged table without a new marker.
    # The already established managed deletion marker remains mandatory.
    legacy_removed = removed_book | {"tables": [], "placements": []}
    later_source = removed_source.replace(marker(companion_id), "")
    legacy_sections, legacy_removed = collect(later_source, legacy_removed, key)
    legacy_payload = (
        later
        | {"spreadsheet": legacy_removed}
        | ({"sections": legacy_sections} if mode == "publication" else {"text": later_source})
    )
    legacy = client.request(method, request_url, json=legacy_payload)
    assert legacy.status_code == (201 if mode == "publication" else 200), legacy.text
    if mode == "publication":
        final = view(client, legacy.json()).json()["spreadsheet"]
    else:
        final = client.get(request_url).json()["draft"]["spreadsheet"]
    assert final["tables"] == [] and final["removed_tables"] == [target]
    assert (objects / old_id).read_bytes() == old_bytes
