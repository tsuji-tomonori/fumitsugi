"""機能別実測の合成証跡契約。API・DBは隔離し、実配備やG6に接続しない。"""

import base64
from copy import deepcopy
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.infra.approval_graph_floor import reader_contract
from packages.tools.ci import feature_receipt as proof
from tests.test_native_spreadsheets import managed_workbook, payload

ROLES = dict(zip(proof.ROLES, ("owner", "review-a", "review-b", "reader"), strict=True))
ORIGIN = "http://127.0.0.1:18083"
MARKER = "FT-" + "8" * 32


def http(client, role, method, path, body=None, *, status=200, id_=None):
    app.dependency_overrides[principal] = lambda: (ROLES[role], False, False)
    response = client.request(method, "/api/" + path, json=body)
    assert response.status_code == status, (method, path, response.status_code, response.text)
    assert not response.history and response.request.method == method
    assert response.request.url.path == "/api/" + path and str(response.request.url).startswith(ORIGIN + "/")
    if id_ is None:
        return response.status_code, response.json()
    identity = client.get("/api/me")
    assert identity.status_code == 200
    parts = response.request.url.path.split("/")
    domain = {"documents": "document", "access-requests": "access"}[parts[2]]
    target = id_(domain, parts[3])
    parts[3] = "{" + domain + "}"
    if len(parts) == 6 and parts[4] == "versions":
        parts[5] = "{revision}"
    return {
        "status": response.status_code,
        "actor": id_("actor", identity.json()["subject"]),
        "target": target,
        "method": response.request.method,
        "route": "/".join(parts),
    }, response.json()


def group_doc(client, name, settings=None):
    _, group = http(
        client,
        "owner",
        "POST",
        "groups",
        {
            "kind": "プロジェクト",
            "name": MARKER + "-" + name,
            "leaders": [ROLES["owner"], ROLES["approver_a"], ROLES["approver_b"]],
        },
        status=201,
    )
    _, doc = http(client, "owner", "POST", "documents", {"project": group["id"], **(settings or {})}, status=201)
    return "documents/" + doc["id"], doc, group["id"]


def observe_graph(client, id_):
    path, doc, group = group_doc(client, "graph")
    _, first = http(
        client,
        "owner",
        "POST",
        path + "/revisions",
        {
            "title": MARKER,
            "sections": [{"heading": "旧版", "text": "合成の旧版本文"}],
            "expected": doc["sequence"],
        },
        status=201,
    )
    old = first["published"]
    stages = [
        {"id": "a", "assignee": "person/" + ROLES["approver_a"]},
        {"id": "b", "assignee": "person/" + ROLES["approver_b"]},
    ]
    _, configured = http(
        client,
        "owner",
        "PUT",
        path + "/settings",
        {
            "project": group,
            "expected": first["sequence"],
            "steps": stages,
            "access_steps": stages,
            "request_access": True,
        },
    )
    statuses = {}

    def record(*args, **kwargs):
        return http(*args, **kwargs, id_=id_)

    statuses["publication_submit"], pending = record(
        client,
        "owner",
        "POST",
        path + "/revisions",
        {
            "title": MARKER,
            "sections": [{"heading": "新版", "text": "合成の新版本文"}],
            "expected": configured["sequence"],
        },
        status=201,
    )
    new = pending["draft"]
    assert old and new and old != new
    _, visible_pending = http(client, "owner", "GET", path)

    def vote(role, stage, expected, status=200):
        return record(
            client,
            role,
            "POST",
            path + "/votes",
            {
                "revision": new,
                "expected": expected,
                "accept": True,
                "stage_id": doc["id"] + "/" + stage,
            },
            status=status,
        )

    statuses["publication_a"], one = vote("approver_a", "a", pending["sequence"])
    _, visible_first = http(client, "owner", "GET", path)
    statuses["publication_duplicate"], _ = vote("approver_a", "a", one["sequence"], 409)
    statuses["publication_b"], two = vote("approver_b", "b", one["sequence"])
    assert two["published"] == new
    _, final = http(client, "owner", "GET", path)
    statuses["reader_before"], _ = record(client, "reader", "GET", path, status=404)
    statuses["access_submit"], access = record(client, "reader", "POST", path + "/access-requests", {}, status=201)
    access_path = "access-requests/" + access["id"]

    def reader_vote(role, stage, generation):
        return record(
            client,
            role,
            "POST",
            access_path + "/votes",
            {
                "expected": generation,
                "accept": True,
                "stage_id": doc["id"] + "/" + stage,
            },
        )

    statuses["access_a"], one = reader_vote("approver_a", "a", access["generation"])
    statuses["reader_half"], _ = record(client, "reader", "GET", path, status=404)
    statuses["access_b"], two = reader_vote("approver_b", "b", one["generation"])
    assert two["status"] == "承認済み"
    statuses["reader_after"], read = record(client, "reader", "GET", path)
    statuses["revocation"], revoked = record(
        client,
        "owner",
        "POST",
        access_path + "/revocation",
        {
            "expected": two["generation"],
        },
    )
    assert revoked["status"] == "取消済み"
    statuses["reader_revoked"], _ = record(client, "reader", "GET", path, status=404)
    return {
        "document": id_("document", doc["id"]),
        "access": id_("access", access["id"]),
        "old": id_("revision", old),
        "candidate": id_("revision", new),
        "pending": id_("revision", visible_pending["id"]),
        "first": id_("revision", visible_first["id"]),
        "final": id_("revision", final["id"]),
        "reader_revision": id_("revision", read["id"]),
        "http": statuses,
    }


