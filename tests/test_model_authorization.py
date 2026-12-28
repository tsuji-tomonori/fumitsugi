"""同じQuintケースを業務判定とHTTP・DBの各層で再生する。"""

import json
from contextlib import nullcontext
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
        "document": "doc",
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


def setup_lifecycle(client, checked_response, stage, login, *, model=False):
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

    def step(key, resource, **options):
        if model:
            return checked_response(key, resource, **options)
        # ガバナンス試験は従来の操作登録を維持する。
        method = "PUT" if key == "setup-remove" else "POST"
        response = client.request(method, resource, **options)
        assert response.status_code == (201 if key == "setup-request" else 200)
        return nullcontext(response)

    login("approver")
    with step("setup-publish", path + "/votes", json=vote) as response:
        published = response.json()
        state = published["id"], published["sequence"], published["published"], published["draft"]
        assert state == (doc["id"], vote["expected"] + 1, vote["revision"], None)
    login("reader")
    with step("setup-request", path + "/access-requests") as response:
        grant = response.json()
        request_state = grant["document"], grant["author"], grant["status"], grant["generation"], grant["votes"]
        assert request_state == (doc["id"], "reader", "承認待ち", 1, [])
    if stage != "pending":
        login("approver")
        key = grant["id"]
        decision = {"expected": grant["generation"], "accept": True}
        with step("setup-grant", "/api/access-requests/" + key + "/votes", json=decision) as response:
            grant = response.json()
            granted = grant["id"], grant["status"], grant["generation"], grant["votes"]
            assert granted == (key, "承認済み", decision["expected"] + 1, ["approver"])
        if stage == "revoked":
            generation = grant["generation"]
            with step(
                "setup-revoke", "/api/access-requests/" + key + "/revocation", json={"expected": generation}
            ) as response:
                grant = response.json()
                revoked = grant["id"], grant["status"], grant["generation"]
                assert revoked == (key, "取消済み", generation + 1)
        elif stage == "removed":
            login("owner")
            update = {**audience_request, "members": ["approver"], "expected": audience["generation"]}
            with step("setup-remove", "/api/groups/" + audience["id"], json=update) as response:
                updated = response.json()
                group = updated["id"], updated["members"], updated["generation"]
                assert group == (audience["id"], ["approver"], audience["generation"] + 1)
    return path, vote, grant["id"], grant["generation"]


@cases
def test_authorization_http_replay(client, case, monkeypatch, request, http_assertions, checked_response):
    """同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。"""
    import os

    import boto3

    from packages.tools.testing.http_trace import CASE_OPERATIONS

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, grant, generation = setup_lifecycle(client, checked_response, case["stage"], login, model=True)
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
    if case["actor"] == "owner" and case["stage"] == "draft":
        from tests.operations_policy96 import replay

        rows = replay(Path(os.environ["WIKI_DB"]).parent, monkeypatch)
        assert rows
        request.node.user_properties.append(("operation_observations96", json.dumps(rows, ensure_ascii=False)))


def test_model_case_coverage(tmp_path, expected_error):
    """モデルの全役割・全段階の正負両方を実在する受入条件に対応付け、欠落・重複を検出する。"""
    from itertools import product

    from packages.tools.ci.objectives import catalog

    ids = {cid for group in catalog().values() for cid in group["conditions"]}
    assert set(CONDITIONS.values()) <= ids
    assert {(r["actor"], r["stage"]) for r in CASES_DATA} == set(product(ACTORS, STAGES))
    assert len(CASES_DATA) == len(ACTORS) * len(STAGES)
    assert all(r["permit"].keys() == CONDITIONS.keys() for r in CASES_DATA)
    assert all({r["permit"][op] for r in CASES_DATA} == {True, False} for op in CONDITIONS)
    from xml.etree.ElementTree import Element, ElementTree, SubElement

    from packages.tools.testing.operations_policy96 import (
        OPERATIONS,
        expected_cases,
        extract_operations96,
    )

    assert {value[2] for value in OPERATIONS.values()} <= ids
    expected = expected_cases()
    from tests.operations_policy96 import synthetic_receipt

    rows = [synthetic_receipt(actor, operation) for actor, operation in expected]
    path = tmp_path / "synthetic-96.xml"

    def record(values):
        xml = Element("testsuite")
        SubElement(xml, "property", name="operation_observations96", value=json.dumps(values))
        ElementTree(xml).write(path)

    record(rows)
    assert extract_operations96(path)["rows"] == rows
    for invalid in (
        rows[:-1],
        rows + [rows[0]],
        [{**rows[0], "condition": "ACCESS-032"}, *rows[1:]],
        [{**rows[0], "allowed": not rows[0]["allowed"]}, *rows[1:]],
        [{**rows[0], "status": 422}, *rows[1:]],
    ):
        record(invalid)
        with expected_error(ValueError, match="追加認可"):
            extract_operations96(path)


