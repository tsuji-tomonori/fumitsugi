"""同じQuintケースを業務判定とHTTP・DBの各層で再生する。"""

import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from packages.backend.src.api import app, principal
from packages.backend.src.wiki import Wiki
from packages.database.src.store import transaction
from packages.tools.testing.authorization_cases import ACTORS, CASES, CONDITIONS, STAGES

CASES_DATA = CASES
cases = pytest.mark.parametrize("case", CASES_DATA, ids=[r["actor"] + "-" + r["stage"] for r in CASES_DATA])


@cases
def test_authorization_decisions(case):
    """要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。"""
    actor, stage = case["actor"], case["stage"]
    members = ["owner", "approver"] + ([] if stage == "removed" else ["reader"])
    project = {
        "id": "team",
        "kind": "プロジェクト",
        "parent": None,
        "leaders": ["owner", "approver"],
        "members": [],
        "viewers": ["audience"],
        "steps": [],
    }
    audience = {"id": "audience", "kind": "プロジェクト", "parent": None, "leaders": [], "members": members}
    published = stage != "draft"
    doc = {
        "id": "doc",
        "project": "team",
        "viewers": [],
        "steps": ["project_leader"],
        "access_steps": ["project_leader"],
        "published": "rev" if published else None,
        "draft": None if published else "rev",
        "latest": "rev",
    }
    rev = {
        "id": "rev",
        "author": "owner",
        "steps": ["project_leader"],
        "votes": ["approver"] if published else [],
        "status": "公開済み" if published else "承認待ち",
    }
    access = {
        "epoch": 0,
        "author": "reader",
        "steps": ["project_leader"],
        "votes": ["approver"] if stage in ("granted", "removed") else [],
        "status": {
            "pending": "承認待ち",
            "granted": "承認済み",
            "removed": "承認済み",
            "revoked": "取消済み",
            "draft": "未申請",
        }[stage],
    }
    db = Mock()
    wiki = Wiki(db, None, actor)
    records = {("group", "team"): project, ("group", "audience"): audience, ("rev", "rev"): rev}
    if actor == "reader" and published:
        records["access", wiki.access_id(doc)] = access
    db.get.side_effect = lambda kind, key: records.get((kind, key))
    visible = bool(published and wiki.visible(doc))
    observed = {op: visible for op in ("read", "attachment", "sections", "search", "citation")}
    observed["workspace"] = bool(wiki.audience(doc) and wiki.work_revision(doc))
    observed["publish_vote"] = bool(
        wiki.audience(doc) and doc["draft"] and wiki.progress(doc, rev, "steps", {})["can_vote"]
    )
    observed["access_vote"] = bool(
        published and wiki.audience(doc) and wiki.progress(doc, access, "access_steps", {})["can_vote"]
    )
    assert observed == case["permit"]


def setup_lifecycle(client, checked_response, stage, login):
    login("owner")
    audience_request = {
        "kind": "プロジェクト",
        "name": "公開先",
        "leaders": ["owner"],
        "members": ["reader", "approver"],
    }
    with checked_response("setup-audience", "/api/groups", json=audience_request) as response:
        audience = response.json()
        roster = audience["leaders"], audience["members"], audience["generation"]
        assert roster == (["owner"], ["reader", "approver"], 1)
    team_request = {
        "kind": "プロジェクト",
        "name": "編集担当",
        "leaders": ["owner", "approver"],
        "viewers": [audience["id"]],
    }
    with checked_response("setup-editors", "/api/groups", json=team_request) as response:
        team = response.json()
        scope = team["leaders"], team["viewers"], team["id"] != audience["id"]
        assert scope == (["owner", "approver"], [audience["id"]], True)
    settings = {"project": team["id"], "steps": ["project_leader"], "access_steps": ["project_leader"]}
    with checked_response("setup-document", "/api/documents", json=settings) as response:
        doc = response.json()
        policy = doc["project"], doc["steps"], doc["access_steps"], doc["sequence"], doc["draft"], doc["published"]
        assert policy == (team["id"], ["project_leader"], ["project_leader"], 1, None, None)
    path = "/api/documents/" + doc["id"]
    revision = {
        "expected": doc["sequence"],
        "title": "運用手順",
        "sections": [{"heading": "復旧", "text": "復旧手順を実行。"}],
        "attachments": [{"name": "manual.txt", "data": "YWJj"}],
    }
    with checked_response("setup-draft", path + "/revisions", json=revision) as response:
        submission = response.json()
        submitted = submission["id"], submission["sequence"], bool(submission["draft"]), submission["published"]
        assert submitted == (doc["id"], doc["sequence"] + 1, True, None)
    vote = {"expected": submission["sequence"], "revision": submission["draft"], "accept": True}
    if stage == "draft":
        return path, vote, "none", 0
    login("approver")
    assert client.post(path + "/votes", json=vote).status_code == 200
    login("reader")
    grant = client.post(path + "/access-requests").json()
    if stage != "pending":
        login("approver")
        grant = client.post(
            "/api/access-requests/" + grant["id"] + "/votes",
            json={"expected": grant["generation"], "accept": True},
        ).json()
        if stage == "revoked":
            grant = client.post(
                "/api/access-requests/" + grant["id"] + "/revocation", json={"expected": grant["generation"]}
            ).json()
        elif stage == "removed":
            login("owner")
            assert (
                client.put(
                    "/api/groups/" + audience["id"],
                    json={
                        "kind": "プロジェクト",
                        "name": "公開先",
                        "leaders": ["owner"],
                        "members": ["approver"],
                        "expected": audience["generation"],
                    },
                ).status_code
                == 200
            )
    return path, vote, grant["id"], grant["generation"]