def observe_native(client, id_, directory):
    path, doc, _ = group_doc(
        client,
        "native",
        {
            "steps": ["project_leader"],
            "access_steps": ["project_leader"],
            "request_access": True,
        },
    )
    statuses = {}

    def record(*args, **kwargs):
        return http(*args, **kwargs, id_=id_)

    def body(state, amount):
        result = payload(state, managed_workbook(doc["id"], amount=amount))
        result["title"] = MARKER
        return result

    def vote(state):
        return record(
            client,
            "approver_a",
            "POST",
            path + "/votes",
            {
                "revision": state["draft"],
                "expected": state["sequence"],
                "accept": True,
            },
        )

    def read_record(response):
        book = response["spreadsheet"]
        assert book["document"] == doc["id"] and len(book["tables"]) == 2
        amounts = [
            next(cell["result"]["value"] for cell in table["sheets"][0]["cells"] if cell.get("formula"))
            for table in book["tables"]
        ]
        return {
            "revision": id_("revision", response["id"]),
            "amounts": amounts,
            "content_hash": proof.digest(proof.canonical({"spreadsheet": book, "sections": response["sections"]})),
        }

    statuses["initial_submit"], draft = record(
        client, "owner", "POST", path + "/revisions", body(doc, 6500), status=201
    )
    statuses["initial_approve"], first = vote(draft)
    old = first["published"]
    original = directory / old
    saved_bytes = proof.digest(original.read_bytes())
    statuses["reader_before"], _ = record(client, "reader", "GET", path, status=404)
    statuses["access_submit"], access = record(client, "reader", "POST", path + "/access-requests", {}, status=201)
    access_path = "access-requests/" + access["id"]
    statuses["access_approve"], allowed = record(
        client,
        "approver_a",
        "POST",
        access_path + "/votes",
        {
            "expected": access["generation"],
            "accept": True,
        },
    )
    statuses["reader_initial"], before = record(client, "reader", "GET", path)
    from packages.database.src.store import transaction

    with transaction() as db:
        current = db.get("doc", doc["id"])
    assert current["published"] == old
    # 旧クライアントは表参照も持たず、本文のみを送る。
    collision = payload(current)
    collision["title"] = MARKER
    statuses["legacy_omission"], _ = record(client, "owner", "POST", path + "/revisions", collision, status=409)
    assert proof.digest(original.read_bytes()) == saved_bytes
    statuses["revision_submit"], draft = record(
        client, "owner", "POST", path + "/revisions", body(current, 7000), status=201
    )
    statuses["reader_pending"], pending = record(client, "reader", "GET", path)
    statuses["revision_approve"], final = vote(draft)
    statuses["reader_current"], after = record(client, "reader", "GET", path)
    assert after["id"] == final["published"]
    statuses["archive_read"], archive = record(client, "owner", "GET", path + "/versions/" + old)
    statuses["revocation"], revoked = record(
        client,
        "owner",
        "POST",
        access_path + "/revocation",
        {
            "expected": allowed["generation"],
        },
    )
    assert revoked["status"] == "取消済み"
    statuses["reader_revoked"], _ = record(client, "reader", "GET", path, status=404)
    return {
        "document": id_("document", doc["id"]),
        "access": id_("access", access["id"]),
        "before": read_record(before),
        "pending": read_record(pending),
        "after": read_record(after),
        "archive": read_record(archive),
        "old_object_before": saved_bytes,
        "old_object_after": proof.digest(original.read_bytes()),
        "http": statuses,
    }