@pytest.mark.parametrize("kind", ["公開承認", "閲覧承認"])
@pytest.mark.parametrize("first", [True, False, None])
def test_decision_replay(client, kind, first, checked_response, request, http_assertions):
    """Quintの競合順を公開・閲覧のHTTPとDBで再生し、並列決定と再送の世代・監査を一意に保つ。"""
    from concurrent.futures import ThreadPoolExecutor

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    access = kind == "閲覧承認"
    path, publication, grant, generation = setup_lifecycle(
        client, checked_response, "pending" if access else "draft", login, model=True
    )
    route = f"/api/access-requests/{grant}/votes" if access else path + "/votes"
    payload = {"expected": generation} if access else publication
    login("approver")

    from packages.tools.testing.http_trace import CASE_OPERATIONS

    def vote(accept):
        return client.post(route, json={**payload, "accept": accept})

    decisions = [True, False] if first is None else [first, not first]
    start = len(request.node.user_properties)
    if first is None:
        with ThreadPoolExecutor(max_workers=2) as pool:
            responses = list(pool.map(vote, decisions))
    else:
        responses = list(map(vote, decisions))
    codes = [response.status_code for response in responses]
    assert sorted(codes) == [200, 409]
    accepted = decisions[codes.index(200)]
    retry = vote(accepted)
    assert retry.status_code == 409
    records = [raw for key, raw in request.node.user_properties[start:] if key == "http_trace"]
    assert len(records) == 3
    conflict = "申請状態または承認経路が変わりました。" if access else "承認状態が変わりました。"
    operations = CASE_OPERATIONS[request.node.nodeid]
    # 実行順と完了順は別。最初の 2 応答は異なる判断値で元の呼出しに戻す。
    for idx, recorded in enumerate(records):
        submitted = json.loads(recorded)["input"]["accept"]
        if idx == 2:
            assert submitted is accepted
            response = retry
            key = "decision-retry"
        else:
            response = responses[decisions.index(submitted)]
            key = "decision-commit" if submitted is accepted else "decision-conflict"
        operation = operations[key]
        observed_status = response.status_code
        body = response.json()
        with http_assertions(key, operation, recorded):
            assert observed_status == operation.route[2]
            if key == "decision-commit":
                if access:
                    result = body["id"], body["status"], body["generation"]
                    assert result == (grant, "承認済み" if accepted else "差戻し", generation + 1)
                else:
                    result = body["id"], body["published"], body["draft"], body["sequence"]
                    expected = publication["revision"] if accepted else None
                    assert result == (path.rsplit("/", 1)[-1], expected, None, publication["expected"] + 1)
            else:
                assert body == {"detail": conflict}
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

    restricted, vote, grant, generation = setup_lifecycle(client, checked_response, "granted", login, model=True)
    login("owner")
    public = {"kind": "プロジェクト", "name": "一般", "leaders": ["owner"]}
    with checked_response("public-group", "/api/groups", json=public) as response:
        group = response.json()
        roster = group["leaders"], group["members"], group["generation"]
        assert roster == (["owner"], [], 1)
    with checked_response("public-doc", "/api/documents", json={"project": group["id"]}) as response:
        doc = response.json()
        initial = doc["project"], doc["steps"], doc["sequence"], doc["draft"], doc["published"]
        assert initial == (group["id"], [], 1, None, None)
    revision = {
        "expected": doc["sequence"],
        "title": "一般向け復旧",
        "sections": [{"heading": "公開節", "text": "復旧の手順はこちら。"}],
    }
    with checked_response(
        "public-publish", "/api/documents/" + doc["id"] + "/revisions", json=revision
    ) as response:
        published = response.json()
        state = published["id"], published["sequence"], published["draft"], bool(published["published"])
        assert state == (doc["id"], 2, None, True)

    def search(step, subject, permitted):
        login(subject)
        with checked_response(step, "/api/search", json={"query": "復旧"}) as response:
            hits = response.json()
            found = {hit_identity(hit) for hit in hits}
            assert len(hits) == len(permitted) and found == permitted
        for index, hit in enumerate(hits, 1):
            with checked_response(f"{step}-{index}", "/api/documents/" + hit["document"]) as response:
                body = response.json()
                identity = body["document"], body["id"], body["status"], body["number"]
                assert identity == (hit["document"], hit["revision"], "公開済み", 2)
        return hits

    key = restricted.rsplit("/", 1)[-1]
    general = {(doc["id"], published["published"], 2, 1)}
    search("before", "reader", general | {(key, vote["revision"], 2, 1)})
    before = search("outside", "outside", general)
    assert key not in str(before) and "運用手順" not in str(before)
    login("approver")
    revoke_for_window(checked_response, grant, generation)
    after = search("after", "reader", general)
    assert key not in str(after) and "運用手順" not in str(after)
    for resource, suffix in (("document", ""), ("attachment", "/attachments/manual.txt"), ("metrics", "/metrics")):
        with checked_response("hide-" + resource, restricted + suffix) as response:
            assert key not in response.text and "location" not in response.headers
    with checked_response("remaining-answer", "/api/answers", json={"query": "復旧"}) as response:
        citation = response.json()["status"], response.json()["citations"]
        assert citation == ("引用", after) and key not in response.text


def revoke_for_window(checked_response, grant, generation):
    path = "/api/access-requests/" + grant + "/revocation"
    with checked_response("window-revoke", path, json={"expected": generation}) as response:
        body = response.json()
        revoked = body["id"], body["status"], body["generation"]
        assert revoked == (grant, "取消済み", generation + 1)