@cases
def test_authorization_http_replay(client, case, monkeypatch, request, http_assertions, checked_response):
    """同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。"""
    import os
    from contextlib import nullcontext

    import boto3

    from packages.tools.testing.http_trace import CASE_OPERATIONS

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, grant, generation = setup_lifecycle(client, checked_response, case["stage"], login)
    external = Mock()
    monkeypatch.setattr(boto3, "client", external)
    monkeypatch.setenv("QUEUE_URL", "test")

    def snapshot():
        with transaction() as db:
            rows = db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
        bodies = sorted((p.name, p.read_bytes()) for p in Path(os.environ["WIKI_OBJECTS"]).glob("*"))
        return rows, bodies, list(external.mock_calls)

    login(case["actor"])
    search = {"query": "復旧"}
    checks = {
        "read": lambda: client.get(path).status_code == 200,
        "sections": lambda: any(s["heading"] == "復旧" for s in client.get(path).json().get("sections", [])),
        "attachment": lambda: client.get(path + "/attachments/manual.txt").content == b"abc",
        "workspace": lambda: client.get(path + "?workspace=true").status_code == 200,
        "search": lambda: bool(client.post("/api/search", json=search).json()),
        "citation": lambda: bool(client.post("/api/answers", json=search).json()["citations"]),
        "access_vote": lambda: (
            client.post(
                "/api/access-requests/" + grant + "/votes", json={"expected": generation, "accept": True}
            ).status_code
            == 200
        ),
        "publish_vote": lambda: client.post(path + "/votes", json=vote).status_code == 200,
    }
    assert set(checks) == set(CONDITIONS)
    checks["unknown"] = lambda: client.get("/api/unknown-operation").status_code == 200
    observations = {}
    statuses = []
    client.event_hooks["response"].append(lambda response: statuses.append(response.status_code))
    operations = CASE_OPERATIONS[request.node.nodeid]
    remaining = (key for key in operations if not key.startswith("setup-"))
    for op, check in checks.items():
        before = snapshot()
        allowed = case["permit"].get(op, False)
        start = len(request.node.user_properties)
        statuses.clear()
        observations[op] = check()
        (observed_status,) = statuses
        traces = [value for item, value in request.node.user_properties[start:] if item == "http_trace"]
        if op in CONDITIONS:
            key = f"{case['actor']}:{case['stage']}:{op}"
            assert next(remaining) == key
            (recorded,) = traces
            operation = operations[key]
            capture = http_assertions(key, operation, recorded)
        else:
            assert op == "unknown" and not traces
            capture = nullcontext()
        if not allowed:
            after = snapshot()
        with capture:
            if op in CONDITIONS:
                assert observed_status == operation.route[2]
            assert observations[op] == allowed, (op, case["stage"], case["actor"])
            if not allowed:
                assert after == before, op
    assert next(remaining, None) is None
    request.node.user_properties.append(("observations", json.dumps([case["actor"], case["stage"], observations])))


