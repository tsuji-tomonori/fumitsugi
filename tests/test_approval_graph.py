import json
from pathlib import Path

import pytest

from packages.backend.src.api import app, principal
from packages.database.src.store import transaction


def login(actor, admin=False):
    app.dependency_overrides[principal] = lambda: (actor, False, admin)


def request(client, method, path, data=None, status=200, reason=None):
    response = client.request(method, path, json=data)
    assert response.status_code == status, reason or (path, response.json())
    return response.json()


def rows():
    with transaction() as db:
        return list(db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id"))


def snapshot(tmp_path):
    objects = Path(tmp_path / "objects")
    return rows(), {p.name: p.read_bytes() for p in objects.iterdir()} if objects.is_dir() else {}


def seed(client, monkeypatch):
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.delenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", raising=False)
    login("owner", True)
    project = request(
        client,
        "POST",
        "/api/groups",
        {"kind": "プロジェクト", "name": "承認対象", "leaders": ["owner"], "members": ["author2"]},
        201,
    )["id"]
    reviewers = request(
        client,
        "POST",
        "/api/groups",
        {"kind": "部署", "name": "審査担当", "leaders": ["lead"], "members": ["review-a", "review-b", "review-c"]},
        201,
    )
    condition = request(
        client,
        "POST",
        "/api/groups",
        {"kind": "部署", "name": "追加審査対象", "leaders": ["condition-lead"], "members": ["author2", "reader2"]},
        201,
    )["id"]
    return project, reviewers, condition


def graph(condition):
    return [
        {"id": "a", "assignee": "person/review-a"},
        {"id": "b", "assignee": "person/review-b"},
        {"id": "extra", "assignee": "person/review-c", "after": ["a"], "when_any": [condition]},
        {"id": "joint", "assignee": "person/lead", "after": ["extra", "b"]},
    ]


def encoded_plan(steps):
    return [json.loads(step.removeprefix("plan:")) for step in steps]


def plan_expected(key, condition_matched):
    root = {"id": "workflow/0", "assignee": "admin", "after": []}
    a = {"id": key + "/a", "assignee": "person/review-a", "after": [root["id"]]}
    b = {"id": key + "/b", "assignee": "person/review-b", "after": [root["id"]]}
    extra = {"id": key + "/extra", "assignee": "person/review-c", "after": [a["id"]]}
    joint = {
        "id": key + "/joint",
        "assignee": "person/lead",
        "after": [b["id"], extra["id"]] if condition_matched else [a["id"], b["id"]],
    }
    return [root, a, b, extra, joint] if condition_matched else [root, a, b, joint]


def new_published(client, project, title):
    created = request(client, "POST", "/api/documents", {"project": project}, 201)
    key = "/api/documents/" + created["id"]
    body = {"title": title, "sections": [{"heading": "節", "text": "初版"}], "expected": created["sequence"]}
    published = request(client, "POST", key + "/revisions", body, 201)
    assert published["published"] and published["draft"] is None
    return key, published


@pytest.mark.parametrize("first", ["a", "b"])
def test_parallel_publication_graph(client, monkeypatch, tmp_path, first):
    """公開承認は先行段階と適用条件を満たす担当者がどちらの順でも決定でき、合流まで公開版を切り替えない。"""
    project, reviewers, condition = seed(client, monkeypatch)
    login("owner")
    url, published = new_published(client, project, "対象文書")
    other_url, other = new_published(client, project, "他の文書")
    key = published["id"]
    stages = graph(condition)
    settings = {"expected": published["sequence"], "project": project, "steps": stages}
    before = snapshot(tmp_path)
    # 互換読取を確認するまでは新しい設定を有効にしない。
    request(client, "PUT", url + "/settings", settings, 409)
    assert snapshot(tmp_path) == before
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    for bad in (
        [{**stages[0], "after": ["b"]}, {**stages[1], "after": ["a"]}],
        [{**stages[0], "after": ["missing"]}],
        [stages[0], stages[0]],
        [{**stages[0], "assignee": "person/unknown"}],
        [{**stages[0], "when_any": [condition], "unless_any": [condition]}],
        [stages[0], "project_leader"],
    ):
        request(client, "PUT", url + "/settings", {**settings, "steps": bad}, 422)
        assert snapshot(tmp_path) == before
    invalid_self = [{"id": "self", "assignee": "person/owner"}]
    bad_settings = {"expected": other["sequence"], "project": project, "steps": invalid_self}
    trial = request(
        client, "POST", other_url + "/approval-preview", {"applicant": "owner", "settings": bad_settings}
    )
    assert trial["candidate"]["publication_blocked"] == [other["id"] + "/self"]
    blocked = request(client, "PUT", other_url + "/settings", bad_settings)
    before = snapshot(tmp_path)
    request(
        client,
        "POST",
        other_url + "/revisions",
        {
            "title": "自己判断だけの文書",
            "sections": [{"heading": "節", "text": "本文"}],
            "expected": blocked["sequence"],
        },
        422,
    )
    assert snapshot(tmp_path) == before
    request(client, "PUT", other_url + "/settings", {"project": project, "expected": blocked["sequence"]})
    login("owner", True)
    request(client, "PUT", "/api/approval-policy", {"steps": ["admin"]})
    trial_author2 = request(
        client, "POST", url + "/approval-preview", {"applicant": "author2", "settings": settings}
    )
    assert trial_author2["candidate"]["publication_graph"] == plan_expected(key, True)
    login("owner")
    updated = request(client, "PUT", url + "/settings", settings)
    trial = request(
        client,
        "POST",
        url + "/approval-preview",
        {
            "applicant": "owner",
            "settings": {
                **settings,
                "expected": updated["sequence"],
            },
        },
    )
    assert trial["candidate"]["publication_graph"] == plan_expected(key, False)
    assert all(step.startswith("stage:") for step in updated["steps"])
    body = {"title": "対象新版", "sections": [{"heading": "節", "text": "新版"}], "expected": updated["sequence"]}
    draft = request(client, "POST", url + "/revisions", body, 201)
    assert draft["published"] == published["published"] and draft["draft"]
    view = request(client, "GET", url + "?workspace=true")
    assert encoded_plan(view["publication_route"]) == plan_expected(key, False)
    stage_ids = {stage["id"].split("/")[-1]: stage["id"] for stage in plan_expected(key, False)}
    assert view["progress"]["stages"][0]["id"] == stage_ids["0"]
    assert view["progress"]["stages"][0]["status"] == "承認待ち"
    assert view["progress"]["stages"][1]["status"] == "未到達"

    def vote(subject, stage, version, status=200, admin=False, document=None, reason=None):
        login(subject, admin)
        data = {"revision": draft["draft"], "expected": version, "accept": True}
        if stage is not None:
            data["stage_id"] = stage
        return request(client, "POST", (document or url) + "/votes", data, status, reason)

    version = draft["sequence"]
    before = snapshot(tmp_path)
    vote("review-a", stage_ids["a"], version, 409, reason="[graph-before-root] 上位承認より先に投票できない")
    vote("admin-reviewer", None, version, 422, admin=True)
    vote("owner", stage_ids["0"], version, 403, admin=True)
    vote("review-b", other["id"] + "/b", version, 409)
    assert snapshot(tmp_path) == before
    gate = vote("admin-reviewer", stage_ids["0"], version, admin=True)
    version = gate["sequence"]
    login("review-a")
    progress = request(client, "GET", url + "?workspace=true")["progress"]
    assert {stage["id"] for stage in progress["stages"] if stage["status"] == "承認待ち"} == {
        stage_ids["a"],
        stage_ids["b"],
    }
    assert {stage["id"] for stage in progress["stages"] if stage["can_vote"]} == {stage_ids["a"]}
    before = snapshot(tmp_path)
    vote("lead", stage_ids["joint"], version, 409)
    vote("review-c", key + "/extra", version, 409)
    vote("review-b", stage_ids["a"], version, 403)
    assert snapshot(tmp_path) == before

    second = "a" if first == "b" else "b"
    one = vote("review-" + first, stage_ids[first], version)
    before = snapshot(tmp_path)
    vote("review-" + second, stage_ids[second], version, 409)
    vote("review-" + first, stage_ids[first], one["sequence"], 409)
    vote("lead", stage_ids["joint"], one["sequence"], 409)
    assert snapshot(tmp_path) == before
    two = vote("review-" + second, stage_ids[second], one["sequence"])
    login("reader")
    assert request(client, "GET", url)["id"] == published["published"]
    assert request(client, "GET", other_url)["id"] == other["published"]
    result = vote("lead", stage_ids["joint"], two["sequence"])
    assert result["published"] == draft["draft"] and result["draft"] is None
    with transaction() as db:
        record = db.get("rev", draft["draft"])
        assert record["vote_stages"] == [stage_ids[v] for v in ("0", first, second, "joint")]
        assert record["votes"] == ["admin-reviewer", "review-" + first, "review-" + second, "lead"]
        assert db.get("doc", other["id"])["published"] == other["published"]
        assert db.get("group", reviewers["id"])["leaders"] == ["lead"]

    login("owner")
    draft = request(client, "POST", url + "/revisions", {**body, "expected": result["sequence"]}, 201)
    head = vote("admin-reviewer", stage_ids["0"], draft["sequence"], admin=True)
    # 片方が差し戻すと別の準備済み段階も確定できず、現行版が維持される。
    login("review-a")
    rejected = request(
        client,
        "POST",
        url + "/votes",
        {
            "revision": draft["draft"],
            "expected": head["sequence"],
            "stage_id": stage_ids["a"],
            "accept": False,
            "reason": "追加確認",
        },
    )
    assert rejected["published"] == result["published"] and rejected["draft"] is None
    before = snapshot(tmp_path)
    vote("review-b", stage_ids["b"], rejected["sequence"], 409)
    assert snapshot(tmp_path) == before
    with transaction() as db:
        old = db.get("rev", draft["draft"])
        assert old["status"] == "差戻し" and old["rejected_stage"] == stage_ids["a"]

    login("owner")
    draft = request(client, "POST", url + "/revisions", {**body, "expected": rejected["sequence"]}, 201)
    gate = vote("admin-reviewer", stage_ids["0"], draft["sequence"], admin=True)
    first_vote = vote("review-a", stage_ids["a"], gate["sequence"])
    login("owner", True)
    request(
        client,
        "PUT",
        "/api/groups/" + reviewers["id"],
        {
            "expected": reviewers["generation"],
            "kind": "部署",
            "name": "審査担当",
            "leaders": ["lead"],
            "members": ["review-b", "review-c"],
        },
    )
    before = snapshot(tmp_path)
    vote("review-b", stage_ids["b"], first_vote["sequence"], 409)
    assert snapshot(tmp_path) == before
    login("reader")
    assert request(client, "GET", url)["id"] == result["published"]


@pytest.mark.parametrize("first", ["a", "b"])
def test_parallel_access_graph(client, monkeypatch, tmp_path, first):
    """閲覧承認は並列段階と条件付き段階の全決定を待ち、担当資格の喪失・再送・別文書の干渉を拒む。"""
    project, reviewers, condition = seed(client, monkeypatch)
    login("owner")
    url, published = new_published(client, project, "閲覧文書")
    other_url, other = new_published(client, project, "別閲覧文書")
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    login("owner", True)
    request(client, "PUT", "/api/approval-policy", {"access_steps": ["admin"]})
    login("owner")
    for resource, current in ((url, published), (other_url, other)):
        request(
            client,
            "PUT",
            resource + "/settings",
            {
                "project": project,
                "expected": current["sequence"],
                "request_access": True,
                "access_steps": graph(condition),
            },
        )
    login("reader2")
    pending = request(client, "POST", url + "/access-requests", {}, 201)
    foreign = request(client, "POST", other_url + "/access-requests", {}, 201)
    assert encoded_plan(pending["steps"]) == plan_expected(published["id"], True)
    ids = {stage["id"].split("/")[-1]: stage["id"] for stage in plan_expected(published["id"], True)}
    endpoint = "/api/access-requests/" + pending["id"] + "/votes"

    def vote(subject, name, expected, status=200, admin=False, path=endpoint, reason=None):
        login(subject, admin)
        return request(
            client, "POST", path, {"expected": expected, "stage_id": ids[name], "accept": True}, status, reason
        )

    before = snapshot(tmp_path)
    vote("review-a", "a", pending["generation"], 409)
    vote("reader2", "0", pending["generation"], 403, admin=True)
    assert snapshot(tmp_path) == before
    approved = vote("admin-reviewer", "0", pending["generation"], admin=True)
    second = "a" if first == "b" else "b"
    # 別文書の段階IDを同じ利用者の別申請に送っても選択できない。
    before = snapshot(tmp_path)
    vote(
        "review-" + first,
        first,
        foreign["generation"],
        409,
        path="/api/access-requests/" + foreign["id"] + "/votes",
    )
    assert snapshot(tmp_path) == before
    one = vote("review-" + first, first, approved["generation"])
    before = snapshot(tmp_path)
    vote("lead", "joint", one["generation"], 409)
    vote("review-" + first, first, one["generation"], 409)
    vote("review-" + second, second, approved["generation"], 409)
    if first == "b":
        vote("review-c", "extra", one["generation"], 409)
    assert snapshot(tmp_path) == before
    two = vote("review-" + second, second, one["generation"])
    login("reader2")
    request(client, "GET", url, status=404)
    extra = vote("review-c", "extra", two["generation"])
    result = vote("lead", "joint", extra["generation"])
    assert result["status"] == "承認済み"
    assert result["vote_stages"] == [ids[v] for v in ("0", first, second, "extra", "joint")]
    login("reader2")
    assert request(client, "GET", url)["id"] == published["published"]
    request(client, "GET", other_url, status=404)

    # 審査を途中で終えた別申請について、既承認者の資格喪失を再検査する。
    login("reader1")
    remaining = request(client, "POST", url + "/access-requests", {}, 201)
    assert encoded_plan(remaining["steps"]) == plan_expected(published["id"], False)
    remaining_endpoint = "/api/access-requests/" + remaining["id"] + "/votes"
    gate = vote("admin-reviewer", "0", remaining["generation"], admin=True, path=remaining_endpoint)
    first_vote = vote("review-a", "a", gate["generation"], path=remaining_endpoint)
    login("owner", True)
    request(
        client,
        "PUT",
        "/api/groups/" + reviewers["id"],
        {
            "expected": reviewers["generation"],
            "kind": "部署",
            "name": "審査担当",
            "leaders": ["lead"],
            "members": ["review-b", "review-c"],
        },
    )
    before = snapshot(tmp_path)
    vote(
        "review-b",
        "b",
        first_vote["generation"],
        409,
        path=remaining_endpoint,
        reason="[graph-prior-eligibility] 承認済み担当者の資格喪失後は合流できない",
    )
    assert snapshot(tmp_path) == before
    login("reader1")
    task = next(row for row in request(client, "GET", "/api/access-requests") if row["id"] == remaining["id"])
    assert task["status"] == "再申請が必要"
    with transaction() as db:
        assert db.get("access", foreign["id"])["votes"] == []
        assert db.get("access", remaining["id"])["vote_stages"] == [ids["0"], ids["a"]]
