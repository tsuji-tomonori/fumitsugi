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
    # 段階の適用条件から参照中の組織を、使用していない組織として削除させない。
    login("owner", True)
    command = {"action": "削除", "target": condition}
    before = snapshot(tmp_path)
    impact = request(client, "POST", "/api/organization-changes/preview", command)
    assert impact["references"] == 1
    request(client, "POST", "/api/organization-changes", {"change": command, "receipt": impact["receipt"]}, 409)
    assert snapshot(tmp_path) == before
    login("owner")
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
    restricted = request(
        client,
        "POST",
        "/api/groups",
        {
            "kind": "部署",
            "name": "承認済の担当を除く閲覧範囲",
            "leaders": ["owner"],
            "members": ["admin-reviewer", "review-b", "lead"],
        },
        201,
    )
    # 担当資格が残っていても閲覧範囲から外れた既承認者を合流判定に使わない。
    changed = request(
        client,
        "PUT",
        url + "/settings",
        {
            "project": project,
            "expected": first_vote["sequence"],
            "steps": updated["steps"],
            "viewers": [restricted["id"]],
        },
    )
    before = snapshot(tmp_path)
    vote("review-b", stage_ids["b"], changed["sequence"], 409, reason="[graph-prior-audience]")
    assert snapshot(tmp_path) == before
    login("owner", True)
    restored = request(
        client,
        "PUT",
        url + "/settings",
        {"project": project, "expected": changed["sequence"], "steps": updated["steps"]},
    )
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
    vote("review-b", stage_ids["b"], restored["sequence"], 409)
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


@pytest.mark.parametrize("first", ["a", "b"])
def test_joint_graph_native_off_transition(client, monkeypatch, tmp_path, first):
    """両機能を停止しても表付き公開版と承認中の原本を保持し、旧クライアントによる表の消失・段階の省略・権限の早期付与を拒む。"""
    from packages.backend.src.spreadsheet import Workbook
    from tests.test_native_spreadsheets import managed_workbook, payload

    project, _, _ = seed(client, monkeypatch)
    monkeypatch.delenv("FUMITSUGI_SOURCE_SHA", raising=False)
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    created = request(client, "POST", "/api/documents", {"project": project}, 201)
    key = created["id"]
    url = "/api/documents/" + key
    old_book = managed_workbook(key, 2000)
    new_book = managed_workbook(key, 4000)
    old_canonical = Workbook.model_validate(old_book).model_dump()
    new_canonical = Workbook.model_validate(new_book).model_dump()
    from packages.backend.src.native_review import derivation_receipt

    markers = payload(created, old_book)["sections"]
    assert markers == payload(created, new_book)["sections"]
    body = {"title": "表付き文書", "sections": [{"heading": "明細", "text": markers[0]["text"]}]}
    assert len(old_canonical["tables"]) == len(new_canonical["tables"]) == 2
    assert len(old_canonical["chart_views"]) == len(new_canonical["chart_views"]) == 2
    published = request(
        client, "POST", url + "/revisions", {**body, "expected": created["sequence"], "spreadsheet": old_book}, 201
    )
    stages = [
        {"id": "a", "assignee": "person/review-a"},
        {"id": "b", "assignee": "person/review-b"},
        {"id": "joint", "assignee": "person/lead", "after": ["a", "b"]},
    ]
    configured = request(
        client,
        "PUT",
        url + "/settings",
        {
            "expected": published["sequence"],
            "project": project,
            "steps": stages,
            "access_steps": stages,
            "request_access": True,
        },
    )
    draft = request(
        client,
        "POST",
        url + "/revisions",
        {**body, "expected": configured["sequence"], "spreadsheet": new_book},
        201,
    )
    old_id, new_id = published["published"], draft["draft"]
    assert draft["published"] == old_id and new_id != old_id
    assert request(client, "GET", url)["spreadsheet"] == old_canonical
    assert request(client, "GET", url + "?workspace=true")["spreadsheet"] == new_canonical
    login("reader")
    request(client, "GET", url, status=404)
    access = request(client, "POST", url + "/access-requests", {}, 201)
    stage_ids = [key + "/" + stage["id"] for stage in stages]
    assert [stage["id"] for stage in encoded_plan(access["steps"])] == stage_ids
    old_file, new_file = [tmp_path / "objects" / rev for rev in (old_id, new_id)]
    original_bytes = old_file.read_bytes(), new_file.read_bytes()
    with transaction() as db:
        before_digests = [db.get("rev", rev)["spreadsheet_digest"] for rev in (old_id, new_id)]
        before_derivations = [db.get("rev", rev)["native_derivation"] for rev in (old_id, new_id)]
    assert before_digests[0] != before_digests[1]
    assert before_derivations == [derivation_receipt(old_canonical), derivation_receipt(new_canonical)]
    assert before_derivations[0] != before_derivations[1]
    assert [json.loads(raw)["native_derivation"] for raw in original_bytes] == before_derivations

    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "0")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "0")
    login("owner")
    assert request(client, "GET", "/api/me") == {"subject": "owner", "auditor": False, "admin": False}
    workspace = request(client, "GET", url + "?workspace=true")
    assert workspace["spreadsheet"] == new_canonical and workspace["id"] == new_id
    assert request(client, "GET", url)["spreadsheet"] == old_canonical
    before = snapshot(tmp_path)
    request(
        client,
        "PUT",
        url + "/settings",
        {
            "expected": draft["sequence"],
            "project": project,
            "steps": configured["steps"],
            "access_steps": configured["access_steps"],
            "request_access": True,
        },
        409,
    )
    assert snapshot(tmp_path) == before
    login("review-a")
    request(
        client,
        "POST",
        url + "/votes",
        {"revision": new_id, "expected": draft["sequence"], "accept": True},
        422,
    )
    endpoint = "/api/access-requests/" + access["id"] + "/votes"
    request(client, "POST", endpoint, {"expected": access["generation"], "accept": True}, 422)
    assert snapshot(tmp_path) == before

    second = "b" if first == "a" else "a"

    def publication_vote(name, current, status=200):
        login("lead" if name == "joint" else "review-" + name)
        return request(
            client,
            "POST",
            url + "/votes",
            {
                "revision": new_id,
                "expected": current["sequence"],
                "stage_id": key + "/" + name,
                "accept": True,
            },
            status,
        )

    for name in (first, second):
        draft = publication_vote(name, draft)
        assert draft["published"] == old_id and draft["draft"] == new_id
        login("owner")
        observed = request(client, "GET", url)
        assert observed["id"] == old_id and observed["spreadsheet"] == old_canonical
        if name == first:
            before = snapshot(tmp_path)
            publication_vote("joint", draft, 409)
            assert snapshot(tmp_path) == before
    finalized = publication_vote("joint", draft)
    assert finalized["published"] == new_id and finalized["draft"] is None
    login("owner")
    # 承認中でない場合にも旧クライアントによる表の暗黙削除を拒む。
    before = snapshot(tmp_path)
    request(
        client,
        "POST",
        url + "/revisions",
        {
            **body,
            "sections": [{"heading": "明細", "text": "旧端末による本文のみの更新"}],
            "expected": finalized["sequence"],
        },
        409,
        reason="[joint-old-client-native] 旧クライアントは表を消せない",
    )
    request(
        client,
        "POST",
        url + "/revisions",
        {**body, "expected": finalized["sequence"], "spreadsheet": old_book},
        409,
    )
    assert snapshot(tmp_path) == before

    def access_vote(name, current, status=200):
        login("lead" if name == "joint" else "review-" + name)
        return request(
            client,
            "POST",
            endpoint,
            {
                "expected": current["generation"],
                "stage_id": key + "/" + name,
                "accept": True,
            },
            status,
        )

    for name in (second, first):
        access = access_vote(name, access)
        login("reader")
        request(client, "GET", url, status=404)
        if name == second:
            before = snapshot(tmp_path)
            access_vote("joint", access, 409)
            assert snapshot(tmp_path) == before
    access = access_vote("joint", access)
    assert access["status"] == "承認済み"
    login("reader")
    latest = request(client, "GET", url)
    assert latest["id"] == new_id and latest["spreadsheet"] == new_canonical
    assert latest["spreadsheet"]["tables"][0]["sheets"][0]["cells"][2]["result"]["value"] == 4000
    with transaction() as db:
        assert db.get("rev", new_id)["vote_stages"] == [key + "/" + name for name in (first, second, "joint")]
        assert db.get("access", access["id"])["vote_stages"] == [
            key + "/" + name for name in (second, first, "joint")
        ]
        assert [db.get("rev", rev)["spreadsheet_digest"] for rev in (old_id, new_id)] == before_digests
        assert [db.get("rev", rev)["native_derivation"] for rev in (old_id, new_id)] == before_derivations
        assert db.get("doc", key)["published"] == new_id
    assert (old_file.read_bytes(), new_file.read_bytes()) == original_bytes