def test_attachment_revocation_window(client, caplog, request, http_assertions, checked_response):
    """非公開添付をキャッシュさせず、取消後の最初の取得で拒否し、機密URLを応答・ログに出さない。"""

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    from packages.tools.testing.http_trace import CASE_OPERATIONS

    path, _, grant, generation = setup_lifecycle(client, checked_response, "granted", login, model=True)
    login("reader")
    attachment = path + "/attachments/manual.txt"
    with checked_response("before-download", attachment, follow_redirects=False) as response:
        assert response.content == b"abc"
    assert response.headers["cache-control"] == "private, no-store" and "location" not in response.headers
    original_headers = str(response.headers)
    login("approver")
    revoke_for_window(checked_response, grant, generation)
    login("reader")
    # ACCESS-040 は受領証の経路照合より先に、元の業務上の失敗理由を判定する。
    start = len(request.node.user_properties)
    response = client.get(attachment, follow_redirects=False)
    observed_status = response.status_code
    assert observed_status == 404, "取消後の添付拒否"
    operation = CASE_OPERATIONS[request.node.nodeid]["after-download"]
    (recorded,) = [value for item, value in request.node.user_properties[start:] if item == "http_trace"]
    with http_assertions("after-download", operation, recorded):
        assert observed_status == operation.route[2]
        assert b"abc" not in response.content and "location" not in response.headers, "取消後の添付拒否"
    assert not any(
        term in caplog.text + original_headers + str(response.headers) + response.text
        for term in ("X-Amz-Signature", "X-Amz-Credential", ".s3.amazonaws.com", "s3://")
    )


def hit_identity(hit):
    return hit["document"], hit["revision"], hit["number"], hit["section"]


def test_answer_candidate_boundary(client, monkeypatch, checked_response):
    """候補が未許可の文書・別版を返しても本文を開示せず、権限のある正本だけを回答と監査に使う。"""
    from packages.backend.src.core import citations

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, _, _ = setup_lifecycle(client, checked_response, "granted", login, model=True)
    key = path.rsplit("/", 1)[-1]
    login("reader")
    query = {"query": "復旧"}
    with checked_response("baseline-answer", "/api/answers", json=query) as response:
        expected = response.json()
        citation = expected["status"], [hit_identity(hit) for hit in expected["citations"]]
        assert citation == ("引用", [(key, vote["revision"], 2, 1)])
    item = expected["citations"][0]
    valid = (item["document"], item["revision"], item["section"])
    invalid = [(item["document"], "other-version", 1), ("other-document", item["revision"], 1)]
    monkeypatch.setattr(citations, "rank_keys", lambda *_: [*invalid, valid, valid])
    with checked_response("filtered-answer", "/api/answers", json=query) as response:
        actual = response.json()
        distinct = [(actual.pop(field), expected.pop(field)) for field in ("request_id", "inquiry_proof")]
        assert actual == expected
    assert all(a != b for a, b in distinct)
    with checked_response("filtered-search", "/api/search", json=query) as response:
        assert response.json() == expected["citations"]
    login("outside")
    with checked_response("empty-search", "/api/search", json=query) as response:
        assert response.json() == []
    with checked_response("empty-answer", "/api/answers", json=query) as response:
        citation = response.json()["status"], response.json()["citations"]
        assert citation == ("根拠不足", []) and item["text"] not in response.text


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
    path, vote, grant, generation = setup_lifecycle(client, checked_response, "granted", login, model=True)
    login("reader")
    old = Store.renew_read
    changed = []

    def revoke(db):
        with transaction(write=True) as other:
            from packages.database.src.objects import Objects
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
                Wiki(other, Objects(), "approver").vote(latest["id"], latest["draft"], True, latest["sequence"])
        changed.append(grant)
        old(db)

    monkeypatch.setattr(Store, "renew_read", revoke)
    key = path.rsplit("/", 1)[-1]
    current = change == "unchanged"
    if kind in ("search", "answers"):
        expected_hits = [(key, vote["revision"], 2, 1)] if current else []
        with checked_response("window-read", "/api/" + kind, json={"query": "復旧"}) as response:
            body = response.json()
            if kind == "search":
                found = [hit_identity(hit) for hit in body]
                assert found == expected_hits
            else:
                expected_status = "引用" if current else "根拠不足"
                citation = body["status"], [hit_identity(hit) for hit in body["citations"]]
                assert citation == (expected_status, expected_hits)
    else:
        resource = path + ("/attachments/manual.txt" if kind == "attachment" else "")
        with checked_response("window-read", resource) as response:
            if not current:
                assert b"abc" not in response.content and "location" not in response.headers
            elif kind == "attachment":
                assert response.content == b"abc"
            else:
                body = response.json()
                identity = body["document"], body["id"], body["status"], body["number"]
                assert identity == (key, vote["revision"], "公開済み", 2)

    assert changed == [grant]
    captured = capsys.readouterr()
    outputs = caplog.text + captured.out + captured.err + str(response.headers)
    if change != "unchanged":
        outputs += response.text
    for protected in ("運用手順", "復旧手順を実行", "YWJj"):
        assert protected not in outputs


def test_extended_lifecycle96(tmp_path, monkeypatch, request):
    """最新の所属・旧属性・失効を、文書管理・個人下書き・閲覧取消・監査の独立期待値と実HTTP・確定行で照合する。"""
    from tests.lifecycle_policy96 import replay

    rows, inventory = replay(tmp_path, monkeypatch)
    assert rows and inventory["excluded"]
    request.node.user_properties.append(("lifecycle_observations96", json.dumps(rows, ensure_ascii=False)))
    request.node.user_properties.append(("lifecycle_inventory96", json.dumps(inventory, ensure_ascii=False)))


