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