def test_joint_off_native_layout_reader(client, monkeypatch, tmp_path):
    """複数シートの新形式を両機能停止後も読み、版・式・集計・グラフ・非表示・権限を保ち暗黙の変更を拒む。"""
    from copy import deepcopy

    from packages.backend.src import native_evidence
    from packages.backend.src.native_review import derivation_receipt
    from packages.backend.src.spreadsheet import Workbook
    from packages.model.src import spreadsheet_chart as charts
    from packages.model.src import spreadsheet_layout as layout
    from packages.model.src import spreadsheet_pivot as pivots
    from tests.test_native_sheets import cross_pivot_chart, select_sheet
    from tests.test_native_spreadsheets import payload

    project, _, _ = seed(client, monkeypatch)
    monkeypatch.delenv("FUMITSUGI_SOURCE_SHA", raising=False)
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    created = request(client, "POST", "/api/documents", {"project": project}, 201)
    key = created["id"]
    url = "/api/documents/" + key
    grid, source, target, old_book = cross_pivot_chart(key)
    old_book = deepcopy(old_book)
    old_canonical = Workbook.model_validate(old_book).model_dump()
    old = request(client, "POST", url + "/revisions", payload(created, old_book), 201)
    assert old["published"] and not old["draft"]
    stages = [
        {"id": "a", "assignee": "person/review-a"},
        {"id": "b", "assignee": "person/review-b"},
        {"id": "join", "assignee": "person/lead", "after": ["a", "b"]},
    ]
    configured = request(
        client,
        "PUT",
        url + "/settings",
        {
            "expected": old["sequence"],
            "project": project,
            "steps": stages,
            "request_access": True,
            "access_steps": stages,
        },
    )
    select_sheet(grid, source)
    grid.select(1, 1)
    grid.write("40", kind="number")
    grid.sheet_hide(True)
    new_book = deepcopy(old_book)
    new_book["tables"][0] = grid.table
    new_canonical = Workbook.model_validate(new_book).model_dump()
    draft = request(client, "POST", url + "/revisions", payload(configured, new_book), 201)
    revisions = [old["published"], draft["draft"]]
    assert draft["published"] == revisions[0] and revisions[0] != revisions[1]
    paths = [tmp_path / "objects" / i for i in revisions]
    originals = [p.read_bytes() for p in paths]
    receipts = [derivation_receipt(book) for book in (old_canonical, new_canonical)]
    with transaction() as db:
        digests = [db.get("rev", i)["spreadsheet_digest"] for i in revisions]
        assert [db.get("rev", i)["native_derivation"] for i in revisions] == receipts
    assert digests[0] != digests[1] and receipts[0] != receipts[1]
    assert [json.loads(raw)["native_derivation"] for raw in originals] == receipts
    login("reader")
    access = request(client, "POST", url + "/access-requests", {}, 201)
    request(client, "GET", url, status=404)

    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "0")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "0")
    login("owner")
    assert request(client, "GET", "/api/me") == {"subject": "owner", "auditor": False, "admin": False}

    def check_layout(response, which, amount, hidden):
        book = response["spreadsheet"]
        assert response["id"] == revisions[which]
        assert book == [old_canonical, new_canonical][which]
        table = book["tables"][0]
        assert table["layout_version"] == 1 and len(table["sheets"]) == 2
        assert layout.sheet(table, source).get("hidden", False) is hidden
        assert {s["id"] for s in table["sheets"]} == {source, target}
        sheet = layout.sheet(table, target)
        assert sheet["cells"][0]["formula"] == "=SUM('明細 1'!'明細 範囲')"
        assert sheet["cells"][0]["result"]["value"] == amount + 20
        pivot = pivots.compute(sheet, sheet["pivot_views"][0], table)
        assert pivot["matrix"][-1][1]["value"] == amount + 20
        chart = charts.compute(book, book["chart_views"][0])
        assert [row["values"] for row in chart["items"]] == [[amount], [20]]
        projections = list(native_evidence.projections(book))
        derived = [row["native"] for row in projections if row["native"]["kind"] in {"pivot", "chart"}]
        if hidden:
            assert not derived and all(row["native"]["sheet"] != source for row in projections)
        else:
            assert {row["kind"] for row in derived} == {"pivot", "chart"}
            assert all(row["source_sheet"] == source for row in derived)

    check_layout(request(client, "GET", url), 0, 10, False)
    check_layout(request(client, "GET", url + "?workspace=true"), 1, 40, True)

    def approve(stage, current):
        login("lead" if stage == "join" else "review-" + stage)
        return request(
            client,
            "POST",
            url + "/votes",
            {
                "revision": revisions[1],
                "expected": current["sequence"],
                "accept": True,
                "stage_id": key + "/" + stage,
            },
        )

    for stage in ("a", "b"):
        draft = approve(stage, draft)
        assert draft["published"] == revisions[0]
        login("owner")
        check_layout(request(client, "GET", url), 0, 10, False)
    final = approve("join", draft)
    assert final["published"] == revisions[1] and final["draft"] is None
    login("owner")
    check_layout(request(client, "GET", url), 1, 40, True)
    check_layout(request(client, "GET", url + "/versions/" + revisions[0]), 0, 10, False)
    before = snapshot(tmp_path)
    request(client, "POST", url + "/revisions", payload(final), 409)
    request(client, "POST", url + "/revisions", payload(final, old_book), 409)
    assert snapshot(tmp_path) == before
    for stage in ("b", "a", "join"):
        login("lead" if stage == "join" else "review-" + stage)
        access = request(
            client,
            "POST",
            "/api/access-requests/" + access["id"] + "/votes",
            {
                "expected": access["generation"],
                "accept": True,
                "stage_id": key + "/" + stage,
            },
        )
        login("reader")
        if stage != "join":
            request(client, "GET", url, status=404)
    assert access["status"] == "承認済み"
    check_layout(request(client, "GET", url), 1, 40, True)
    before = snapshot(tmp_path)
    request(client, "GET", url + "/versions/" + revisions[0], status=403)
    request(client, "POST", url + "/revisions", payload(final, new_book), 403)
    login("outsider")
    request(client, "GET", url, status=404)
    assert snapshot(tmp_path) == before
    with transaction() as db:
        assert db.get("doc", key)["published"] == revisions[1]
        assert [db.get("rev", i)["spreadsheet_digest"] for i in revisions] == digests
        assert [db.get("rev", i)["native_derivation"] for i in revisions] == receipts
    assert [p.read_bytes() for p in paths] == originals