def test_model_case_coverage():
    """モデルの全役割・全段階の正負両方を実在する受入条件に対応付け、欠落・重複を検出する。"""
    from itertools import product

    from packages.tools.ci.objectives import catalog

    ids = {cid for group in catalog().values() for cid in group["conditions"]}
    assert set(CONDITIONS.values()) <= ids
    assert {(r["actor"], r["stage"]) for r in CASES_DATA} == set(product(ACTORS, STAGES))
    assert len(CASES_DATA) == len(ACTORS) * len(STAGES)
    assert all(r["permit"].keys() == CONDITIONS.keys() for r in CASES_DATA)
    assert all({r["permit"][op] for r in CASES_DATA} == {True, False} for op in CONDITIONS)


@pytest.mark.parametrize("kind", ["公開承認", "閲覧承認"])
@pytest.mark.parametrize("first", [True, False, None])
def test_decision_replay(client, kind, first, checked_response):
    """Quintの競合順を公開・閲覧のHTTPとDBで再生し、並列決定と再送の世代・監査を一意に保つ。"""
    from concurrent.futures import ThreadPoolExecutor

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    access = kind == "閲覧承認"
    path, publication, grant, generation = setup_lifecycle(
        client, checked_response, "pending" if access else "draft", login
    )
    route = f"/api/access-requests/{grant}/votes" if access else path + "/votes"
    payload = {"expected": generation} if access else publication
    login("approver")

    def vote(accept):
        return client.post(route, json={**payload, "accept": accept}).status_code

    decisions = [True, False] if first is None else [first, not first]
    if first is None:
        with ThreadPoolExecutor(max_workers=2) as pool:
            codes = list(pool.map(vote, decisions))
    else:
        codes = list(map(vote, decisions))
    assert sorted(codes) == [200, 409]
    accepted = decisions[codes.index(200)]
    assert vote(accepted) == 409
    outcomes = json.loads(Path("tests/formal/decision-orders.json").read_text())
    with transaction() as db:
        document = db.get("doc", path.rsplit("/", 1)[-1])
        record = db.get("access", grant) if access else db.get("rev", publication["revision"])
        assert record["status"] == (("承認済み" if access else "公開済み") if accepted else "差戻し")
        assert (record["generation"] if access else document["sequence"]) == payload["expected"] + 1
        kinds = ("閲覧承認", "閲覧差戻し") if access else ("承認", "差戻し")
        events = [e for e in db.rows("audit") if e["document"] == document["id"] and e["kind"] in kinds]
        assert len(events) == outcomes["approved" if accepted else "returned"]
        assert events[0]["kind"] == kinds[0 if accepted else 1]


def test_search_revocation_projection(client, checked_response):
    """同じ検索語が公開・要申請文書にある場合の結果・節・引用・件数と直接取得を権限変更前後で照合する。"""

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    restricted, _, grant, generation = setup_lifecycle(client, checked_response, "granted", login)
    login("owner")
    group = client.post("/api/groups", json={"kind": "プロジェクト", "name": "一般", "leaders": ["owner"]}).json()
    doc = client.post("/api/documents", json={"project": group["id"]}).json()
    client.post(
        "/api/documents/" + doc["id"] + "/revisions",
        json={
            "expected": doc["sequence"],
            "title": "一般向け復旧",
            "sections": [{"heading": "公開節", "text": "復旧の手順はこちら。"}],
        },
    ).raise_for_status()

    def search(subject, permitted):
        login(subject)
        hits = client.post("/api/search", json={"query": "復旧"}).json()
        assert {r["document"] for r in hits} == permitted
        assert all(client.get("/api/documents/" + r["document"]).status_code == 200 for r in hits)
        return hits

    key = restricted.rsplit("/", 1)[-1]
    search("reader", {doc["id"], key})
    before = search("outside", {doc["id"]})
    assert key not in str(before) and "運用手順" not in str(before)
    login("approver")
    client.post("/api/access-requests/" + grant + "/revocation", json={"expected": generation}).raise_for_status()
    after = search("reader", {doc["id"]})
    assert key not in str(after) and "運用手順" not in str(after)
    for route in (restricted, restricted + "/attachments/manual.txt", restricted + "/metrics"):
        assert client.get(route).status_code in (403, 404)
    assert key not in client.post("/api/answers", json={"query": "復旧"}).text