def test_lifecycle96_inventory(tmp_path, expected_error):
    """追加認可の全ケース・属性取得元・独立期待値と未比較のHTTP操作一覧を改変や欠落から守る。"""
    from copy import deepcopy
    from xml.etree.ElementTree import Element, ElementTree, SubElement

    from packages.tools.ci.objectives import catalog
    from packages.tools.testing.lifecycle_policy96 import (
        OPERATIONS,
        expected_cases,
        expected_status,
        extract_lifecycle96,
        inventory96,
    )

    ids = {cid for group in catalog().values() for cid in group["conditions"]}
    assert {row[2] for row in OPERATIONS.values()} <= ids
    inventory = inventory96(app.openapi())
    assert inventory["total"] == len(inventory["covered"]) + len(inventory["excluded"])
    candidates = expected_cases()
    for operation in OPERATIONS:
        assert {permit for (actor, op), permit in candidates.items() if operation == op} == {True, False}
    # 抽出器だけの負例。確定行の実測は別のHTTP試験から受け取る。
    rows = [
        dict(
            actor=actor,
            operation=op,
            expected=allowed,
            allowed=allowed,
            status=expected_status(actor, op),
            screen=OPERATIONS[op][0],
            route=OPERATIONS[op][1],
            condition=OPERATIONS[op][2],
            changed=[],
            facts={
                "tokenAdmin": False,
                "tokenAuditor": False,
                "currentAdmin": False,
                "disabled": False,
                "scopeGroups": ["team"],
                "groups": {"team": {"leaders": [], "members": [], "viewers": []}},
                "owner": "owner",
                "epoch": 1,
                "grant": None,
                "accessRoute": ["project_leader"],
            },
        )
        for (actor, op), allowed in candidates.items()
    ]
    path = tmp_path / "fixture.xml"

    def write(values, scopes=inventory):
        root = Element("testsuite")
        item = SubElement(root, "testcase")
        props = SubElement(item, "properties")
        SubElement(props, "property", name="lifecycle_observations96", value=json.dumps(values))
        SubElement(props, "property", name="lifecycle_inventory96", value=json.dumps(scopes))
        ElementTree(root).write(path, encoding="utf-8")

    write(rows)
    assert extract_lifecycle96(path)["rows"] == rows
    for bad in (rows[:-1], rows + [rows[0]]):
        write(bad)
        with expected_error(ValueError, match="ケース"):
            extract_lifecycle96(path)
    wrong = deepcopy(rows)
    wrong[0]["allowed"] = not wrong[0]["allowed"]
    write(wrong)
    with expected_error(ValueError, match="独立期待値"):
        extract_lifecycle96(path)
    wrong = deepcopy(rows)
    wrong[0]["facts"].pop("currentAdmin")
    write(wrong)
    with expected_error(ValueError, match="属性"):
        extract_lifecycle96(path)
    write(rows, inventory | {"excluded": []})
    with expected_error(ValueError, match="一覧"):
        extract_lifecycle96(path)


def test_remaining_lifecycle96(tmp_path, monkeypatch, request):
    """全HTTP操作の残りを本人・所属・通知受信者・引用の独立期待値と実入口・確定行・本文・外部呼出しで照合する。"""
    from tests.remaining_policy96 import replay

    rows = replay(tmp_path, monkeypatch)
    assert rows
    request.node.user_properties.append(("remaining_observations96", json.dumps(rows, ensure_ascii=False)))