@pytest.mark.parametrize("structured", [False, True])
@pytest.mark.parametrize("channel", ["publication", "access"])
@pytest.mark.parametrize(
    "scenario",
    [
        "stop-unvoted-negative",
        "stop-unvoted-positive",
        "stop-voted-negative",
        "stop-completed",
        "move-unvoted-negative",
        "move-voted-negative",
        "move-positive",
    ],
)
def test_suspension_graph_and_legacy_routes(client, monkeypatch, tmp_path, structured, channel, scenario):
    """順次とDAGの停止・移管後の既投票と未投票を照合し、残る担当者による正当な承認だけを認める。"""
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    login("owner", True)

    def organization(name, kind="部署", leaders=None, members=None, **extra):
        return request(
            client,
            "POST",
            "/api/groups",
            {
                "kind": kind,
                "name": name,
                "leaders": leaders or ["owner"],
                "members": members or [],
                **extra,
            },
            201,
        )

    positive = scenario.endswith("positive")
    moving = scenario.startswith("move")
    stopped = "review-b" if "voted-negative" in scenario and "unvoted" not in scenario else "review-a"
    alternate = scenario == "stop-unvoted-positive"
    reviewers = organization(
        "審査担当",
        leaders=["review-a", "review-alt"] if alternate else ["review-lead"],
        members=["review-a", "review-b", "review-c", "review-alt"],
    )
    audience = organization(
        "移管後の閲覧対象",
        members=[
            person
            for person in ("reader", "review-a", "review-b", "review-c", "review-alt")
            if positive or person != stopped
        ],
    )
    old_parent = organization("移管前")
    new_parent = organization("移管後", viewers=[audience["id"]])
    project = organization("文書", kind="プロジェクト", parent=old_parent["id"])
    login(stopped)
    request(client, "PUT", "/api/profile", {"name": "合成・停止対象", "display_name": "合成", "expected": 0})
    login("owner", True)
    url, published = new_published(client, project["id"], "停止または移管前")
    a = reviewers["id"] if alternate else "person/review-a"
    roles = {"a": a, "b": "person/review-b", "c": "person/review-c"}
    # DAGのbをaより先に承認する。順次でも実業務上同じb→a→cの並びで比較する。
    steps = (
        [{"id": name, "assignee": roles[name]} for name in ("a", "b", "c")]
        if structured
        else [roles[name] for name in ("b", "a", "c")]
    )
    settings = {"expected": published["sequence"], "project": project["id"]}
    settings["steps" if channel == "publication" else "access_steps"] = steps
    configured = request(client, "PUT", url + "/settings", settings)
    revision = None
    if channel == "publication":
        revision = request(
            client,
            "POST",
            url + "/revisions",
            {
                "expected": configured["sequence"],
                "title": "確認中の新版",
                "sections": [{"heading": "節", "text": "新版"}],
            },
            201,
        )
        current = revision
        endpoint = url + "/votes"
    else:
        login("reader")
        current = request(client, "POST", url + "/access-requests", {}, 201)
        endpoint = "/api/access-requests/" + current["id"] + "/votes"

    def vote(actor, name, item, status=200):
        login(actor)
        body = {"expected": item["sequence" if channel == "publication" else "generation"], "accept": True}
        if channel == "publication":
            body["revision"] = revision["draft"]
        if structured:
            body["stage_id"] = published["id"] + "/" + name
        return request(client, "POST", endpoint, body, status)

    first = vote("review-b", "b", current)
    finished = None
    if scenario == "stop-completed":
        second = vote("review-a", "a", first)
        finished = vote("review-c", "c", second)
        login("reader")
        assert request(client, "GET", url)["id"] == (
            revision["draft"] if channel == "publication" else published["published"]
        )
    login("owner", True)
    if moving:
        change = {"action": "移管", "target": project["id"], "parent": new_parent["id"]}
    else:
        change = {"action": "利用停止", "target": stopped}
    impact = request(client, "POST", "/api/organization-changes/preview", change)
    if not moving:
        if finished is not None:
            if channel == "publication":
                assert published["id"] not in impact["reviews"]
            else:
                assert current["id"] in impact["grants"] and current["id"] not in impact["pending"]
        elif channel == "publication":
            assert published["id"] in impact["reviews"]
        else:
            assert current["id"] in impact["pending"]
    else:
        assert published["id"] in impact["documents"]
    event = request(client, "POST", "/api/organization-changes", {"change": change, "receipt": impact["receipt"]})
    assert event["impact"] == impact and event["actor"] == "owner"
    assert (
        request(client, "POST", "/api/organization-changes", {"change": change, "receipt": impact["receipt"]})
        == event
    )

    if finished is not None:
        login("reader")
        if channel == "publication":
            # 既に確定した公開版を停止者の以前の票で巻き戻さない。
            assert request(client, "GET", url)["id"] == finished["published"]
        else:
            # 現在の閲覧権は既投票者の停止により失効する。
            request(client, "GET", url, status=404)
            progress = next(
                row for row in request(client, "GET", "/api/access-requests") if row["id"] == finished["id"]
            )
            assert progress["status"] == "再申請が必要"
            with transaction() as db:
                assert db.get("access", finished["id"])["votes"] == finished["votes"]
        return

    if channel == "publication":
        workspace = request(client, "GET", url + "?workspace=true")
        current = workspace["settings"]
        progress = workspace["progress"]
    else:
        login("reader")
        progress = next(row for row in request(client, "GET", "/api/access-requests") if row["id"] == first["id"])
        current = progress

    if moving:
        # 旧読込の世代か旧アクセス承認を再利用できない。
        before = snapshot(tmp_path)
        vote("review-c", "c", first, status=409)
        assert snapshot(tmp_path) == before
    if not positive or (moving and channel == "access"):
        assert progress["status"] == "再申請が必要"
        before = snapshot(tmp_path)
        vote("review-c", "c", current, status=409)
        assert snapshot(tmp_path) == before
        login("reader")
        if channel == "publication":
            assert request(client, "GET", url)["id"] == published["published"]
        else:
            request(client, "GET", url, status=404)
        if not positive:
            return
        # 移管後の閲覧には新しい申請が必要。保存された旧票は引き継がない。
        current = request(client, "POST", url + "/access-requests", {}, 201)
        assert current["generation"] > first["generation"] and current["votes"] == []
        current = vote("review-b", "b", current)

    assert progress["status"] == ("再申請が必要" if moving and channel == "access" else "承認待ち")
    actor = "review-alt" if alternate else "review-a"
    second = vote(actor, "a", current)
    login("reader")
    if channel == "publication":
        assert request(client, "GET", url)["id"] == published["published"]
    else:
        request(client, "GET", url, status=404)
    final = vote("review-c", "c", second)
    login("reader")
    if channel == "publication":
        assert final["published"] == revision["draft"]
        assert request(client, "GET", url)["id"] == revision["draft"]
    else:
        assert final["status"] == "承認済み"
        assert request(client, "GET", url)["id"] == published["published"]
    with transaction() as db:
        assert db.get("org-audit", event["id"]) == event
        if structured:
            kind, key = ("rev", revision["draft"]) if channel == "publication" else ("access", current["id"])
            record = db.get(kind, key)
            assert record["vote_stages"] == [published["id"] + "/" + name for name in ("b", "a", "c")]
            assert record["votes"] == ["review-b", actor, "review-c"]