def test_attachment_revocation_window(client, caplog, checked_response):
    """非公開添付をキャッシュさせず、取消後の最初の取得で拒否し、機密URLを応答・ログに出さない。"""

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, _, grant, generation = setup_lifecycle(client, checked_response, "granted", login)
    login("reader")
    attachment = path + "/attachments/manual.txt"
    response = client.get(attachment, follow_redirects=False)
    assert response.status_code == 200 and response.content == b"abc"
    assert response.headers["cache-control"] == "private, no-store" and "location" not in response.headers
    login("approver")
    assert (
        client.post("/api/access-requests/" + grant + "/revocation", json={"expected": generation}).status_code
        == 200
    )
    login("reader")
    denied = client.get(attachment, follow_redirects=False)
    assert denied.status_code == 404 and "location" not in denied.headers and b"abc" not in denied.content, (
        "取消後の添付拒否"
    )
    assert not any(
        term in caplog.text + str(response.headers) + denied.text
        for term in ("X-Amz-Signature", "X-Amz-Credential", ".s3.amazonaws.com", "s3://")
    )


def test_answer_candidate_boundary(client, monkeypatch, checked_response):
    """候補が未許可の文書・別版を返しても本文を開示せず、権限のある正本だけを回答と監査に使う。"""
    from packages.backend.src import api

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    setup_lifecycle(client, checked_response, "granted", login)
    login("reader")
    query = {"query": "復旧"}
    expected = client.post("/api/answers", json=query).json()
    assert expected["status"] == "引用" and len(expected["citations"]) == 1
    item = expected["citations"][0]
    valid = (item["document"], item["revision"], item["section"])
    invalid = [(item["document"], "other-version", 1), ("other-document", item["revision"], 1)]
    monkeypatch.setattr(api, "rank_keys", lambda *_: [*invalid, valid, valid])
    actual = client.post("/api/answers", json=query).json()
    for field in ("request_id", "inquiry_proof"):
        assert actual.pop(field) != expected.pop(field)
    assert actual == expected
    assert client.post("/api/search", json=query).json() == expected["citations"]
    login("outside")
    assert client.post("/api/search", json=query).json() == []
    result = client.post("/api/answers", json=query)
    assert result.status_code == 200
    assert result.json()["status"] == "根拠不足" and not result.json()["citations"]
    assert item["text"] not in result.text


@pytest.mark.parametrize("kind", ["document", "attachment", "search", "answers"])
@pytest.mark.parametrize("change", ["revoke", "transfer", "replace", "unchanged"])
def test_revocation_during_read(client, monkeypatch, kind, change, capsys, caplog, checked_response):
    """別接続で確定した取消・所属変更・新版公開を返却前に反映し、変更がなければ閲覧できる。"""
    from packages.database.src.store import Store, connect

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    conn = connect()
    assert conn.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
    conn.close()
    path, _, grant, generation = setup_lifecycle(client, checked_response, "granted", login)
    login("reader")
    old = Store.renew_read
    changed = []

    def revoke(db):
        with transaction(write=True) as other:
            from packages.database.src.store import Objects
            from tests.test_publication import update

            if change == "revoke":
                Wiki(other, None, "approver").revoke_access(grant, generation)
            elif change == "transfer":
                [audience] = [g for g in other.rows("group") if g["name"] == "公開先"]
                Wiki(other, None, "owner").group(
                    {**audience, "members": ["approver"], "expected": audience["generation"]}, audience["id"]
                )
            elif change == "replace":
                original = other.get("doc", path.split("/")[-1])
                latest = update(Wiki(other, Objects(), "owner"), original, "新しい手順")
                Wiki(other, None, "approver").vote(latest["id"], latest["draft"], True, latest["sequence"])
        changed.append(grant)
        old(db)

    monkeypatch.setattr(Store, "renew_read", revoke)
    if kind in ("search", "answers"):
        response = client.post("/api/" + kind, json={"query": "復旧"})
        assert response.status_code == 200
        hits = response.json() if kind == "search" else response.json()["citations"]
        assert len(hits) == int(change == "unchanged")
    else:
        response = client.get(path + ("/attachments/manual.txt" if kind == "attachment" else ""))
        assert response.status_code == (200 if change == "unchanged" else 404)
        if change != "unchanged":
            assert response.content != b"abc" and "location" not in response.headers
    assert changed == [grant]
    captured = capsys.readouterr()
    outputs = caplog.text + captured.out + captured.err + str(response.headers)
    if change != "unchanged":
        outputs += response.text
    for protected in ("運用手順", "復旧手順を実行", "YWJj"):
        assert protected not in outputs