@pytest.mark.parametrize(("graph_on", "native_on"), [(False, False), (True, False), (False, True), (True, True)])
def test_feature_receipt_contract(tmp_path, monkeypatch, expected_error, request, graph_on, native_on):
    """並列承認・表計算の独立合成HTTP観測を版・試行・利用者・実結果に拘束し、旧証跡や本番への転用を拒否する。"""
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "FUMITSUGI_SOURCE_SHA"):
        monkeypatch.delenv(name, raising=False)
    objects = tmp_path / "objects"
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "wiki.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(objects))
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-413")
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", str(int(graph_on)))
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", str(int(native_on)))
    marker_hash = proof.digest(MARKER.encode())
    for marker, domain, value in (
        ("bad", "actor", "subject"),
        (marker_hash, "unknown", "subject"),
        (marker_hash, "actor", ""),
        (marker_hash, "actor", None),
    ):
        with expected_error(ValueError):
            proof.identifier(marker, domain, value)

    def id_(domain, value):
        return proof.identifier(marker_hash, domain, value)

    enabled = {"approval_graph": graph_on, "native_spreadsheet": native_on}
    context = {
        "source": "a" * 40,
        "run": 123,
        "attempt": 2,
        "job": 456,
        "portal_origin": ORIGIN,
        "marker_hash": marker_hash,
        "actors": {key: id_("actor", value) for key, value in ROLES.items()},
        "api": {
            "source": "a" * 40,
            "version": 17,
            "code_sha256": base64.b64encode(b"c" * 32).decode(),
            "reader_contract": reader_contract(Path(".")),
            "formats": {"approval_graph": 1, "native_spreadsheet": 2},
            "enabled": enabled,
        },
    }
    try:
        with TestClient(app, base_url=ORIGIN) as client:
            me = {}
            for role in proof.ROLES:
                status, identity = http(client, role, "GET", "me")
                me[role] = {
                    "actor": id_("actor", identity["subject"]),
                    "status": status,
                    "enabled": {
                        "approval_graph": identity.get("approval_graph_enabled") is True,
                        "native_spreadsheet": identity.get("native_spreadsheets") is True,
                    },
                }
            observations = {}
            if graph_on:
                observations["approval_graph"] = observe_graph(client, id_)
            if native_on:
                observations["native_spreadsheet"] = observe_native(client, id_, objects)
    finally:
        app.dependency_overrides.clear()
    receipt = {
        "scope": proof.SCOPE,
        "transport": "in-process-asgi",
        "context": context,
        "me": me,
        "observations": observations,
    }
    raw = proof.canonical(receipt)
    digest = proof.digest(raw)
    reviewed = proof.inspect_isolated(raw, expected_context=context, archived_digest=digest)
    assert reviewed == {
        "scope": proof.SCOPE,
        "source": context["source"],
        "run": 123,
        "attempt": 2,
        "checked_features": sorted(observations),
        "production_activation": False,
    }
    # The bytes and trusted metadata are independent inputs to the contract.
    for bad in (raw + b" ", b"{}", lambda: raw):
        with expected_error(ValueError):
            proof.inspect_isolated(bad, expected_context=context, archived_digest=digest)
    with expected_error(ValueError):
        proof.inspect_isolated(raw, expected_context=context, archived_digest="b" * 64)
    with expected_error(ValueError):
        proof.inspect_isolated(
            b'{"scope":"x","scope":"y"}',
            expected_context=context,
            archived_digest=proof.digest(b'{"scope":"x","scope":"y"}'),
        )
    for field, value in (
        ("source", "b" * 40),
        ("run", 124),
        ("attempt", 1),
        ("job", 457),
        ("portal_origin", "https://example.invalid"),
        ("marker_hash", "e" * 64),
        ("run", True),
        ("portal_origin", "http://127.0.0.1:65536"),
    ):
        with expected_error(ValueError):
            proof.inspect_isolated(raw, expected_context=context | {field: value}, archived_digest=digest)
    for field, value in (
        ("version", 18),
        ("source", "b" * 40),
        ("code_sha256", "bad"),
        ("reader_contract", "d" * 64),
        ("formats", {"approval_graph": 2, "native_spreadsheet": 2}),
        ("enabled", {"approval_graph": not graph_on, "native_spreadsheet": native_on}),
    ):
        with expected_error(ValueError):
            proof.inspect_isolated(
                raw, expected_context=context | {"api": context["api"] | {field: value}}, archived_digest=digest
            )

    def reject(rewritten):
        original = proof.canonical(rewritten)
        # Even if an altered artifact is rehashed, structural and semantic mismatches are rejected.
        with expected_error(ValueError):
            proof.inspect_isolated(original, expected_context=context, archived_digest=proof.digest(original))

    for field, value in (
        ("scope", "production"),
        ("transport", "browser-https"),
        ("observations", {"unknown": {}}),
        ("activation", True),
        ("context", context | {"attempt": 1}),
    ):
        reject(receipt | {field: value})
    wrong = deepcopy(receipt)
    wrong["me"]["reader"]["actor"] = context["actors"]["owner"]
    reject(wrong)
    wrong = deepcopy(receipt)
    wrong["me"]["reader"]["enabled"]["approval_graph"] = not graph_on
    reject(wrong)
    wrong = deepcopy(receipt)
    wrong["context"]["actors"]["reader"] = context["actors"]["owner"]
    reject(wrong)
    with expected_error(ValueError):
        proof.inspect_isolated(
            raw, expected_context=context | {"actors": wrong["context"]["actors"]}, archived_digest=digest
        )

    if graph_on:
        for field, value in (("first", observations["approval_graph"]["final"]), ("reader_revision", "f" * 64)):
            wrong = deepcopy(receipt)
            wrong["observations"]["approval_graph"][field] = value
            reject(wrong)
        wrong = deepcopy(receipt)
        wrong["observations"]["approval_graph"]["http"].pop("reader_revoked")
        reject(wrong)
        for field, value in (
            ("actor", context["actors"]["reader"]),
            ("target", "f" * 64),
            ("route", "/api/documents/{document}"),
            ("method", "GET"),
            ("status", True),
        ):
            wrong = deepcopy(receipt)
            wrong["observations"]["approval_graph"]["http"]["publication_a"][field] = value
            reject(wrong)
    if native_on:
        wrong = deepcopy(receipt)
        wrong["observations"]["native_spreadsheet"]["pending"]["amounts"] = [7000, 7000]
        reject(wrong)
        wrong = deepcopy(receipt)
        wrong["observations"]["native_spreadsheet"]["old_object_after"] = "f" * 64
        reject(wrong)
    if graph_on and native_on:
        wrong = deepcopy(receipt)
        wrong["observations"]["native_spreadsheet"]["document"] = observations["approval_graph"]["document"]
        reject(wrong)
    request.node.user_properties.append(("feature_receipt_synthetic", raw.decode()))
    request.node.user_properties.append(("feature_receipt_sha256", digest))