@pytest.mark.parametrize("channel", ["publication", "access"])
def test_parallel_same_generation_requests(client, monkeypatch, tmp_path, channel):
    """同じ世代の二つの並列段階を同時送信しても一票だけが確定し、再試行と別文書を分離して全段階後だけ公開・閲覧を許可する。"""
    import asyncio
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier, Lock

    from packages.database.src import store
    from tests.test_governance import session111

    project, _, condition = seed(client, monkeypatch)
    login("owner")
    documents = [new_published(client, project, title) for title in ("対象同時承認", "別文書同時承認")]
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    stages = graph(condition)
    requests = []
    for url, published in documents:
        settings = {"project": project, "expected": published["sequence"]}
        if channel == "publication":
            settings["steps"] = stages
        else:
            settings.update(request_access=True, access_steps=stages)
        configured = request(client, "PUT", url + "/settings", settings)
        if channel == "publication":
            state = request(
                client,
                "POST",
                url + "/revisions",
                {
                    "title": "新版",
                    "sections": [{"heading": "節", "text": "保持する新版"}],
                    "expected": configured["sequence"],
                },
                201,
            )
            requests.append((url + "/votes", state["draft"], state["sequence"]))
        else:
            login("reader1")
            state = request(client, "POST", url + "/access-requests", {}, 201)
            requests.append(("/api/access-requests/" + state["id"] + "/votes", state["id"], state["generation"]))
            login("owner")
    app.dependency_overrides.pop(principal, None)
    originals = snapshot(tmp_path)
    kind = "rev" if channel == "publication" else "access"
    operation = "承認" if channel == "publication" else "閲覧承認"
    generation_key = "sequence" if channel == "publication" else "generation"

    def body(index, stage, expected):
        result = {"accept": True, "stage_id": documents[index][1]["id"] + "/" + stage, "expected": expected}
        if channel == "publication":
            result["revision"] = requests[index][1]
        return result

    def cast(index, stage, expected):
        actor = "lead" if stage == "joint" else "review-" + stage
        loop = asyncio.new_event_loop()
        try:
            asyncio.set_event_loop(loop)
            status, received, _ = session111(
                actor, requests[index][0], method="POST", body=body(index, stage, expected)
            )
            return status, received
        finally:
            asyncio.set_event_loop(None)
            loop.close()

    def simultaneous(*calls):
        # 二つのHTTP入口がDB接続まで実際に到達した後、SQLiteのトランザクション競合へ進める。
        barrier, lock = Barrier(len(calls), timeout=8), Lock()
        connected = []
        connect = store.connect

        def synchronized(*args, **kwargs):
            with lock:
                connected.append(True)
            barrier.wait()
            return connect(*args, **kwargs)

        with monkeypatch.context() as patch, ThreadPoolExecutor(max_workers=len(calls)) as pool:
            patch.setattr(store, "connect", synchronized)
            jobs = [pool.submit(cast, *args) for args in calls]
            results = [job.result(timeout=15) for job in jobs]
        assert len(connected) == len(calls)
        return results

    def readback(index):
        doc_id = documents[index][1]["id"]
        with transaction() as db:
            record = db.get(kind, requests[index][1])
            doc = db.get("doc", doc_id)
            audit = [row for row in db.rows("audit") if row["document"] == doc_id and row["kind"] == operation]
        return record, doc, audit

    def unchanged_public(index):
        url, previous = documents[index]
        status, received, _ = session111("reader1", url)
        if channel == "publication":
            assert (status, received["id"]) == (200, previous["published"])
        else:
            assert status == 404

    old_version = requests[0][2]
    assert cast(0, "joint", old_version)[0] == 409 and snapshot(tmp_path) == originals
    before_other = readback(1)
    results = simultaneous((0, "a", old_version), (0, "b", old_version))
    assert sorted(status for status, _ in results) == [200, 409]
    winner = "a" if results[0][0] == 200 else "b"
    loser = "b" if winner == "a" else "a"
    accepted = results[0 if winner == "a" else 1][1]
    assert accepted[generation_key] == old_version + 1
    record, doc_state, audit = readback(0)
    assert record["votes"] == ["review-" + winner]
    assert record["vote_stages"] == [body(0, winner, old_version)["stage_id"]]
    assert [row["actor"] for row in audit] == ["review-" + winner]
    assert readback(1) == before_other
    assert doc_state["published"] == documents[0][1]["published"]
    assert snapshot(tmp_path)[1] == originals[1]
    unchanged_public(0)

    before = snapshot(tmp_path)
    assert cast(0, "joint", old_version + 1)[0] == 409
    assert cast(0, winner, old_version + 1)[0] == 409
    assert snapshot(tmp_path) == before

    # 別文書の段階と失敗した段階を最新世代で同時に再試行する。両文書に混線はない。
    results = simultaneous((0, loser, old_version + 1), (1, "a", requests[1][2]))
    assert [status for status, _ in results] == [200, 200]
    assert results[0][1][generation_key] == old_version + 2
    assert results[1][1][generation_key] == requests[1][2] + 1
    record, doc_state, audit = readback(0)
    assert record["vote_stages"] == [body(0, name, old_version)["stage_id"] for name in (winner, loser)]
    assert record["votes"] == ["review-" + winner, "review-" + loser]
    assert {row["actor"] for row in audit} == {"review-a", "review-b"} and len(audit) == 2
    other_record, other_doc, other_audit = readback(1)
    assert other_record["vote_stages"] == [body(1, "a", requests[1][2])["stage_id"]]
    assert other_record["votes"] == ["review-a"] and [row["actor"] for row in other_audit] == ["review-a"]
    assert other_doc["published"] == documents[1][1]["published"]
    unchanged_public(0)
    unchanged_public(1)
    assert cast(0, "joint", old_version + 2)[0] == 200
    record, doc_state, audit = readback(0)
    assert record["status"] == ("公開済み" if channel == "publication" else "承認済み")
    assert record["votes"] == ["review-" + winner, "review-" + loser, "lead"] and len(audit) == 3
    assert readback(1) == (other_record, other_doc, other_audit)
    assert snapshot(tmp_path)[1] == originals[1]
    status, final, _ = session111("reader1", documents[0][0])
    expected = requests[0][1] if channel == "publication" else documents[0][1]["published"]
    assert (status, final["id"]) == (200, expected)
    unchanged_public(1)
    before = snapshot(tmp_path)
    assert cast(0, "joint", old_version + 2)[0] == 409
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("channel", ["publication", "access"])
def test_layered_skipped_join_and_changed_applicant(client, monkeypatch, tmp_path, channel):
    """複数先行の条件外段階と全段階を省略した層でも合流を早めず、所属変更後は旧申請を保存したまま新経路で再申請できる。"""
    _, _, condition = seed(client, monkeypatch)
    login("owner", True)
    department = request(
        client,
        "POST",
        "/api/groups",
        {"kind": "部署", "name": "継承中間層", "leaders": ["owner"], "members": ["reader1"]},
        201,
    )
    project = request(
        client,
        "POST",
        "/api/groups",
        {"kind": "プロジェクト", "name": "継承対象", "parent": department["id"], "leaders": ["owner"]},
        201,
    )
    documents = [new_published(client, project["id"], title) for title in ("省略経路", "所属変更対象")]
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    route = "steps" if channel == "publication" else "access_steps"
    response_route = "publication_graph" if channel == "publication" else "access_graph"
    pending_route = "pending_publication" if channel == "publication" else "pending_access"
    applicant = "owner" if channel == "publication" else "reader1"
    kind = "rev" if channel == "publication" else "access"
    version = "sequence" if channel == "publication" else "generation"
    workflow = [
        {"id": "left", "assignee": "person/review-a"},
        {"id": "right", "assignee": "person/review-b"},
        {"id": "bridge", "assignee": "person/review-c", "after": ["left", "right"], "when_any": [condition]},
        {"id": "tail", "assignee": "person/lead", "after": ["bridge"]},
        {"id": "free", "assignee": "person/review-c"},
    ]
    middle = [{"id": "middle", "assignee": "person/review-b", "when_any": [condition]}]
    final_stage = [{"id": "final", "assignee": "person/review-b"}]
    request(client, "PUT", "/api/approval-policy", {route: workflow})
    request(
        client,
        "PUT",
        "/api/groups/" + department["id"],
        {
            "kind": "部署",
            "name": "継承中間層",
            "leaders": ["owner"],
            "members": ["reader1"],
            "expected": department["generation"],
            route: middle,
        },
    )
    request(
        client,
        "PUT",
        "/api/groups/" + project["id"],
        {
            "kind": "プロジェクト",
            "name": "継承対象",
            "parent": department["id"],
            "leaders": ["owner"],
            "expected": project["generation"],
            route: ["person/review-a"],
        },
    )

    def settings_for(expected, *, next_stage=final_stage):
        return {
            "project": project["id"],
            "expected": expected,
            route: next_stage,
            "request_access": channel == "access",
        }

    configured = [
        request(client, "PUT", url + "/settings", settings_for(old["sequence"])) for url, old in documents
    ]

    def independent_plan(document, matched):
        # Explicit expected DAG, not the resolver's ordering or predecessor implementation.
        dept = department["id"] + "/middle"
        legacy = project["id"] + "/0"

        def stage(identifier, person, predecessors=()):
            return {"id": identifier, "assignee": "person/" + person, "after": sorted(predecessors)}

        rows = [
            stage("workflow/left", "review-a"),
            stage("workflow/right", "review-b"),
            stage("workflow/free", "review-c"),
        ]
        if matched:
            rows.append(stage("workflow/bridge", "review-c", ("workflow/left", "workflow/right")))
        rows.append(
            stage(
                "workflow/tail", "lead", ("workflow/bridge",) if matched else ("workflow/left", "workflow/right")
            )
        )
        upper = ("workflow/free", "workflow/tail")
        if matched:
            rows.append(stage(dept, "review-b", upper))
            upper = (dept,)
        rows.extend([stage(legacy, "review-a", upper), stage(document + "/final", "review-b", (legacy,))])
        return rows

    def preview(index, current, next_stage=final_stage):
        login("owner", True)
        before = snapshot(tmp_path)
        result = request(
            client,
            "POST",
            documents[index][0] + "/approval-preview",
            {
                "applicant": applicant,
                "settings": settings_for(current, next_stage=next_stage),
            },
        )
        assert snapshot(tmp_path) == before, "[graph-preview-readonly] 試行で行・監査・原本を変更しない"
        return result

    def submit(index, expected):
        login(applicant)
        url, _ = documents[index]
        if channel == "publication":
            return request(
                client,
                "POST",
                url + "/revisions",
                {
                    "title": "条件変更の新版",
                    "sections": [{"heading": "節", "text": "条件の試行"}],
                    "expected": expected,
                },
                201,
            )
        return request(client, "POST", url + "/access-requests", {}, 201)

    def record(index, state):
        key = state["draft"] if channel == "publication" else state["id"]
        with transaction() as db:
            return db.get(kind, key), db.get("doc", documents[index][1]["id"])

    def vote(index, state, stage, who, status=200, *, message=None):
        login(who)
        url, _ = documents[index]
        data = {"expected": state[version], "stage_id": stage, "accept": True}
        if channel == "publication":
            endpoint = url + "/votes"
            data["revision"] = state["draft"]
        else:
            endpoint = "/api/access-requests/" + state["id"] + "/votes"
        before = snapshot(tmp_path) if status != 200 else None
        result = request(client, "POST", endpoint, data, status, message)
        if before is not None:
            assert snapshot(tmp_path) == before
        return result

    def visible(index, completed):
        login("reader1")
        url, previous = documents[index]
        if channel == "publication":
            view = request(client, "GET", url)
            assert (view["id"] != previous["published"]) == completed
        else:
            request(client, "GET", url, status=200 if completed else 404)

    first_id = documents[0][1]["id"]
    expected = independent_plan(first_id, False)
    planned = preview(0, configured[0]["sequence"])["candidate"][response_route]
    by_id = {stage["id"]: stage for stage in planned}
    assert by_id["workflow/tail"]["after"] == ["workflow/left", "workflow/right"], (
        "[graph-skipped-parents] 条件外の合流段階の両先行を保つ"
    )
    assert by_id[project["id"] + "/0"]["after"] == ["workflow/free", "workflow/tail"], (
        "[graph-empty-layer-barrier] 全段階省略の中間層でも上位の全終端を保つ"
    )
    assert planned == expected
    first = submit(0, configured[0]["sequence"])
    stored, _ = record(0, first)
    assert encoded_plan(stored["steps"]) == expected
    visible(0, False)
    vote(0, first, "workflow/bridge", "review-c", 409)
    vote(0, first, department["id"] + "/middle", "review-b", 409)
    pos = vote(0, first, "workflow/right", "review-b")
    vote(
        0,
        pos,
        "workflow/tail",
        "lead",
        409,
        message="[graph-skipped-parents] 一方の先行だけでは条件外合流の後続を承認できない",
    )
    pos = vote(0, pos, "workflow/left", "review-a")
    pos = vote(0, pos, "workflow/tail", "lead")
    vote(
        0,
        pos,
        project["id"] + "/0",
        "review-a",
        409,
        message="[graph-empty-layer-barrier] 省略された層の前にある独立終端も完了する必要がある",
    )
    pos = vote(0, pos, "workflow/free", "review-c")
    pos = vote(0, pos, project["id"] + "/0", "review-a")
    visible(0, False)
    completed = vote(0, pos, first_id + "/final", "review-b")
    assert (
        completed.get("published") == first["draft"]
        if channel == "publication"
        else completed["status"] == "承認済み"
    )
    visible(0, True)
    first_final, first_doc = record(0, first)
    assert first_final["vote_stages"] == [
        "workflow/right",
        "workflow/left",
        "workflow/tail",
        "workflow/free",
        project["id"] + "/0",
        first_id + "/final",
    ]

    second_id = documents[1][1]["id"]
    old_expected = independent_plan(second_id, False)
    pending = submit(1, configured[1]["sequence"])
    partial = vote(1, pending, "workflow/left", "review-a")
    pending_record, pending_doc = record(1, pending)
    current_doc_sequence = pending_doc["sequence"]
    trial = preview(1, current_doc_sequence, [{"id": "next", "assignee": "person/review-c"}])
    assert trial["saved"][response_route] == old_expected
    assert trial["candidate"][response_route][-1]["id"] == second_id + "/next"
    assert trial[pending_route] == {"steps": pending_record["steps"], "status": "承認待ち"}

    login("owner", True)
    with transaction() as db:
        prior_condition = db.get("group", condition)
    request(
        client,
        "PUT",
        "/api/groups/" + condition,
        {
            "expected": prior_condition["generation"],
            "kind": "部署",
            "name": "追加審査対象",
            "leaders": ["condition-lead"],
            "members": ["author2", "reader2", applicant],
        },
    )
    expected = independent_plan(second_id, True)
    trial = preview(1, current_doc_sequence)
    assert trial["saved"][response_route] == trial["candidate"][response_route] == expected
    assert trial[pending_route] == {"steps": pending_record["steps"], "status": "再申請が必要"}
    vote(1, partial, "workflow/right", "review-b", 409)
    vote(1, partial, "workflow/bridge", "review-c", 409)
    assert record(1, pending)[0] == pending_record
    visible(1, False)
    login(applicant)
    if channel == "publication":
        abandoned = request(client, "POST", documents[1][0] + "/withdrawal", {"expected": current_doc_sequence})
        fresh = submit(1, abandoned["sequence"])
        old_record, _ = record(1, pending)
        assert old_record["status"] == "取下げ" and old_record["steps"] == pending_record["steps"]
    else:
        fresh = submit(1, current_doc_sequence)
        with transaction() as db:
            historical = db.get("access-history", pending["id"] + "/" + str(partial["generation"]))
        assert {k: v for k, v in historical.items() if k != "id"} == {
            k: v for k, v in pending_record.items() if k != "id"
        }
    fresh_record, _ = record(1, fresh)
    assert encoded_plan(fresh_record["steps"]) == expected
    assert fresh_record["votes"] == []
    pos = fresh
    for stage in expected:
        pos = vote(1, pos, stage["id"], stage["assignee"].removeprefix("person/"))
    visible(1, True)
    assert record(0, first) == (first_final, first_doc)