def test_remaining_lifecycle96_inventory(tmp_path, expected_error):
    """現行の全HTTPルートを比較対象とし、残りの測定・権限属性・本文・外部呼出し記録の欠落や改変を拒否する。"""
    from copy import deepcopy
    from xml.etree.ElementTree import Element, ElementTree, SubElement

    from packages.tools.ci.objectives import catalog
    from packages.tools.testing.remaining_policy96 import (
        OPERATIONS,
        READS,
        expected_cases,
        expected_status,
        extract_remaining96,
        inventory,
    )

    ids = {cid for group in catalog().values() for cid in group["conditions"]}
    assert {spec[2] for spec in OPERATIONS.values()} <= ids
    scope = inventory(app.openapi())
    assert scope["total"] == len(scope["covered"]) and not scope["excluded"]
    unknown = deepcopy(app.openapi())
    unknown["paths"]["/api/unclassified96"] = {"get": {}}
    with expected_error(ValueError, match="全HTTP操作在庫"):
        inventory(unknown)
    rows = []
    for (actor, op), allowed in expected_cases().items():
        rows.append(
            dict(
                actor=actor,
                operation=op,
                expected=allowed,
                allowed=allowed,
                status=expected_status(actor, op),
                screen=OPERATIONS[op][0],
                route=OPERATIONS[op][1],
                condition=OPERATIONS[op][2],
                changed=[["profile", "fixture"]] if allowed and op not in READS else [],
                objects=["fixture"] if allowed and op == "revision" else [],
                external_calls=int(allowed and op == "invite"),
                facts={
                    "tokenAdmin": False,
                    "tokenAuditor": False,
                    "currentAdmin": False,
                    "disabled": False,
                    "scopeGroups": ["team"],
                    "groups": {"team": {"leaders": [], "members": [], "viewers": []}},
                    "owner": "owner",
                    "epoch": 1,
                    "grant": None,
                    "accessRoute": ["project_leader"],
                    "extra": {
                        "verifiedSupervisors": [],
                        "activityActor": "actor",
                        "recipient": "reader",
                        "draftAuthor": "owner",
                        "approvedRule": True,
                        "routeUsable": True,
                        "catalogActive": True,
                        "metadataGroup": "no-metadata-group",
                        "snapshotIssuer": "upper-auditor",
                        "snapshotCurrent": True,
                        "snapshotHash": "a" * 64,
                        "snapshotAsOf": "2026-12-24T00:00:00+00:00",
                    },
                },
            )
        )
    path = tmp_path / "remaining.xml"

    def write(values):
        root = Element("testsuite")
        props = SubElement(SubElement(root, "testcase"), "properties")
        SubElement(props, "property", name="remaining_observations96", value=json.dumps(values))
        ElementTree(root).write(path, encoding="utf-8")

    write(rows)
    assert extract_remaining96(path)["rows"] == rows
    for bad in (rows[:-1], rows + [rows[0]]):
        write(bad)
        with expected_error(ValueError, match="ケース"):
            extract_remaining96(path)
    bad = deepcopy(rows)
    bad[0]["facts"]["extra"].pop("approvedRule")
    write(bad)
    with expected_error(ValueError, match="取得元"):
        extract_remaining96(path)
    bad = deepcopy(rows)
    bad[0]["external_calls"] = 1
    write(bad)
    with expected_error(ValueError, match="外部呼出し"):
        extract_remaining96(path)
    bad = deepcopy(rows)
    bad[0]["objects"] = ["unexpected"]
    write(bad)
    with expected_error(ValueError, match="本文"):
        extract_remaining96(path)
    bad = deepcopy(rows)
    bad[0]["facts"]["extra"]["snapshotHash"] = "invalid"
    write(bad)
    with expected_error(ValueError, match="検索票"):
        extract_remaining96(path)


def test_archive96(tmp_path, monkeypatch, request, expected_error):
    """固定公開履歴の役割・失効・公開事実・版所有を独立期待と実HTTP/監査行・不変原本で照合する。"""
    from copy import deepcopy

    from packages.tools.testing.archive_policy96 import validate
    from tests.archive_policy96 import replay

    rows = replay(tmp_path, monkeypatch)
    assert validate(rows) == rows
    for bad in (rows[:-1], rows + [rows[0]]):
        with expected_error(ValueError, match="観測ケース"):
            validate(bad)
    wrong = deepcopy(rows)
    wrong[0]["allowed"] = not wrong[0]["allowed"]
    with expected_error(ValueError, match="独立期待値"):
        validate(wrong)
    wrong = deepcopy(rows)
    wrong[0]["facts"]["archive"].pop("published")
    with expected_error(ValueError, match="属性"):
        validate(wrong)
    wrong = deepcopy(rows)
    wrong[0]["changed"].append("doc")
    with expected_error(ValueError, match="確定行"):
        validate(wrong)
    request.node.user_properties.append(("archive_observations96", json.dumps(rows, ensure_ascii=False)))


def test_parallel_cedar96(client, monkeypatch, tmp_path, request, expected_error):
    """並列公開・閲覧の段階選択を独立許可表、最新所属、先行票、実HTTPと確定行から双方向に照合する。"""
    from copy import deepcopy

    from packages.tools.testing.graph_policy96 import CASES, validate
    from packages.tools.testing.storage_trace import snapshot
    from tests.test_approval_graph import graph, login, new_published, seed
    from tests.test_approval_graph import request as call
    from tests.test_approval_graph import snapshot as full_snapshot

    project, reviewers, condition = seed(client, monkeypatch)
    login("owner")
    url, doc = new_published(client, project, "比較対象")
    other_url, other = new_published(client, project, "別対象")
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    doc = call(
        client,
        "PUT",
        url + "/settings",
        {
            "project": project,
            "expected": doc["sequence"],
            "steps": graph(condition),
            "request_access": True,
            "access_steps": graph(condition),
        },
    )
    current = call(
        client,
        "POST",
        url + "/revisions",
        {"title": "新版", "sections": [{"heading": "節", "text": "新版"}], "expected": doc["sequence"]},
        201,
    )
    revision = current["draft"]
    rows = []

    def compare(label, channel, actor, stage, *, stale=False, foreign=False):
        before = snapshot()
        target = before["doc", doc["id"]][1]
        item = before["rev" if channel == "publication" else "access", revision][1]
        generation = target["sequence"] if channel == "publication" else item["generation"]
        selected = (other["id"] if foreign else doc["id"]) + "/" + stage
        plan = [json.loads(step.removeprefix("plan:")) for step in item["steps"]]
        # 期待値・製品公開判定ではなく、同じHTTPの直前に確定した原本の属性を取得。
        members = sorted(
            {
                subject
                for (kind, _), (_, group) in before.items()
                if kind == "group"
                for subject in [*group["leaders"], *group["members"]]
            }
        )
        roles = before.get(("governance", "administrators"), (0, {}))[1]
        facts = {
            "actor": actor,
            "applicant": item["author"],
            "selected": selected,
            "generation": generation,
            "requested": generation - int(stale),
            "plan": plan,
            "completed": item.get("vote_stages", []),
            "voters": item["votes"],
            "members": members,
            "disabled": roles.get("disabled", []),
            "pending": target["draft"] == revision if channel == "publication" else item["status"] == "承認待ち",
            "condition_members": before["group", condition][1]["members"],
        }
        old = full_snapshot(tmp_path)
        login(actor)
        arguments = {"expected": facts["requested"], "stage_id": selected, "accept": True}
        endpoint = url + "/votes" if channel == "publication" else "/api/access-requests/" + revision + "/votes"
        if channel == "publication":
            arguments["revision"] = revision
        response = client.post(endpoint, json=arguments)
        status = response.status_code
        assert status == CASES[label][3], (label, response.json())
        changed = full_snapshot(tmp_path) != old
        assert changed is (status == 200)
        if status != 200:
            assert snapshot() == before
        else:
            after = snapshot()
            result = after["rev" if channel == "publication" else "access", revision][1]
            assert result["votes"] == item["votes"] + [actor]
            assert result["vote_stages"] == facts["completed"] + [selected]
            assert after["doc", other["id"]] == before["doc", other["id"]]
            assert full_snapshot(tmp_path)[1] == old[1]
        rows.append(
            {
                "case": label,
                "channel": channel,
                "status": status,
                "allowed": status == 200,
                "changed": changed,
                "facts": facts,
            }
        )
        return response.json()

    compare("pub-early-join", "publication", "lead", "joint")
    compare("pub-self", "publication", "owner", "a")
    compare("pub-foreign", "publication", "review-a", "a", foreign=True)
    compare("pub-inactive-condition", "publication", "review-c", "extra")
    compare("pub-a", "publication", "review-a", "a")
    compare("pub-stale", "publication", "review-b", "b", stale=True)
    compare("pub-repeated", "publication", "review-a", "a")
    compare("pub-early-after-a", "publication", "lead", "joint")
    compare("pub-b", "publication", "review-b", "b")
    final = compare("pub-join", "publication", "lead", "joint")
    assert final["published"] == revision and final["draft"] is None

    login("reader2")
    pending = call(client, "POST", url + "/access-requests", {}, 201)
    revision = pending["id"]
    compare("access-early-extra", "access", "review-c", "extra")
    compare("access-self", "access", "reader2", "a")
    compare("access-foreign", "access", "review-a", "a", foreign=True)
    compare("access-b", "access", "review-b", "b")
    compare("access-a", "access", "review-a", "a")
    compare("access-extra-stale", "access", "review-c", "extra", stale=True)
    compare("access-early-join", "access", "lead", "joint")
    compare("access-extra", "access", "review-c", "extra")

    # 実別主体の現在の所属変更後、既承認者を旧属性で扱って合流しない。
    login("owner", True)
    group = snapshot()["group", reviewers["id"]][1]
    updated = call(
        client,
        "PUT",
        "/api/groups/" + reviewers["id"],
        {
            "kind": "部署",
            "name": group["name"],
            "leaders": group["leaders"],
            "members": [subject for subject in group["members"] if subject != "review-a"],
            "expected": group["generation"],
        },
    )
    compare("access-prior-lost", "access", "lead", "joint")
    login("owner", True)
    call(
        client,
        "PUT",
        "/api/groups/" + reviewers["id"],
        {
            "kind": "部署",
            "name": group["name"],
            "leaders": group["leaders"],
            "members": group["members"],
            "expected": updated["generation"],
        },
    )
    granted = compare("access-join", "access", "lead", "joint")
    assert granted["status"] == "承認済み"
    compare("access-closed", "access", "lead", "joint")
    assert validate(rows) == rows
    for bad in (rows[:-1], rows + [rows[0]]):
        with expected_error(ValueError, match="ケース"):
            validate(bad)
    wrong = deepcopy(rows)
    wrong[0]["allowed"] = not wrong[0]["allowed"]
    with expected_error(ValueError, match="期待"):
        validate(wrong)
    wrong = deepcopy(rows)
    wrong[0]["facts"].pop("members")
    with expected_error(ValueError, match="属性"):
        validate(wrong)
    request.node.user_properties.append(("parallel_observations96", json.dumps(rows, ensure_ascii=False)))