def test_graph_partial_settings_preview_matches_save(client, monkeypatch, tmp_path):
    """未指定の閲覧条件を保持した試行が実保存と一致し、進行中の公開・閲覧承認と別文書を混同しない。"""
    from collections import Counter

    from packages.tools.testing.storage_trace import Observer, object_snapshot
    from packages.tools.testing.storage_trace import snapshot as row_snapshot

    project, _, automatic = seed(client, monkeypatch)
    login("owner", True)
    request(
        client,
        "POST",
        "/api/groups",
        {"kind": "部署", "name": "合成閲覧申請者", "leaders": ["owner"], "members": ["reader1"]},
        201,
    )
    url, published = new_published(client, project, "対象文書")
    other_url, other = new_published(client, project, "別文書")
    key = published["id"]
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    steps = [
        {"id": "left", "assignee": "person/review-a"},
        {"id": "right", "assignee": "person/review-b"},
        {"id": "join", "assignee": "person/lead", "after": ["left", "right"]},
    ]
    access_steps = [
        {"id": "read-left", "assignee": "person/review-a"},
        {"id": "read-right", "assignee": "person/review-b"},
    ]
    configuration = {
        "project": project,
        "steps": steps,
        "access_steps": access_steps,
        "request_access": True,
        "auto_values": [automatic],
    }
    configured = request(client, "PUT", url + "/settings", configuration | {"expected": published["sequence"]})
    request(
        client,
        "PUT",
        other_url + "/settings",
        configuration | {"expected": other["sequence"], "access_steps": [], "auto_values": []},
    )
    other_id = other["id"]

    def independent_plan(rows, document):
        return [
            {
                "id": document + "/" + stage["id"],
                "assignee": stage["assignee"],
                "after": [document + "/" + item for item in stage.get("after", [])],
            }
            for stage in rows
        ]

    old_plan = independent_plan(steps, key)
    read_plan = independent_plan(access_steps, key)
    login("owner")
    draft = request(
        client,
        "POST",
        url + "/revisions",
        {
            "title": "承認中新版",
            "sections": [{"heading": "内容", "text": "未公開"}],
            "expected": configured["sequence"],
        },
        201,
    )
    login("reader1")
    access = request(client, "POST", url + "/access-requests", {}, 201)
    login("review-a")
    vote = request(
        client,
        "POST",
        url + "/votes",
        {"expected": draft["sequence"], "revision": draft["draft"], "stage_id": key + "/left", "accept": True},
    )
    access_vote = request(
        client,
        "POST",
        "/api/access-requests/" + access["id"] + "/votes",
        {"expected": access["generation"], "stage_id": key + "/read-left", "accept": True},
    )
    login("owner", True)
    with transaction() as db:
        prior_doc = db.get("doc", key)
        prior_other = db.get("doc", other_id)
        prior_revision = db.get("rev", draft["draft"])
        prior_access = db.get("access", access["id"])
    assert prior_doc["sequence"] == vote["sequence"] and prior_doc["published"] == published["published"]
    assert prior_revision["vote_stages"] == [key + "/left"]
    assert prior_access["vote_stages"] == [key + "/read-left"]
    assert encoded_plan(prior_revision["steps"]) == old_plan
    assert encoded_plan(prior_access["steps"]) == read_plan

    observer = Observer(monkeypatch)
    receipts = []
    baseline, bodies = row_snapshot(), object_snapshot()
    next_steps = [{"id": "next", "assignee": "person/review-c"}]
    change = {"project": project, "expected": prior_doc["sequence"], "steps": next_steps}
    expected_next = independent_plan(next_steps, key)

    def preview(applicant, settings, status=200, *, path=url):
        login("owner", True)
        before = row_snapshot()
        with observer.capture():
            result = request(
                client, "POST", path + "/approval-preview", {"applicant": applicant, "settings": settings}, status
            )
        receipt = observer.receipt(before, row_snapshot(), set(), rollback=status >= 400)
        assert receipt == {"commit": status < 400, "changed": 0, "mutations": {}}
        assert observer.events and all(event[0] == "SELECT" for event in observer.events)
        receipts.append(
            {
                "status": status,
                **receipt,
                "reads": dict(sorted(Counter(event[1] for event in observer.events).items())),
            }
        )
        assert object_snapshot() == bodies
        return result

    reading = preview("reader1", change)
    assert reading["saved"]["publication_graph"] == old_plan
    assert reading["candidate"]["publication_graph"] == expected_next
    assert reading["saved"]["access_graph"] == reading["candidate"]["access_graph"] == read_plan
    assert reading["candidate"]["requires_access"] is True
    assert reading["pending_access"] == {"steps": prior_access["steps"], "status": "承認待ち"}
    assert reading["pending_publication"] is None
    writing = preview("owner", change)
    assert writing["pending_publication"] == {"steps": prior_revision["steps"], "status": "承認待ち"}
    assert writing["pending_access"] is None
    # 明示的な実在グループ参照でも参照版を更新しない。
    assert preview("reader1", change | {"auto_values": [automatic]}) == reading
    automatic_reader = preview("reader2", change)
    assert automatic_reader["saved"]["access"] == automatic_reader["candidate"]["access"] == []
    assert automatic_reader["candidate"]["requires_access"] is True
    requires_manual = preview("reader2", change | {"auto_values": []})
    assert requires_manual["candidate"]["access_graph"] == read_plan
    cleared = preview("reader1", change | {"request_access": False, "access_steps": [], "auto_values": []})
    assert cleared["candidate"]["access"] == [] and cleared["candidate"]["requires_access"] is False
    other_change = {"project": project, "expected": prior_other["sequence"], "steps": next_steps}
    other_trial = preview("reader1", other_change, path=other_url)
    assert other_trial["candidate"]["access"] == [] and other_trial["candidate"]["requires_access"] is True
    assert (
        preview("reader1", other_change | {"request_access": False}, path=other_url)["candidate"][
            "requires_access"
        ]
        is False
    )
    preview("reader1", change | {"expected": change["expected"] - 1}, 409)
    preview("reader1", change | {"steps": [{"id": "x", "assignee": "person/missing"}]}, 422)
    assert row_snapshot() == baseline

    # OFFでは試行は読み取りのまま実保存を禁止する。合成環境以外のフラグは触らない。
    monkeypatch.delenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED")
    assert preview("reader1", change) == reading
    login("owner", True)
    request(client, "PUT", url + "/settings", change, 409)
    assert row_snapshot() == baseline and object_snapshot() == bodies
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    changed = request(client, "PUT", url + "/settings", change)
    assert changed["sequence"] == prior_doc["sequence"] + 1
    with transaction() as db:
        stored = db.get("doc", key)
        assert stored["access_epoch"] == prior_doc["access_epoch"]
        for name in ("access_steps", "request_access", "auto_values", "published", "draft"):
            assert stored[name] == prior_doc[name]
        assert db.get("doc", other_id) == prior_other
        assert db.get("rev", draft["draft"]) == prior_revision
        assert db.get("access", access["id"]) == prior_access
    assert object_snapshot() == bodies

    updated_change = change | {"expected": changed["sequence"]}
    next_reader = preview("reader1", updated_change)
    assert next_reader["saved"] == next_reader["candidate"] == reading["candidate"]
    assert next_reader["pending_access"] == reading["pending_access"]
    next_writer = preview("owner", updated_change)
    assert next_writer["saved"] == next_writer["candidate"] == writing["candidate"]
    assert next_writer["pending_publication"] == {"steps": prior_revision["steps"], "status": "再申請が必要"}
    assert preview("reader2", updated_change)["saved"] == automatic_reader["candidate"]

    # 公開の旧票は新設定で継続不可、別系統の閲覧は従来の残り票で完結する。
    login("review-b")
    before = row_snapshot()
    request(
        client,
        "POST",
        url + "/votes",
        {"expected": changed["sequence"], "revision": draft["draft"], "stage_id": key + "/right", "accept": True},
        409,
    )
    assert row_snapshot() == before
    final_access = request(
        client,
        "POST",
        "/api/access-requests/" + access["id"] + "/votes",
        {"expected": access_vote["generation"], "stage_id": key + "/read-right", "accept": True},
    )
    assert final_access["status"] == "承認済み"
    login("reader1")
    assert request(client, "GET", url)["id"] == published["published"]
    with transaction() as db:
        assert db.get("doc", other_id) == prior_other
        assert db.get("rev", draft["draft"]) == prior_revision
        assert db.get("access", access["id"])["vote_stages"] == [key + "/read-left", key + "/read-right"]
    assert object_snapshot() == bodies
    assert Counter(row["status"] for row in receipts) == {200: 12, 409: 1, 422: 1}
    (tmp_path / "qa254-preview-receipt.json").write_text(json.dumps(receipts, ensure_ascii=False, sort_keys=True))


@pytest.mark.parametrize("layer", ["policy", "department", "project"])
@pytest.mark.parametrize("route", ["steps", "access_steps"])
def test_layered_unknown_assignee_preserves_pending(client, monkeypatch, tmp_path, layer, route):
    """全体・部署・プロジェクトの未知担当設定を公開・閲覧の両経路で拒否し、既存の進行中申請と原本を保持する。"""
    from packages.tools.testing.storage_trace import Observer, object_snapshot
    from packages.tools.testing.storage_trace import snapshot as row_snapshot

    _, _, condition = seed(client, monkeypatch)
    login("owner", True)
    department_input = {"kind": "部署", "name": "合成・未知担当を拒否する部署", "leaders": ["owner"]}
    department = request(client, "POST", "/api/groups", department_input, 201)
    project_input = {
        "kind": "プロジェクト",
        "name": "合成・未知担当を拒否するプロジェクト",
        "parent": department["id"],
        "leaders": ["owner"],
        "members": ["author2"],
    }
    project = request(client, "POST", "/api/groups", project_input, 201)
    url, published = new_published(client, project["id"], "公開承認と閲覧承認が進行する文書")
    other_url, other = new_published(client, project["id"], "変更対象外の文書")
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")

    publication = [
        {"id": "a", "assignee": "person/review-a"},
        {"id": "b", "assignee": "person/review-b"},
        {"id": "join", "assignee": "person/lead", "after": ["a", "b"]},
    ]
    access = [
        {"id": "ra", "assignee": "person/review-a"},
        {"id": "rb", "assignee": "person/review-b"},
        {"id": "rjoin", "assignee": "person/lead", "after": ["ra", "rb"]},
    ]
    if layer == "policy":
        path, namespace, base, old = "/api/approval-policy", "workflow", {}, {"generation": 0}
    else:
        old, base = (department, department_input) if layer == "department" else (project, project_input)
        path, namespace = "/api/groups/" + old["id"], old["id"]
    settings = {**base, "steps": publication, "access_steps": access, "expected": old["generation"]}
    valid = request(client, "PUT", path, settings)
    assert valid["generation"] == old["generation"] + 1
    assert len(valid["steps"]) == len(valid["access_steps"]) == 3
    configured = request(
        client,
        "PUT",
        url + "/settings",
        {"project": project["id"], "expected": published["sequence"], "request_access": True},
    )
    login("owner")
    draft = request(
        client,
        "POST",
        url + "/revisions",
        {
            "title": "進行中新版",
            "sections": [{"heading": "節", "text": "未公開"}],
            "expected": configured["sequence"],
        },
        201,
    )
    login("reader1")
    pending = request(client, "POST", url + "/access-requests", {}, 201)
    expected_pub = [
        {"id": namespace + "/a", "assignee": "person/review-a", "after": []},
        {"id": namespace + "/b", "assignee": "person/review-b", "after": []},
        {"id": namespace + "/join", "assignee": "person/lead", "after": [namespace + "/a", namespace + "/b"]},
    ]
    expected_access = [
        {"id": namespace + "/ra", "assignee": "person/review-a", "after": []},
        {"id": namespace + "/rb", "assignee": "person/review-b", "after": []},
        {"id": namespace + "/rjoin", "assignee": "person/lead", "after": [namespace + "/ra", namespace + "/rb"]},
    ]
    assert encoded_plan(pending["steps"]) == expected_access
    with transaction() as db:
        assert encoded_plan(db.get("rev", draft["draft"])["steps"]) == expected_pub

    def vote_public(current, actor, stage):
        login(actor)
        return request(
            client,
            "POST",
            url + "/votes",
            {
                "revision": draft["draft"],
                "expected": current["sequence"],
                "stage_id": namespace + "/" + stage,
                "accept": True,
            },
        )

    def vote_access(current, actor, stage):
        login(actor)
        return request(
            client,
            "POST",
            "/api/access-requests/" + pending["id"] + "/votes",
            {"expected": current["generation"], "stage_id": namespace + "/" + stage, "accept": True},
        )

    partial_pub = vote_public(draft, "review-a", "a")
    partial_access = vote_access(pending, "review-a", "ra")
    assert partial_pub["published"] == published["published"] and partial_access["status"] == "承認待ち"
    before, bodies = row_snapshot(), object_snapshot()
    assert before[("rev", draft["draft"])][1]["vote_stages"] == [namespace + "/a"]
    assert before[("access", pending["id"])][1]["vote_stages"] == [namespace + "/ra"]

    # 全体の設定者は管理者、組織の設定者は対象組織のリーダー。
    # 未知担当の確認前に実在グループをロックする更新SQLまで進んでも、拒否時には確定しない。
    login("owner", layer == "policy")
    observer = Observer(monkeypatch)
    invalid_route = [
        {"id": "first", "assignee": "person/review-a", "when_any": [condition]},
        {"id": "missing", "assignee": "person/unregistered-qa348", "after": ["first"]},
    ]
    invalid = {**settings, "expected": valid["generation"], "auto_values": [condition], route: invalid_route}
    with observer.capture():
        rejected = request(client, "PUT", path, invalid, 422)
    assert "所属先に登録されている利用者" in rejected["detail"]
    receipt = observer.receipt(before, row_snapshot(), set(), rollback=True, attempted={("group", condition)})
    assert receipt == {"commit": False, "changed": 0, "mutations": {"UPDATE group": 2}}
    assert object_snapshot() == bodies
    assert row_snapshot() == before

    # 既存設定の正本・公開版・閲覧権・先行票は、拒否後も元の経路で処理できる。
    second = vote_access(partial_access, "review-b", "rb")
    assert second["status"] == "承認待ち"
    finalized_access = vote_access(second, "lead", "rjoin")
    assert finalized_access["status"] == "承認済み"
    login("reader1")
    assert request(client, "GET", url)["id"] == published["published"]
    two_public = vote_public(partial_pub, "review-b", "b")
    assert two_public["published"] == published["published"]
    finalized = vote_public(two_public, "lead", "join")
    assert finalized["published"] == draft["draft"]
    assert finalized["draft"] is None
    after = row_snapshot()
    settings_key = ("policy", "workflow") if layer == "policy" else ("group", old["id"])
    assert after[settings_key][1] == before[settings_key][1]
    assert after[("doc", other["id"])] == before[("doc", other["id"])]
    login("reader1")
    request(client, "GET", other_url, status=404)
    login("owner")
    assert request(client, "GET", other_url)["id"] == other["published"]
    (tmp_path / "qa348-layered-assignee-rejection.json").write_text(
        json.dumps({"layer": layer, "route": route, "status": 422, **receipt}, ensure_ascii=False, sort_keys=True)
    )