def test_native_cedar96(client, monkeypatch, request, expected_error):
    """Native旧新版と添付の固定版を別主体・現権限・実HTTP・監査行および不変原本から照合する。"""
    import base64
    from copy import deepcopy

    from packages.tools.testing.native_policy96 import CASES, validate
    from packages.tools.testing.storage_trace import object_snapshot, snapshot
    from tests.test_native_spreadsheets import approve, create, login, managed_workbook, payload

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    doc = create(client, restricted=True)
    document = doc["id"]
    path = f"/api/documents/{document}"
    old_body = payload(doc, managed_workbook(document, 2000))
    old_body["attachments"] = [{"name": "native-proof.txt", "data": base64.b64encode(b"old-native").decode()}]
    submitted = client.post(path + "/revisions", json=old_body)
    assert submitted.status_code == 201
    doc = approve(client, submitted.json())
    old = doc["published"]
    login("reader")
    made = client.post(path + "/access-requests")
    assert made.status_code == 201
    grant = made.json()
    login("lead")
    granted = client.post(
        "/api/access-requests/" + grant["id"] + "/votes", json={"expected": grant["generation"], "accept": True}
    )
    assert granted.status_code == 200
    grant = granted.json()
    login("owner")
    new_body = payload(doc, managed_workbook(document, 3000))
    new_body["attachments"] = [{"name": "native-proof.txt", "data": base64.b64encode(b"new-native").decode()}]
    submitted = client.post(path + "/revisions", json=new_body)
    assert submitted.status_code == 201
    pending = submitted.json()
    new = pending["draft"]
    assert old != new
    original = object_snapshot()
    rows = []

    def compare(label):
        actor, operation, which, status = CASES[label]
        key = old if which == "old" else new
        before = snapshot()
        target = before["doc", document][1]
        group = before["group", target["project"]][1]
        found = [
            row
            for (kind, _), (_, row) in before.items()
            if kind == "access" and row["author"] == actor and row["document"] == document
        ]
        facts = {
            "actor": actor,
            "members": sorted(set(group["leaders"] + group["members"])),
            "leaders": group["leaders"],
            "grant": {name: found[0][name] for name in ("author", "status", "epoch", "steps", "votes")}
            if found
            else None,
            "epoch": target["access_epoch"],
            "route": target["access_steps"],
            "published": target["published"],
            "selected": key,
            "released": any(
                row["kind"] == "公開" and row["document"] == document and row["revision"] == key
                for (kind, _), (_, row) in before.items()
                if kind == "audit"
            )
            and before["rev", key][1]["document"] == document,
        }
        login(actor)
        if operation == "native_archive":
            response = client.get(path + "/versions/" + key)
        elif operation == "native_attachment":
            response = client.get(path + "/attachments/native-proof.txt", params={"revision": key})
        else:
            response = client.get(path, params={"revision": key})
        assert response.status_code == status, (label, response.text)
        after = snapshot()
        changed = {pair for pair in before.keys() | after.keys() if before.get(pair) != after.get(pair)}
        assert original == object_snapshot()
        if status == 200:
            source = json.loads(original[key])
            if operation == "native_attachment":
                assert response.content == (b"old-native" if which == "old" else b"new-native")
                assert response.headers["cache-control"] == "private, no-store"
            else:
                result = response.json()
                assert result["id"] == key and result["spreadsheet"] == source["spreadsheet"]
                assert result["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] == (
                    2000 if which == "old" else 3000
                )
            [audit] = [pair for pair in changed if pair[0] == "audit"]
            record = after[audit][1]
            assert record["actor"] == actor and record["revision"] == key and record["document"] == document
            assert (
                record["kind"]
                == {"native_archive": "公開履歴閲覧", "native_attachment": "添付取得", "native_read": "閲覧"}[
                    operation
                ]
            )
            index = record["trace"].replace("-", "") + "/" + record["id"].removeprefix("y/")
            assert changed == {audit, ("audit-trace", index)}
            assert after["audit-trace", index][1]["event"] == record["id"]
        else:
            assert (
                not changed
                and "spreadsheet" not in response.json()
                and b"old-native" not in response.content
                and b"new-native" not in response.content
            )
        rows.append(
            {
                "case": label,
                "operation": operation,
                "revision": which,
                "status": status,
                "allowed": status == 200,
                "facts": facts,
                "changed": sorted(pair[0] for pair in changed),
                "objects_changed": False,
            }
        )

    for label in CASES:
        if label.startswith("before-"):
            compare(label)
    doc = approve(client, pending)
    assert doc["published"] == new and original == object_snapshot()
    for label in CASES:
        if label.startswith("after-"):
            compare(label)
    login("owner")
    revoked = client.post(
        "/api/access-requests/" + grant["id"] + "/revocation", json={"expected": grant["generation"]}
    )
    assert revoked.status_code == 200
    for label in CASES:
        if label.startswith("revoked-"):
            compare(label)
    login("owner")
    group = snapshot()["group", doc["project"]][1]
    removed = client.put(
        "/api/groups/" + doc["project"],
        json={
            "kind": "プロジェクト",
            "name": group["name"],
            "leaders": group["leaders"],
            "members": [],
            "expected": group["generation"],
        },
    )
    assert removed.status_code == 200
    for label in CASES:
        if label.startswith("removed-"):
            compare(label)
    assert validate(rows) == rows
    for bad in (rows[:-1], rows + [rows[0]]):
        with expected_error(ValueError, match="ケース"):
            validate(bad)
    wrong = deepcopy(rows)
    wrong[0]["changed"] = ["doc"]
    with expected_error(ValueError, match="確定行"):
        validate(wrong)
    wrong = deepcopy(rows)
    wrong[0]["facts"].pop("leaders")
    with expected_error(ValueError, match="確定属性"):
        validate(wrong)
    request.node.user_properties.append(("native_observations96", json.dumps(rows, ensure_ascii=False)))


@pytest.mark.parametrize("projection", ["shelf", "access-tasks"])
def test_approval_and_shelf_current_authority_handoff(client, monkeypatch, request, projection):
    """お気に入りと承認タスクの取得後に別要求で権限が失われた場合も旧主体への投影を返さない。"""
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    from fastapi import Request

    from packages.backend.src import activity
    from packages.database.src import store
    from tests.test_http_contracts import db_snapshot

    def identity(req: Request):
        subject = req.headers["X-Test-Actor"]
        return subject, False, False

    app.dependency_overrides[principal] = identity

    def call(actor, method, path, status=200, **kwargs):
        response = client.request(method, path, headers={"X-Test-Actor": actor}, **kwargs)
        assert response.status_code == status, response.text
        return response.json()

    with store.connect() as conn:
        assert conn.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
    # close the actual test connection after the journal setting commits
    conn.close()
    project = call(
        "owner",
        "POST",
        "/api/groups",
        201,
        json={
            "kind": "プロジェクト",
            "name": "独立認可試験",
            "leaders": ["owner", "reviewer"],
            "members": [],
        },
    )
    doc = call(
        "owner",
        "POST",
        "/api/documents",
        201,
        json={
            "project": project["id"],
            "steps": [],
            "request_access": True,
            "access_steps": ["project_leader"],
        },
    )
    url = "/api/documents/" + doc["id"]
    published = call(
        "owner",
        "POST",
        url + "/revisions",
        201,
        json={
            "expected": doc["sequence"],
            "title": "限定された原本題名",
            "sections": [{"heading": "手順", "text": "限定された原本本文"}],
        },
    )
    grant = call("reader", "POST", url + "/access-requests", 201)
    approved = call(
        "reviewer",
        "POST",
        "/api/access-requests/" + grant["id"] + "/votes",
        json={"expected": grant["generation"], "accept": True},
    )
    assert approved["status"] == "承認済み"
    assert call(
        "reader", "PUT", "/api/shelf/" + doc["id"], json={"action": "追加", "revision": published["published"]}
    ) == {"favorite": True}
    pending = call("applicant", "POST", url + "/access-requests", 201)
    assert pending["status"] == "承認待ち"

    if projection == "shelf":
        subject, route, params = "reader", "/api/shelf", {"kind": "お気に入り"}
        target, expected_field = doc["id"], "id"
        original = activity.shelf
        owner, member = activity, "shelf"

        def change():
            return call(
                "owner",
                "POST",
                "/api/access-requests/" + approved["id"] + "/revocation",
                json={"expected": approved["generation"]},
            )
    else:
        subject, route, params = "reviewer", "/api/access-requests", {}
        target, expected_field = pending["id"], "id"
        original = Wiki.access_requests
        owner, member = Wiki, "access_requests"

        def change():
            return call(
                "owner",
                "PUT",
                "/api/groups/" + project["id"],
                json={
                    "kind": project["kind"],
                    "name": project["name"],
                    "leaders": ["owner"],
                    "members": [],
                    "expected": project["generation"],
                },
            )

    def facts():
        with store.transaction() as db:
            current = db.get("doc", doc["id"])
            group = db.get("group", project["id"])
            access = db.get("access", approved["id"] if projection == "shelf" else pending["id"])
            # 独立期待は固定した試験の単段project_leader経路に限定し、製品の認可関数を使わない。
            assert current["access_steps"] == access["steps"] == ["project_leader"]
            assert access["document"] == doc["id"]
            if projection == "shelf":
                permitted = (
                    access["author"] == subject
                    and access["status"] == "承認済み"
                    and access["epoch"] == current.get("access_epoch", 0)
                    and access["votes"] == ["reviewer"]
                    and "reviewer" in group["leaders"]
                )
            else:
                permitted = (
                    subject != access["author"]
                    and access["status"] == "承認待ち"
                    and subject in group["leaders"]
                    and access["votes"] == []
                )
            return {
                "subject": subject,
                "leaders": group["leaders"],
                "grant": access["status"],
                "generation": access["generation"],
                "epoch": access["epoch"],
                "allowed": permitted,
            }

    before_facts = facts()
    assert before_facts["allowed"] is True
    visible = call(subject, "GET", route, params=params)
    assert any(row[expected_field] == target for row in visible)
    if projection == "access-tasks":
        assert next(row for row in visible if row["id"] == target)["can_vote"] is True
    entered, committed = Event(), Event()
    passes = []
    writer_snapshot = []
    receipt = {"projection": projection, "before": before_facts}

    def paused(*args, **kwargs):
        result = original(*args, **kwargs)
        passes.append([r[expected_field] for r in result])
        if len(passes) == 1:
            assert target in passes[0]
            entered.set()
            assert committed.wait(5)
        return result

    def writer():
        assert entered.wait(5)
        try:
            change()
            writer_snapshot.append(db_snapshot())
        finally:
            committed.set()

    before_rows = db_snapshot()
    with monkeypatch.context() as patch, ThreadPoolExecutor(max_workers=1) as pool:
        patch.setattr(owner, member, paused)
        future = pool.submit(writer)
        final = call(subject, "GET", route, params=params)
        future.result(timeout=10)
    after_facts = facts()
    assert after_facts["allowed"] is False and writer_snapshot[0] != before_rows
    assert all(row[expected_field] != target for row in final), (projection, final)
    assert len(passes) == 2 and target not in passes[-1]
    assert db_snapshot() == writer_snapshot[0]
    assert "限定された原本題名" not in json.dumps(final, ensure_ascii=False)
    assert call(subject, "GET", route, params=params) == final
    receipt.update(after=after_facts, rechecks=len(passes), status=200, reader_writes=0)
    request.node.user_properties.append(("authority_handoff308", json.dumps(receipt, ensure_ascii=False)))
