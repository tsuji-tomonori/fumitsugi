import pytest

from packages.backend.src.api import app, principal
from packages.backend.src.wiki import Problem
from tests.test_publication import doc, group, update


def test_public_revision_editor_entry(wiki, expected_error):
    """編集できる人だけが公開版から所属プロジェクトの編集画面を開け、所属を外れると案内も消える。"""
    project = group(wiki, members=["editor"])
    key = update(wiki, doc(wiki, project))["id"]
    assert wiki.read(key)["edit_project"] == project["id"]
    wiki.me = "editor"
    assert wiki.read(key)["edit_project"] == project["id"]
    assert wiki.read(key, workspace=True)["editable"]
    wiki.me = "owner"
    wiki.group({**project, "members": [], "expected": 1}, project["id"])
    wiki.me = "editor"
    public = wiki.read(key)
    assert public["title"] == "復旧手順"
    assert not {"edit_project", "settings", "publication_plan"}.intersection(public)
    with expected_error(Problem):
        wiki.read(key, workspace=True)


def test_field_visibility(wiki, expected_error):
    """管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。"""
    field = {"label": "業務分類", "visibility": "所属者", "expected": 0}
    with expected_error(Problem):
        wiki.configure("field", "category", field)
    wiki.admin = True
    wiki.configure("field", "category", field)
    with expected_error(Problem):
        wiki.configure("field", "category", field)
    group(wiki, "部署", leaders=["manager"], members=["writer"])
    project = group(wiki, members=["writer"])
    tag = group(wiki, "category", members=["writer"])
    wiki.admin = False
    wiki.me = "manager"
    assert project["id"] in {g["id"] for g in wiki.groups()}
    assert tag["id"] not in {g["id"] for g in wiki.groups()}
    wiki.me = "outsider"
    group(wiki, "部署", members=["writer"])
    assert project["id"] not in {g["id"] for g in wiki.groups()}
    wiki.me = "writer"
    assert tag["id"] in {g["id"] for g in wiki.groups()}
    with expected_error(Problem):
        group(wiki, "category")
    with expected_error(Problem):
        group(wiki, "unknown")


def test_access_route(wiki, expected_error):
    """閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。"""
    p = group(wiki, members=["editor"], leaders=["owner", "leader"])
    d = update(wiki, doc(wiki, p, request_access=True, access_steps=["project_leader", "person/editor"]))
    wiki.me = "reader"
    assert wiki.listing()[0]["requires_request"]
    assert not list(wiki.evidence_sections())
    with expected_error(Problem):
        wiki.read(d["id"], attachment="手順.txt")
    req = wiki.request_access(d["id"])
    assert wiki.request_access(d["id"]) == req
    assert wiki.access_requests()[0]["stages"][1]["status"] == "未到達"
    with expected_error(Problem):
        wiki.access_vote(req["id"], 1, True)
    wiki.me = "other"
    assert not wiki.access_requests()
    wiki.me = "leader"
    wiki.access_vote(req["id"], 1, False)
    wiki.me = "reader"
    assert wiki.access_requests()[0]["stages"][0]["actor"] == "leader"
    req = wiki.request_access(d["id"])
    wiki.me = "leader"
    with expected_error(Problem):
        wiki.access_vote(req["id"], 1, True)
    voted = wiki.access_vote(req["id"], req["generation"], True)
    wiki.me = "editor"
    assert wiki.access_requests()[0]["can_vote"]
    wiki.access_vote(req["id"], voted["generation"], True)
    wiki.me = "reader"
    assert wiki.read(d["id"])["title"] == "復旧手順"
    assert len(list(wiki.evidence_sections())) == 1
    wiki.me = "owner"
    wiki.document({**d, "expected": d["sequence"], "access_steps": []}, d["id"])
    wiki.me = "reader"
    assert wiki.access_requests()[0]["status"] == "再申請が必要"
    assert wiki.listing()[0]["requires_request"]
    assert wiki.request_access(d["id"])["status"] == "承認済み"


def test_publication_roles_and_history(wiki, expected_error):
    """編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。"""
    wiki.admin = True
    wiki.configure("policy", "workflow", {"expected": 0, "steps": ["admin"], "access_steps": []})
    department = group(wiki, "部署", leaders=["owner", "manager"])
    project = group(wiki, parent=department["id"], members=["editor"])
    assert wiki.assigned("provider", {"project": project["id"]}, "editor")
    assert not wiki.assigned("person/editor", {}, "other")
    with expected_error(Problem):
        wiki.validate_routes({"steps": ["person/missing"]})
    document = update(wiki, doc(wiki, project, steps=["department"]))
    assert wiki.read(document["id"], True)["publication_plan"] == ["管理者", "上位部署のリーダー"]
    wiki.me = "admin"
    first = wiki.vote(document["id"], document["draft"], True)
    wiki.admin = False
    wiki.me = "manager"
    with expected_error(Problem, match="承認状態"):
        wiki.vote(document["id"], document["draft"], True, expected=document["sequence"])
    wiki.vote(document["id"], document["draft"], False, expected=first["sequence"])
    wiki.me = "owner"
    progress = wiki.listing(True)[0]["progress"]
    assert progress["status"] == "差戻し"
    assert [s["actor"] for s in progress["stages"]] == ["admin", "manager"]
    assert not wiki.listing()
    assert wiki.read(document["id"], True)["progress"] == progress


def test_governance_http(client, checked_response):
    """文書に付けた属性で公開一覧を絞り込み、非公開にした属性は一覧・本文・絞り込みから消える。"""

    def login(name, admin=False):
        app.dependency_overrides[principal] = lambda: (name, False, admin)

    login("owner", True)
    field = {"label": "分類", "visibility": "全員"}
    with checked_response("set-category", "/api/metadata/category", json=field) as response:
        assert response.json() == {**field, "id": "category", "generation": 1}
    with checked_response("list-metadata", "/api/metadata") as response:
        assert len(response.json()) == 3

    def make(key, kind):
        group = {"name": kind, "kind": kind, "leaders": ["owner"]}
        with checked_response(key, "/api/groups", json=group) as response:
            saved = response.json()
            seen = saved["kind"], saved["name"], saved["leaders"], saved["generation"]
            assert seen == (kind, kind, ["owner"], 1)
        return saved["id"]

    tag, project = make("metadata-tag", "category"), make("metadata-project", "プロジェクト")
    with checked_response("initial-policy", "/api/approval-policy") as response:
        assert response.json()["generation"] == 0
    with checked_response(
        "save-access-route", "/api/approval-policy", json={"access_steps": ["admin"]}
    ) as response:
        expected_route = {
            "id": "workflow",
            "steps": [],
            "access_steps": ["admin"],
            "auto_values": [],
            "generation": 1,
        }
        assert response.json() == expected_route
    settings = {"project": project, "request_access": True}
    with checked_response("metadata-document", "/api/documents", json=settings) as response:
        d = response.json()
        state = d["project"], d["request_access"], d["sequence"], d["draft"], d["published"]
        assert state == (project, True, 1, None, None)
    url = "/api/documents/" + d["id"]
    revision = {
        "expected": d["sequence"],
        "title": "手順",
        "sections": [{"heading": "節", "text": "本文"}],
        "metadata": [tag],
    }
    with checked_response("invalid-tag", url + "/revisions", json=revision | {"metadata": [project]}) as response:
        assert response.json() == {"detail": "表示できるメタデータの値を選択してください。"}
    with checked_response("publish-tag", url + "/revisions", json=revision) as response:
        published = response.json()
        seen = published["id"], published["sequence"], published["draft"], bool(published["published"])
        assert seen == (d["id"], d["sequence"] + 1, None, True)
    login("reader")
    with checked_response("policy-private", "/api/approval-policy") as response:
        assert response.json() == {"detail": "管理者権限が必要です。"}
    with checked_response("before-permit", "/api/documents", params={"metadata": tag}) as response:
        assert response.json() == []
    with checked_response("apply-tag", url + "/access-requests") as response:
        row = response.json()
        seen = row["document"], row["status"], row["steps"], row["generation"], row["votes"]
        assert seen == (d["id"], "承認待ち", ["admin"], 1, [])
    with checked_response("pending-access", "/api/access-requests") as response:
        assert response.json()[0]["status"] == "承認待ち"
    login("owner", True)
    votes = "/api/access-requests/" + row["id"] + "/votes"
    with checked_response("grant-tag", votes, json={"expected": 1, "accept": True}) as response:
        grant = response.json()
        seen = grant["id"], grant["status"], grant["generation"], grant["votes"]
        assert seen == (row["id"], "承認済み", row["generation"] + 1, ["owner"])
    login("reader")
    with checked_response("visible-tag", "/api/documents", params={"metadata": tag}) as response:
        [result] = response.json()
        assert (result["id"], result["metadata"]) == (d["id"], {tag: "category"})
    login("owner", True)
    change = {**field, "expected": 1, "visibility": "所属者"}
    with checked_response("hide-tag", "/api/metadata/category", json=change) as response:
        assert response.json() == dict(id="category", label=field["label"], visibility="所属者", generation=2)
    login("reader")
    with checked_response("hidden-filter", "/api/documents", params={"metadata": tag}) as response:
        assert response.json() == []
    with checked_response("hidden-detail", url) as response:
        result = response.json()
        assert (result["id"], result["metadata"]) == (published["published"], {})


def test_reassigned_reviewer(wiki, expected_error):
    """承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。"""
    team = group(wiki, members=["owner"])
    reviewers = group(wiki, leaders=["owner", "reviewer"])
    d = update(wiki, doc(wiki, team, request_access=True, access_steps=[reviewers["id"]]))
    wiki.me = "reader"
    wiki.request_access(d["id"])
    wiki.me = "owner"
    d = wiki.document({**d, "expected": d["sequence"], "steps": [reviewers["id"]]}, d["id"])
    d = update(wiki, d)
    wiki.me = "reviewer"
    assert wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"]
    wiki.me = "owner"
    wiki.document({**d, "expected": d["sequence"], "steps": ["admin"], "access_steps": ["admin"]}, d["id"])
    wiki.me = "reviewer"
    assert wiki.listing(True) == wiki.access_requests() == []
    with expected_error(Problem):
        wiki.read(d["id"], True)


def test_inherited_access_policy(wiki, expected_error):
    """文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。"""
    readers = group(wiki, members=["reader"])
    department = group(wiki, "部署", access_steps=["project_leader"], viewers=[readers["id"]])
    project = group(wiki, parent=department["id"])
    document = update(wiki, doc(wiki, project))
    wiki.me = "reader"
    assert wiki.listing()[0]["requires_request"]
    req = wiki.request_access(document["id"])
    wiki.me = "owner"
    wiki.access_vote(req["id"], req["generation"], True)
    wiki.me = "reader"
    assert wiki.read(document["id"])["id"] == document["published"]
    wiki.me = "owner"
    wiki.group({**readers, "expected": readers["generation"], "members": []}, readers["id"])
    wiki.me = "reader"
    assert wiki.listing() == wiki.access_requests() == []
    with expected_error(Problem):
        wiki.read(document["id"])


def test_conditional_approval(wiki, expected_error):
    """所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。"""
    wiki.admin = True
    wiki.configure("field", "title", {"label": "役職", "visibility": "全員", "expected": 0})
    title = group(wiki, "title", members=["director"])
    dept = group(wiki, "部署", members=["staff"], leaders=["owner", "manager"])
    project = group(wiki, access_steps=["admin"])
    route = ["delegate/" + dept["id"]]
    with expected_error(Problem):
        wiki.validate_routes({"steps": route})
    with expected_error(Problem):
        wiki.validate_routes({"steps": [title["id"]]})
    d = update(wiki, doc(wiki, project, access_steps=route, auto_values=[title["id"]]))
    wiki.admin = False
    wiki.me = "director"
    req = wiki.request_access(d["id"])
    assert req["steps"] == ["admin"]
    wiki.me = "staff"
    delegated = wiki.request_access(d["id"])
    assert delegated["steps"] == ["admin", dept["id"]]
    wiki.me = "other"
    assert wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"]
    wiki.me, wiki.admin = "owner", True
    wiki.access_vote(req["id"], 1, True)
    wiki.group({**title, "members": [], "expected": 1}, title["id"])
    wiki.me, wiki.admin = "director", False
    assert wiki.listing()[0]["requires_request"]
    assert wiki.access_requests()[0]["status"] == "再申請が必要"

    from packages.backend.src.organization_changes import apply, preview
    from packages.backend.src.schemas import OrganizationChange

    wiki.me = "manager"
    assert wiki.reviews_route(d, delegated, "access_steps")
    wiki.me, wiki.admin = "owner", True
    wiki.db.put("profile", {"id": "manager", "name": "合成上長", "display_name": "合成上長"})
    change = OrganizationChange(action="利用停止", target="manager")
    ticket = preview(wiki, change)
    assert ticket["groups"] == [dept["id"]]
    audit = apply(wiki, change, ticket["receipt"])
    assert audit["command"]["target"] == "manager"
    wiki.me, wiki.admin = "manager", False
    assert not wiki.reviews_route(d, delegated, "access_steps")
    wiki.me, wiki.admin = "owner", True
    assert wiki.reviews_route(d, delegated, "access_steps")
    assert wiki.row("access", delegated["id"]) == delegated


def test_metadata_descendants(wiki):
    """上位の属性値のリーダーは配下の所属を確認でき、公開値を参照する一般利用者には名簿を伏せる。"""
    wiki.admin = True
    wiki.configure("field", "area", {"label": "地域", "visibility": "全員", "expected": 0})
    region = group(wiki, "area", leaders=["regional"])
    child = group(wiki, "area", parent=region["id"], leaders=["local"], members=["reader"])
    wiki.me, wiki.admin = "regional", False
    assert next(g for g in wiki.groups() if g["id"] == child["id"])["members"] == ["reader"]
    wiki.me = "other"
    assert all("members" not in g for g in wiki.groups())


def test_revoke_document_access(client, checked_http, checked_response):
    """部署リーダーが既存の閲覧承認を取り消すと、本文・添付・検索へのアクセスが終了し、再度申請できる。"""
    from base64 import b64encode

    fixture_title = "手順"
    fixture_attachment = b"synthetic attachment for ACCESS-014"

    def actor(name):
        app.dependency_overrides[principal] = lambda: (name, False, False)

    actor("owner")
    unit = {"kind": "部署", "name": "品質部", "leaders": ["owner", "manager"]}
    with checked_response("access-unit", "/api/groups", json=unit) as response:
        department = response.json()
        assert (department["kind"], department["leaders"]) == (unit["kind"], unit["leaders"])
    team = {"kind": "プロジェクト", "name": "品質", "leaders": ["owner"], "parent": department["id"]}
    with checked_response("access-project", "/api/groups", json=team) as response:
        project = response.json()
        state = project["kind"], project["leaders"], project["parent"]
        assert state == (team["kind"], team["leaders"], department["id"])
    setup = {"project": project["id"], "access_steps": ["project_leader"]}
    with checked_response("access-document", "/api/documents", json=setup) as response:
        doc = response.json()
        state = doc["project"], doc["access_steps"], doc["sequence"], doc["published"]
        assert state == (project["id"], ["project_leader"], 1, None)
    url = "/api/documents/" + doc["id"]
    file_url = url + "/attachments/checklist.txt"
    revision = {
        "expected": doc["sequence"],
        "title": fixture_title,
        "sections": [{"heading": "復旧", "text": "確認手順"}],
        "attachments": [{"name": "checklist.txt", "data": b64encode(fixture_attachment).decode()}],
    }
    with checked_response("access-publish", url + "/revisions", json=revision) as response:
        published = response.json()
        state = published["id"], published["sequence"], published["draft"], bool(published["published"])
        assert state == (doc["id"], doc["sequence"] + 1, None, True)

    def requested(response):
        body = response.json()
        assert (body.get("status"), body.get("generation")) == ("承認待ち", 1)

    def approved(response):
        body = response.json()
        assert (body.get("status"), body.get("generation")) == ("承認済み", row["generation"] + 1)

    def readable(response):
        assert response.json().get("title") == fixture_title

    def downloadable(response):
        assert response.content == fixture_attachment

    def denied(response):
        assert set(response.json()) == {"detail"}

    def cancelled(response):
        body = response.json()
        assert (body.get("status"), body.get("generation")) == ("取消済み", granted["generation"] + 1)

    def no_matches(response):
        assert response.json() == []

    def reapplied(response):
        body = response.json()
        assert (body.get("status"), body.get("generation")) == ("承認待ち", revoked["generation"] + 1)

    actor("reader")
    row = checked_http("access-request", url + "/access-requests", requested).json()
    access = "/api/access-requests/" + row["id"]
    actor("owner")
    payload = {"accept": True, "expected": row["generation"]}
    granted = checked_http("access-grant", access + "/votes", approved, json=payload).json()
    with checked_response("access-duplicate-vote", access + "/votes", json=payload) as response:
        assert response.json() == {"detail": "申請状態または承認経路が変わりました。"}
    version = {"expected": granted["generation"]}
    actor("reader")
    checked_http("access-read", url, readable)
    checked_http("access-download", file_url, downloadable)
    actor("outsider")
    with checked_response("access-unrelated", "/api/access-requests") as response:
        assert response.json() == []
    checked_http("access-outsider", access + "/revocation", denied, json=version)
    actor("manager")
    with checked_response("access-manager", "/api/access-requests") as response:
        [task] = response.json()
        state = task["id"], task["generation"], task["can_revoke"]
        assert state == (row["id"], granted["generation"], True)
    with checked_response("access-stale-revoke", access + "/revocation", json={"expected": 1}) as response:
        assert response.json() == {"detail": "申請状態が変わりました。"}
    revoked = checked_http("access-revoke", access + "/revocation", cancelled, json=version).json()
    with checked_response("access-repeat-revoke", access + "/revocation", json=version) as response:
        assert response.json() == {"detail": "申請状態が変わりました。"}
    actor("reader")
    checked_http("access-read-denied", url, denied)
    checked_http("access-download-denied", file_url, denied)
    checked_http("access-search-empty", "/api/search", no_matches, json={"query": fixture_title})
    checked_http("access-reapply", url + "/access-requests", reapplied)


def test_directory_membership(wiki, expected_error):
    """同名の利用者を別IDで扱い、部署の直接所属・配下の所属と氏名の開示を区別する。"""
    from packages.backend.src.directory import roster

    wiki.admin = True
    root = group(wiki, "部署", name="上位部", leaders=["manager"], members=["peer"])
    child = group(wiki, "部署", name="下位課", parent=root["id"], leaders=["lead"], members=["reader"])
    team = group(wiki, parent=child["id"], name="開発", members=["engineer"])
    group(wiki, "部署", name="対象外", members=["outside"])
    for subject in ("manager", "peer", "lead", "reader", "engineer", "outside"):
        wiki.db.put(
            "profile", {"id": subject, "name": "同名", "display_name": subject + "表示", "private": "内部属性"}
        )
    admin = roster(wiki, root["id"])
    assert {r["membership"] for r in admin} == {"直接", "継承"}
    assert {r["group"] for r in admin} == {root["id"], child["id"], team["id"]}
    assert {r["subject"] for r in admin if r["name"] == "同名"} == {
        "manager",
        "peer",
        "lead",
        "reader",
        "engineer",
    }
    assert all("private" not in r for r in admin)
    wiki.admin, wiki.me = False, "manager"
    assert roster(wiki, root["id"]) == admin
    wiki.me = "peer"
    assert {r["subject"] for r in roster(wiki, root["id"])} == {"manager", "peer"}
    wiki.me = "outside"
    with expected_error(Problem, match="所属一覧"):
        roster(wiki, root["id"])
    local = group(wiki, members=["engineer"])
    target = next(r for r in roster(wiki, local["id"]) if r["subject"] == "engineer")
    assert target["name"] is None and target["display_name"] is None


DIRECTORY_RESTRICTED = "この操作を行う権限がありません。"
CHANGE_REFRESH = "影響範囲が変わりました。再確認してください。"
PROFILE_CONFLICT = "プロフィールが変更されました。再度確認してください。"
PROFILE_SUSPENDED = "このアカウントの利用は停止されています。"


def test_directory_invitation(checked_response, monkeypatch, expected_error):
    """招待は管理者に限定し、氏名・表示名を持つ結果を同じ利用者IDに安全に再登録できる。"""
    import io
    import json
    from unittest.mock import Mock

    import boto3

    from packages.database.src.store import transaction

    def snapshot():
        with transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    actor = ["admin", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    function = Mock()
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: function)
    monkeypatch.setenv("INVITE_FUNCTION", "directory-invite")
    body = {
        "email": "a" * 64 + "@" + "b" * 63 + "." + "c" * 63 + "." + "d" * 53 + ".invalid",
        "name": "𠮷" * 200,
        "display_name": "𠮷" * 199 + "名",
    }
    assert len(body["email"]) == 254
    for missing in body:
        incomplete = {k: v for k, v in body.items() if k != missing}
        with checked_response("invite-without-" + missing, "/api/invitations", json=incomplete) as response:
            issues = [(r["loc"], r["type"]) for r in response.json()["detail"]]
            assert issues == [(["body", missing], "missing")]
    actor[2] = False
    before = snapshot()
    with checked_response("invite-not-admin", "/api/invitations", json=body) as response:
        assert response.json() == {"detail": DIRECTORY_RESTRICTED}
        assert snapshot() == before
    function.invoke.assert_not_called()
    actor[2] = True
    invited = {"id": "member", "name": body["name"], "display_name": body["display_name"]}
    for key in ("invite", "repeat-invite"):
        function.invoke.return_value = {"Payload": io.BytesIO(b'{"subject":"member"}')}
        with checked_response(key, "/api/invitations", json=body) as response:
            assert response.json() == invited
            assert json.loads(function.invoke.call_args.kwargs["Payload"]) == body
    before = snapshot()
    function.invoke.return_value = {"Payload": io.BytesIO(b'{"conflict":true}')}
    with checked_response("invite-conflict", "/api/invitations", json=body) as response:
        assert response.json() == {"detail": "登録済みの利用者情報と一致しません。"}
        assert snapshot() == before
    function.invoke.return_value = {"FunctionError": "Unhandled"}
    with checked_response("invite-unavailable", "/api/invitations", json=body) as response:
        expected = "招待の結果を取得できません。同じ内容で再度お試しください。"
        assert response.json() == {"detail": expected}
        assert snapshot() == before
    department = {"kind": "部署", "name": "試験部", "leaders": ["admin"], "members": ["member"]}
    with checked_response("invite-department", "/api/groups", json=department) as response:
        group_ = response.json()
        saved = group_["kind"], group_["leaders"], group_["members"], group_["generation"]
        assert saved == ("部署", ["admin"], [invited["id"]], 1)
    url = "/api/groups/" + group_["id"] + "/members"
    with checked_response("invited-member", url) as response:
        assert any(r["name"] == body["name"] for r in response.json())
    actor[:] = ["other", False, False]
    with checked_response("invite-unrelated", url) as response:
        expected = "所属一覧が見つかりません。"
        assert response.json() == {"detail": expected}

    from packages.backend.src.wiki import Wiki
    from packages.database.src.objects import Objects

    with transaction(write=True) as db:
        observed = check_invitation_identity(Wiki(db, Objects(), "admin", admin=True), function, expected_error)
        assert observed == {
            "errors": [409, 503, 503, 503, 503, 503, 503],
            "resumed": "rejoined",
            "old_disabled": True,
        }


def check_invitation_identity(wiki, svc, expected_error):
    """再送と同名の別人を区別し、停止した本人を再送で復帰させない。"""
    import io

    from packages.backend.src.directory import invite
    from packages.backend.src.organization_changes import apply, preview
    from packages.backend.src.schemas import Invitation, OrganizationChange

    body = Invitation(email="member@example.invalid", name="同名", display_name="同じ表示")

    def result(subject):
        svc.invoke.return_value = {"Payload": io.BytesIO(('{"subject":"%s"}' % subject).encode())}

    result("first")
    first = invite(wiki, body)
    result("first")
    assert invite(wiki, body) == first
    result("second")
    second = invite(wiki, body.model_copy(update={"email": "second@example.invalid"}))
    assert first["id"] != second["id"] and first["display_name"] == second["display_name"]
    change = OrganizationChange(action="利用停止", target=first["id"])
    receipt = preview(wiki, change)["receipt"]
    apply(wiki, change, receipt)
    before = {key: wiki.db.rows(key) for key in ("profile", "governance", "org-audit")}
    result("first")
    with expected_error(Problem) as failure:
        invite(wiki, body)
    assert failure.value.code == 409
    errors = [failure.value.code]
    assert {key: wiki.db.rows(key) for key in before} == before
    assert not wiki.row("profile", second["id"]).get("disabled")
    assert all("@" not in str(profile) for profile in before["profile"])
    from botocore.exceptions import EndpointConnectionError

    for malformed in (
        b"not-json",
        b"{}",
        b'{"subject":""}',
        b'{"subject":42}',
        b'{"subject":"private@example.invalid"}',
    ):
        svc.invoke.return_value = {"Payload": io.BytesIO(malformed)}
        with expected_error(Problem) as failure:
            invite(wiki, body)
        assert failure.value.code == 503
        errors.append(failure.value.code)
        assert {key: wiki.db.rows(key) for key in before} == before
    svc.invoke.side_effect = EndpointConnectionError(endpoint_url="https://example.invalid")
    with expected_error(Problem) as failure:
        invite(wiki, body)
    assert failure.value.code == 503
    errors.append(failure.value.code)
    assert {key: wiki.db.rows(key) for key in before} == before
    svc.invoke.side_effect = None
    # 返された同じsubだけが再登録される。別の同名者や停止済み主体を復活させない。
    result(second["id"])
    assert invite(wiki, body.model_copy(update={"email": "second@example.invalid"})) == second
    assert {key: wiki.db.rows(key) for key in before} == before
    # 同じ連絡先が新しいsubに再割当された場合、旧主体の停止・所属・権限を引き継がない。
    result("rejoined")
    resumed = invite(wiki, body)
    assert resumed["id"] == "rejoined" != first["id"]
    assert not wiki.row("profile", resumed["id"]).get("disabled")
    from packages.backend.src.organization_changes import administrators

    roles = administrators(wiki.db)
    assert first["id"] in roles["disabled"] and resumed["id"] not in roles.get("roles", {})
    assert all(resumed["id"] not in g["members"] + g["leaders"] for g in wiki.db.rows("group"))
    assert all("@" not in str(profile) for profile in wiki.db.rows("profile"))
    return {"errors": errors, "resumed": resumed["id"], "old_disabled": first["id"] in roles["disabled"]}


def test_cognito_invitation_retry(monkeypatch, expected_error):
    """招待の再試行で同じCognitoアカウントを確認し、異なる氏名への置換や二重送信を防ぐ。"""
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src import directory

    client = Mock()
    monkeypatch.setenv("POOL", "test")
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: client)
    event = {"email": "example@example.invalid", "name": "氏名", "display_name": "表示名"}
    attrs = [
        {"Name": k, "Value": v}
        for k, v in {"email": event["email"], "name": "氏名", "nickname": "表示名", "sub": "123"}.items()
    ]
    client.admin_create_user.return_value = {"User": {"Attributes": attrs, "Enabled": True}}
    assert directory.provision(event, None) == {"subject": "123"}
    assert client.admin_create_user.call_args.kwargs["DesiredDeliveryMediums"] == ["EMAIL"]
    client.admin_create_user.side_effect = ClientError(
        {"Error": {"Code": "UsernameExistsException"}}, "AdminCreateUser"
    )
    client.admin_get_user.return_value = {"UserAttributes": attrs, "Enabled": True}
    assert directory.provision(event, None) == {"subject": "123"}
    assert directory.provision({**event, "name": "別人"}, None) == {"conflict": True}
    client.admin_create_user.side_effect = ClientError(
        {"Error": {"Code": "TooManyRequestsException"}}, "AdminCreateUser"
    )
    with expected_error(ClientError):
        directory.provision(event, None)


def test_move_and_remove_group(wiki, expected_error):
    """移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。"""
    from packages.backend.src.organization_changes import apply, preview
    from packages.backend.src.schemas import OrganizationChange

    old = group(wiki, "部署")
    new = group(wiki, "部署")
    third = group(wiki, "部署")
    project = group(wiki, parent=old["id"])
    first = doc(wiki, project)
    command = OrganizationChange(action="移管", target=project["id"], parent=new["id"])
    with expected_error(Problem):
        preview(wiki, command)
    wiki.admin = True
    initial = preview(wiki, command)
    assert initial["documents"] == [first["id"]]
    second = doc(wiki, project)
    with expected_error(Problem, match="影響範囲"):
        apply(wiki, command, initial["receipt"])
    current = preview(wiki, command)
    alternate = OrganizationChange(action="移管", target=project["id"], parent=third["id"])
    stale = preview(wiki, alternate)
    event = apply(wiki, command, current["receipt"])
    assert apply(wiki, command, current["receipt"]) == event and len(wiki.db.rows("org-audit")) == 1
    assert wiki.row("group", project["id"])["parent"] == new["id"]
    assert wiki.row("doc", second["id"])["access_epoch"] == 1
    assert wiki.row("doc", first["id"])["sequence"] == first["sequence"] + 1
    with expected_error(Problem, match="影響範囲"):
        apply(wiki, alternate, stale["receipt"])
    cycle = OrganizationChange(action="移管", target=new["id"], parent=new["id"])
    with expected_error(Problem, match="移管先"):
        preview(wiki, cycle)
    deletion = OrganizationChange(action="削除", target=new["id"])
    with expected_error(Problem, match="使用中"):
        apply(wiki, deletion, preview(wiki, deletion)["receipt"])
    deletion = OrganizationChange(action="削除", target=old["id"])
    receipt = preview(wiki, deletion)["receipt"]
    assert apply(wiki, deletion, receipt) == apply(wiki, deletion, receipt)
    assert wiki.db.get("group", old["id"]) is None


def test_admin_role_change(client, checked_response, request, http_assertions):
    """管理権限の剥奪を次の要求で反映し、自己剥奪、古い確認結果と非権限者による再送を拒否する。"""
    import json
    from concurrent.futures import ThreadPoolExecutor

    from packages.database.src.store import transaction
    from packages.tools.testing.http_trace import CASE_OPERATIONS

    with transaction(write=True) as db:
        for key in ("operator", "other"):
            db.put("profile", {"id": key, "name": "利用者", "display_name": key})
    user = ["operator", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)
    route = "/api/organization-changes"
    command = {"action": "付与", "target": "other"}

    def prepare(key, change, generation):
        with checked_response(key, route + "/preview", json=change) as response:
            preview = response.json()
            scope = preview["groups"], preview["documents"], preview["references"]
            assert (preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)
        return {"change": change, "receipt": preview["receipt"]}

    payload = prepare("role-grant-preview", command, 0)
    with checked_response("role-grant", route, json=payload) as response:
        grant = response.json()
        seen = grant["command"], grant["actor"], grant["id"], grant["impact"]["receipt"]
        assert seen == (command | {"parent": None}, "operator", payload["receipt"], payload["receipt"])
    with checked_response("role-repeat", route, json=payload) as response:
        assert response.json() == grant
    user[:] = ["other", False, False]
    with checked_response("role-after-grant", "/api/me") as response:
        assert response.json() == {"subject": "other", "auditor": False, "admin": True}
    stale = prepare("role-previous-preview", {"action": "剥奪", "target": "operator"}, 1)
    revoke = {"action": "剥奪", "target": "other"}
    with checked_response("role-self", route + "/preview", json=revoke) as response:
        assert response.json() == {"detail": "自分の管理権限は変更できません。"}
    user[:] = ["operator", False, True]
    revoked = prepare("role-revoke-preview", revoke, 1)
    with checked_response("role-revoke", route, json=revoked) as response:
        audit = response.json()
        seen = audit["command"], audit["actor"], audit["id"], audit["impact"]["generation"]
        assert seen == (revoke | {"parent": None}, "operator", revoked["receipt"], 1)
    with checked_response("role-mismatch", route, json=revoked | {"receipt": "0" * 64}) as response:
        assert response.json() == {"detail": CHANGE_REFRESH}
    user[:] = ["other", False, True]
    with checked_response("role-after-revoke", "/api/me") as response:
        assert response.json() == {"subject": "other", "auditor": False, "admin": False}
    with checked_response("role-previous-submit", route, json=stale) as response:
        assert response.json() == {"detail": DIRECTORY_RESTRICTED}
    with checked_response("role-policy", "/api/approval-policy") as response:
        expected = "管理者権限が必要です。"
        assert response.json() == {"detail": expected}

    user[:] = ["operator", False, True]

    def register(key, kind, name):
        data = {"kind": kind, "name": name, "leaders": ["operator"]}
        with checked_response(key, "/api/groups", json=data) as response:
            group_ = response.json()
            seen = group_["kind"], group_["name"], group_["leaders"], group_["generation"]
            assert seen == (kind, name, ["operator"], 1)
        return group_["id"]

    left = register("role-first", "部署", "第一部")
    right = register("role-second", "部署", "第二部")
    target = register("role-source", "プロジェクト", "移管対象")
    candidates = [
        prepare(key, {"action": "移管", "target": target, "parent": parent}, 1)
        for key, parent in (("role-preview-first", left), ("role-preview-second", right))
    ]
    distinct = left != right and candidates[0]["receipt"] != candidates[1]["receipt"]
    assert distinct
    start = len(request.node.user_properties)
    with ThreadPoolExecutor(max_workers=2) as workers:
        responses = list(workers.map(lambda body: client.post(route, json=body), candidates))
    assert sorted(r.status_code for r in responses) == [200, 409]
    records = [raw for field, raw in request.node.user_properties[start:] if field == "http_trace"]
    assert len(records) == 2
    # 完了順は不定。成功と競合が一つずつであることを確認して同じ応答に戻す。
    for recorded in records:
        code = json.loads(recorded)["route"][2]
        [(response, submitted)] = [
            (r, data) for r, data in zip(responses, candidates, strict=True) if r.status_code == code
        ]
        key = "role-moved" if code == 200 else "role-conflict"
        operation = CASE_OPERATIONS[request.node.nodeid][key]
        observed_status = response.status_code
        with http_assertions(key, operation, recorded):
            assert observed_status == operation.route[2]
            if code == 200:
                result = response.json()
                seen = result["command"], result["id"], result["actor"], result["impact"]["generation"]
                assert seen == (submitted["change"], submitted["receipt"], "operator", 1)
            else:
                assert response.json() == {"detail": CHANGE_REFRESH}
    with transaction() as db:
        [audit] = [e for e in db.rows("org-audit") if e["command"]["target"] == target]
        consistent = audit == result and db.get("group", target)["parent"] == result["command"]["parent"]
        assert consistent


def test_notification_organizations(client, checked_response):
    """公開通知には閲覧者が参照できる部署・プロジェクト名だけを表示する。"""
    from packages.database.src.store import transaction

    user = ["operator", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)
    unit = {"kind": "部署", "name": "公開部署", "leaders": ["operator"]}
    with checked_response("notice-unit", "/api/groups", json=unit) as response:
        root = response.json()
        seen = (root["kind"], root["name"], root["leaders"], root["generation"])
        assert seen == ("部署", "公開部署", ["operator"], 1)
    team = {"kind": "プロジェクト", "name": "所属者だけの名称", "parent": root["id"], "leaders": ["operator"]}
    with checked_response("notice-team", "/api/groups", json=team) as response:
        project = response.json()
        seen = (project["kind"], project["name"], project["parent"], project["leaders"], project["generation"])
        assert seen == ("プロジェクト", "所属者だけの名称", root["id"], ["operator"], 1)
    with checked_response("notice-document", "/api/documents", json={"project": project["id"]}) as response:
        document = response.json()
        seen = (document["project"], document["sequence"], document["draft"], document["published"])
        assert seen == (project["id"], 1, None, None)
    path = "/api/documents/" + document["id"]
    content = {"expected": 1, "title": "全員向けのお知らせ", "sections": [{"heading": "案内", "text": "本文"}]}
    with checked_response("notice-publication", path + "/revisions", json=content) as response:
        revision = response.json()
        seen = (revision["id"], revision["sequence"], revision["draft"], bool(revision["published"]))
        assert seen == (document["id"], 2, None, True)
    with transaction(write=True) as db:
        db.put("notice", {"id": revision["published"], "document": document["id"]})
    expected_notice = (document["id"], revision["published"], "全員向けのお知らせ")
    with checked_response("notice-for-member", "/api/notices") as response:
        [notice] = response.json()
        seen = (notice["id"], notice["revision"], notice["title"])
        assert seen == expected_notice and notice["organizations"] == ["公開部署", "所属者だけの名称"]
    user[:] = ["outside", False, False]
    with checked_response("notice-for-outsider", "/api/notices") as response:
        [notice] = response.json()
        seen = (notice["id"], notice["revision"], notice["title"])
        visible = (notice["organizations"], "所属者だけの名称" in str(notice))
        assert (seen, visible) == (expected_notice, (["公開部署"], False))


def test_revoked_publication_approver(wiki, expected_error):
    """二段階の公開承認で先行管理者を剥奪した場合は、最後の承認と公開を拒否する。"""
    project = group(wiki, leaders=["owner", "lead"], members=["other"])
    draft = update(wiki, doc(wiki, project, steps=["admin", "project_leader"]))
    wiki.me, wiki.admin = "other", True
    wiki.vote(draft["id"], draft["draft"], True)
    wiki.me, wiki.admin = "lead", False
    assert wiki.prior_voter("admin", draft, "other")
    wiki.db.put("governance", {"id": "administrators", "generation": 1, "roles": {"other": False}})
    with expected_error(Problem, match="承認者が変更"):
        wiki.vote(draft["id"], draft["draft"], True)
    assert wiki.row("doc", draft["id"])["published"] is None
    assert wiki.row("rev", draft["draft"])["votes"] == ["other"]


INQUIRY_NO_PERMISSION = "この操作を行う権限がありません。"
INQUIRY_NO_BODY = "本文は受け付けません。"
INQUIRY_NO_EVENT = "履歴が見つかりません。"
INQUIRY_NO_RECEIPT = "受付がありません。"
INQUIRY_CONFLICT = "別の操作が確定しました。一覧を更新してください。"


def test_activity_inquiry_access(checked_response, checked_http):
    """本人の履歴・所属監査・運営受付を分け、失効後の詳細と問い合わせを拒否し本文とトークンを保存しない。"""
    from uuid import UUID, uuid4

    from packages.database.src.store import transaction

    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    team_input = {
        "kind": "プロジェクト",
        "name": "機密の部署",
        "leaders": ["owner"],
        "members": ["reader", "auditor"],
    }
    with checked_response("activity-project", "/api/groups", json=team_input) as response:
        team = response.json()
        seen = team["leaders"], sorted(team["members"]), team["generation"]
        assert seen == (["owner"], ["auditor", "reader"], 1)
    with checked_response("activity-document", "/api/documents", json={"project": team["id"]}) as response:
        doc = response.json()
        seen = doc["project"], doc["sequence"], doc["published"], doc["draft"]
        assert seen == (team["id"], 1, None, None)
    path = "/api/documents/" + doc["id"]
    revision = {
        "expected": doc["sequence"],
        "title": "秘密の件名",
        "sections": [{"heading": "個人情報", "text": "非公開の本文"}],
    }
    with checked_response("activity-publish", path + "/revisions", json=revision) as response:
        published = response.json()
        seen = published["id"], published["sequence"], bool(published["published"]), published["draft"]
        assert seen == (doc["id"], 2, True, None)
    actor[:] = ["reader", False, False]
    with checked_response("activity-read", path) as response:
        view = response.json()
        seen = view["document"], view["id"], view["status"], view["title"]
        assert seen == (doc["id"], published["published"], "公開済み", revision["title"])

    def verify_activity(response):
        body = response.json()
        assert len(body) == 1 and body[0]["kind"] == "閲覧"

    mine = checked_http("personal-activity", "/api/activity", verify_activity).json()
    [event] = [r for r in mine if r["kind"] == "閲覧"]
    trace = event["trace"]
    UUID(trace)
    detail = "/api/activity/" + trace
    with checked_response("activity-detail", detail) as response:
        assert response.json() == [event]
    with checked_response("activity-org-restricted", "/api/activity?scope=organization") as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    with checked_response(
        "activity-body", detail + "/inquiries", json={"body": "Bearer private-token"}
    ) as response:
        assert response.json() == {"detail": INQUIRY_NO_BODY}
    with checked_response("submit-inquiry", detail + "/inquiries") as submitted:
        record = submitted.json()
        seen = record["trace"], record["reporter"], record["status"]
        assert seen == (trace, "reader", "受付")
    with checked_response("repeat-inquiry", detail + "/inquiries") as response:
        assert response.json() == submitted.json()
    with checked_response("activity-inbox-restricted", "/api/inquiries") as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    actor[:] = ["other", True, True]
    org_detail = detail + "?scope=organization"
    org_submit = detail + "/inquiries?scope=organization"
    with checked_response("activity-other", detail) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    with checked_response("activity-outside", org_detail) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    with checked_response("activity-outside-submit", org_submit) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    with checked_response("activity-outside-audit", path + "/audit") as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    actor[:] = ["auditor", True, False]
    with checked_response("activity-member", org_detail) as response:
        assert response.json() == [event]
    actor[:] = ["owner", False, True]
    roster = {
        "kind": "プロジェクト",
        "name": "機密の部署",
        "leaders": ["owner"],
        "members": ["reader"],
        "expected": team["generation"],
    }
    with checked_response("activity-roster", "/api/groups/" + team["id"], json=roster) as response:
        saved_team = response.json()
        seen = saved_team["id"], saved_team["members"], saved_team["generation"]
        assert seen == (team["id"], ["reader"], team["generation"] + 1)
    actor[:] = ["auditor", True, False]
    with checked_response("activity-former", org_detail) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    with checked_response("activity-former-submit", org_submit) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    with checked_response("activity-unknown", "/api/activity/" + str(uuid4())) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
    actor[:] = ["owner", False, True]
    with checked_response("received-inquiry", "/api/inquiries") as response:
        assert response.json() == [submitted.json()]
    with transaction() as db:
        [saved] = db.rows("inquiry")
        [record] = db.rows("inquiry-audit")
        assert record == {
            "id": saved["id"],
            "actor": "reader",
            "trace": trace,
            "time": saved["time"],
            "operation": "受付",
        }
    assert set(saved) == {"id", "reporter", "time", "trace", "status"}
    includes_private_data = any(
        value in str(saved) + str(event) for value in ("秘密の件名", "非公開の本文", "private-token", "機密の部署")
    )
    assert not includes_private_data


def test_answer_handoff_requires_owner(checked_response):
    """根拠不足の問い合わせは明示操作時だけ生成され、質問・本文や他人の受付番号を引き継がない。"""
    from packages.database.src.store import transaction

    actor = ["reader", False, False]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    with checked_response("handoff-question", "/api/answers", json={"query": "合成の非公開語句"}) as response:
        result = response.json()
        seen = result["status"], result["citations"], bool(result["request_id"]), bool(result["inquiry_proof"])
        assert seen == ("根拠不足", [], True, True)
    trace = result["request_id"]
    with transaction() as db:
        assert db.rows("inquiry") == []
        assert db.rows("answer-receipt") == []
    path = f"/api/activity/{trace}/inquiries?scope=self"
    headers = {"X-Fumitsugi-Answer": result["inquiry_proof"]}

    def snapshot():
        with transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    unchanged = snapshot()
    actor[0] = "other"
    with checked_response("handoff-other", path, headers=headers) as response:
        assert response.json() == {"detail": INQUIRY_NO_EVENT}
        assert snapshot() == unchanged
    actor[0] = "reader"
    for key, target, options in (
        ("handoff-no-proof", path, {}),
        ("handoff-empty-proof", path, {"headers": {"X-Fumitsugi-Answer": ""}}),
        ("handoff-wrong-proof", path, {"headers": {"X-Fumitsugi-Answer": "not-proof"}}),
        ("handoff-other-scope", path.replace("scope=self", "scope=organization"), {"headers": headers}),
    ):
        with checked_response(key, target, **options) as response:
            assert response.json() == {"detail": INQUIRY_NO_EVENT}
            assert snapshot() == unchanged
    with checked_response("handoff-body", path, headers=headers, json={"question": "送信しない"}) as response:
        assert response.json() == {"detail": INQUIRY_NO_BODY}
        assert snapshot() == unchanged
    with checked_response("handoff-owner", path, headers=headers) as response:
        inquiry = response.json()
        seen = inquiry["reporter"], inquiry["trace"], inquiry["status"]
        assert seen == ("reader", trace, "受付")
    with checked_response("handoff-repeat", path, headers=headers) as response:
        assert response.json() == inquiry
    assert inquiry.keys() == {"id", "reporter", "trace", "time", "status"}


def test_inquiry_thread(checked_response):
    """問い合わせの担当交代後は旧担当の回答を拒み、回答の再送・完了の重複でも履歴と通知を増やさない。"""
    from packages.database.src.store import transaction

    actor = ["reporter", False, False]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    with checked_response("thread-question", "/api/answers", json={"query": "個人の質問"}) as response:
        answer = response.json()
        seen = answer["status"], answer["citations"], bool(answer["request_id"]), bool(answer["inquiry_proof"])
        assert seen == ("根拠不足", [], True, True)
    submit = "/api/activity/" + answer["request_id"] + "/inquiries"
    headers = {"X-Fumitsugi-Answer": answer["inquiry_proof"]}
    with checked_response("thread-submit", submit, headers=headers) as response:
        receipt = response.json()
        seen = receipt["reporter"], receipt["trace"], receipt["status"]
        assert seen == ("reporter", answer["request_id"], "受付")
    path = "/api/inquiry-threads"
    thread = path + "/" + receipt["id"]

    actor[0] = "other"
    with checked_response("unrelated-inquiries", path) as response:
        assert response.json() == []
    with checked_response("thread-unrelated", thread, json=dict(action="引受", expected=0)) as response:
        assert response.json() == {"detail": INQUIRY_NO_RECEIPT}
    actor[:] = ["one", False, True]
    with checked_response("take-inquiry", thread, json=dict(action="引受", expected=0)) as response:
        row = response.json()
        seen = row["assignee"], row["status"], row["generation"]
        assert seen == ("one", "対応中", 1)
    actor[0] = "two"
    with checked_response("handover-inquiry", thread, json=dict(action="引継", expected=1)) as response:
        row = response.json()
        seen = row["assignee"], row["status"], row["generation"]
        assert seen == ("two", "対応中", 2)
    actor[0] = "one"
    former = dict(action="回答", expected=1, answer="旧回答")
    with checked_response("thread-stale-answer", thread, json=former) as response:
        assert response.json() == {"detail": INQUIRY_CONFLICT}
    with checked_response("thread-former-answer", thread, json=former | {"expected": 2}) as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    actor[0] = "two"
    reply = dict(action="回答", expected=2, answer="処理しました")
    with checked_response("answer-inquiry", thread, json=reply) as response:
        row = response.json()
        seen = row["status"], row["generation"], row["answer"]
        assert seen == ("回答済み", 3, reply["answer"])
    with checked_response("thread-repeat-answer", thread, json=reply) as response:
        assert response.json() == {"detail": INQUIRY_CONFLICT}
    actor[0] = "one"
    with checked_response("thread-former-reads", path) as response:
        [hidden] = response.json()
        seen = hidden["id"], hidden["answer"], hidden["history"], hidden["generation"]
        assert seen == (receipt["id"], None, [], 3)
    with checked_response("thread-inbox", "/api/inquiries") as response:
        [summary] = response.json()
        seen = summary, reply["answer"] in response.text
        assert seen == (receipt | {"status": "回答済み"}, False)
    actor[:] = ["other", False, False]
    with checked_response("thread-answer-outsider", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    actor[:] = ["reporter", False, False]
    with checked_response("thread-answer-feed", "/api/messages") as response:
        feed = response.json()
        [notice] = feed["items"]
        seen = notice["kind"], notice["title"], notice["action"], notice["read"], feed["unread"], feed["pending"]
        assert seen == ("問い合わせ回答", "回答を確認してください", True, False, 1, 1)
    with checked_response("thread-reporter", path) as response:
        [visible] = response.json()
        seen = visible["id"], visible["answer"], visible["generation"], visible["actions"]
        assert seen == (receipt["id"], reply["answer"], 3, ["確認"])
    with checked_response("close-inquiry", thread, json=dict(action="確認", expected=3)) as response:
        row = response.json()
        assert (row["status"], row["generation"]) == ("完了", 4)
    with checked_response("thread-answer-after-close", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    with checked_response("thread-repeat-close", thread, json=dict(action="確認", expected=3)) as response:
        assert response.json() == {"detail": INQUIRY_CONFLICT}
    with transaction() as db:
        assert len(db.rows("inquiry-notice")) == 1
        assert len(db.rows("inquiry-audit")) == 5
        includes_question = "個人の質問" in str(db.rows("inquiry"))
        assert not includes_question


def test_access_withdrawal(client, checked_response, monkeypatch):
    """閲覧申請の取下げと差戻しの後に本人だけが理由を読め、前回の決裁を次の申請に使えない。"""
    from packages.database.src.store import transaction
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, _, key, generation = setup_lifecycle(client, checked_response, "pending", login, model=True)
    route = "/api/access-requests/" + key
    submit = path + "/access-requests"
    with checked_response("access-feed-applicant-no-review", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    with checked_response("repeat-pending", submit) as response:
        pending = response.json()
        assert (pending["id"], pending["generation"], pending["status"]) == (key, generation, "承認待ち")
    login("approver")
    from packages.database.src.store import Store

    scans, stamps = [], []
    original_sql, original_stamp = Store.sql, Store.read_stamp

    def sql(db, query, args=()):
        if query == "SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id" and args == ("doc",):
            scans.append(db.conn)
        return original_sql(db, query, args)

    def stamp(db):
        observed = original_stamp(db)
        stamps.append((db.conn, observed))
        return observed

    with monkeypatch.context() as observed:
        observed.setattr(Store, "sql", sql)
        observed.setattr(Store, "read_stamp", stamp)
        with checked_response("access-feed-approval", "/api/messages") as response:
            feed = response.json()
            [notice] = feed["items"]
            seen = (
                notice["kind"],
                notice["target"],
                notice["title"],
                notice["read"],
                feed["unread"],
                feed["pending"],
            )
            assert seen == ("閲覧承認依頼", key, "運用手順", False, 1, 1)
    # 共有原本は1回だけ取得し、同じ取引の物理版を再照合する。
    [connection] = scans
    [(stamp_connection, physical)] = stamps
    assert connection is stamp_connection and physical[("doc", path.rsplit("/", 1)[-1])] > 0
    with checked_response("access-feed-approval-read", "/api/messages/" + notice["id"] + "/read") as response:
        feed = response.json()
        [notice] = feed["items"]
        seen = notice["kind"], notice["target"], notice["title"], notice["read"], feed["unread"], feed["pending"]
        assert seen == ("閲覧承認依頼", key, "運用手順", True, 0, 1)
    with checked_response("approver-withdraw", route + "/withdrawal", json={"expected": generation}) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    applicant = "reader"
    login(applicant)
    with checked_response("withdraw-access", route + "/withdrawal", json={"expected": generation}) as response:
        body = response.json()
        seen = body["id"], body["author"], body["status"], body["generation"]
        assert seen == (key, applicant, "取下げ", generation + 1)
    with checked_response("repeat-withdraw", route + "/withdrawal", json={"expected": generation}) as response:
        assert response.json() == {"detail": "申請状態が変わりました。"}
    with checked_response("resubmit-access", submit) as response:
        next_request = response.json()
        seen = next_request["id"], next_request["generation"], next_request["status"], next_request["votes"]
        assert seen == (key, generation + 2, "承認待ち", [])
    login("approver")
    stale = {"expected": generation, "accept": True}
    with checked_response("prior-access-vote", route + "/votes", json=stale) as response:
        assert response.json() == {"detail": "申請状態または承認経路が変わりました。"}
    reject = {"expected": next_request["generation"], "accept": False, "reason": "所属を再確認"}
    with checked_response("return-access", route + "/votes", json=reject) as response:
        returned = response.json()
        seen = returned["id"], returned["status"], returned["generation"], returned["votes"]
        assert seen == (key, "差戻し", generation + 3, [])
    with checked_response("access-feed-reviewer-no-return", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    with checked_response("reviewer-list", "/api/access-requests") as response:
        [task] = response.json()
        assert task["id"] == key and reject["reason"] not in response.text
    login("reader")
    with checked_response("access-feed-return", "/api/messages") as response:
        feed = response.json()
        [notice] = feed["items"]
        seen = notice["kind"], notice["target"], notice["title"], notice["read"], feed["unread"], feed["pending"]
        assert seen == ("閲覧差戻し", key, "運用手順", False, 1, 1)
    with checked_response("access-feed-return-read", "/api/messages/" + notice["id"] + "/read") as response:
        feed = response.json()
        [notice] = feed["items"]
        seen = notice["kind"], notice["target"], notice["title"], notice["read"], feed["unread"], feed["pending"]
        assert seen == ("閲覧差戻し", key, "運用手順", True, 0, 1)
    with checked_response("applicant-list", "/api/access-requests") as response:
        [task] = response.json()
        assert (task["id"], task["decision"]["reason"]) == (key, reject["reason"])
    with checked_response("after-rejection", submit) as response:
        fresh = response.json()
        seen = fresh["id"], fresh["status"], fresh["generation"], fresh["votes"]
        assert seen == (key, "承認待ち", generation + 4, [])
    login("approver")
    with checked_response("reassigned-feed-before", "/api/messages") as response:
        [current_notice] = response.json()["items"]
        assert (current_notice["kind"], current_notice["target"]) == ("閲覧承認依頼", key)
    with checked_response("reassigned-read-before", "/api/messages/" + current_notice["id"] + "/read") as response:
        feed = response.json()
        assert (feed["items"][0]["read"], feed["unread"], feed["pending"]) == (True, 0, 1)
    login("owner")
    with checked_response("reassigned-team-before", "/api/groups") as response:
        [team] = [group for group in response.json() if group["name"] == "編集担当"]
        assert (team["leaders"], team["generation"]) == (["owner", "approver"], 1)
    replacement = {
        "kind": team["kind"],
        "name": team["name"],
        "leaders": ["owner"],
        "viewers": team["viewers"],
        "expected": team["generation"],
    }
    with checked_response("reassigned-team-change", "/api/groups/" + team["id"], json=replacement) as response:
        roster = response.json()
        assert (roster["leaders"], roster["generation"]) == (["owner"], 2)
    login("approver")
    with checked_response("reassigned-former-feed", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    login("owner")
    with checked_response("reassigned-active-request", "/api/access-requests") as response:
        [task] = response.json()
        seen = (task["id"], task["status"], task["generation"], task["can_vote"])
        assert seen == (key, "承認待ち", fresh["generation"], True)
    with checked_response("reassigned-active-feed", "/api/messages") as response:
        feed = response.json()
        [current_notice] = feed["items"]
        seen = (current_notice["kind"], current_notice["target"], current_notice["title"], feed["pending"])
        assert seen == ("閲覧承認依頼", key, "運用手順", 1)
    with transaction() as db:
        assert {r["status"] for r in db.rows("access-history")} == {"差戻し", "取下げ"}
        from packages.backend.src.insights import audit_rows
        from packages.backend.src.wiki import Wiki

        [event] = audit_rows(
            Wiki(db, None, "owner", True), None, None, None, path.rsplit("/", 1)[-1], "閲覧差戻し"
        )
        decision_key = "access/" + key + "/" + str(returned["generation"])
        assert event["decision"]["id"] == decision_key
        assert event["decision"]["reason_recorded"] and event["decision"]["actor"] == "approver"
        assert db.get("decision", decision_key)["reason"] == reject["reason"]
        assert reject["reason"] not in str(event)


def test_publication_withdrawal(client, checked_response, monkeypatch, tmp_path, request):
    """本人の公開取下げ後は古い承認を拒否し、差戻し理由を本人の作業画面だけに表示する。"""
    from packages.backend.src import worker
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, _, _ = setup_lifecycle(client, checked_response, "draft", login)
    withdraw = path + "/withdrawal"
    version = {"expected": vote["expected"]}
    login("approver")
    with checked_response("reviewer-withdraw", withdraw, json=version) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    login("owner")
    with checked_response("withdraw-publication", withdraw, json=version) as response:
        record = response.json()
        seen = record["draft"], record["published"], record["sequence"]
        assert seen == (None, None, version["expected"] + 1)
    with checked_response("repeat-publication-withdraw", withdraw, json=version) as response:
        assert response.json() == {"detail": "承認状態が変わりました。"}
    proposal = {
        "expected": record["sequence"],
        "title": "再提出",
        "sections": [{"heading": "案内", "text": "確認"}],
    }
    with checked_response("resubmit-publication", path + "/revisions", json=proposal) as response:
        new = response.json()
        seen = new["sequence"], new["published"], bool(new["draft"]), new["draft"] != vote["revision"]
        assert seen == (record["sequence"] + 1, None, True, True)
    login("approver")
    with checked_response("prior-publication-vote", path + "/votes", json=vote) as response:
        assert response.json() == {"detail": "承認状態が変わりました。"}
    reject = dict(expected=new["sequence"], revision=new["draft"], accept=False, reason="確認待ち")
    with checked_response("return-publication", path + "/votes", json=reject) as response:
        returned = response.json()
        state = returned["sequence"], returned["draft"], returned["published"]
        assert state == (new["sequence"] + 1, None, None)
    with checked_response("reviewer-workspace", path, params={"workspace": "true"}) as response:
        viewed = response.json()
        assert viewed["id"] == new["draft"] and reject["reason"] not in response.text
    login("owner")
    with checked_response("owner-workspace", path, params={"workspace": "true"}) as response:
        viewed = response.json()
        assert (viewed["id"], viewed["decision"]["reason"]) == (new["draft"], reject["reason"])

    document = path.rsplit("/", 1)[-1]
    with checked_response("returned-publication-feed", "/api/messages") as response:
        feed = response.json()
        [item] = feed["items"]
        seen = item["kind"], item["target"], item["title"], item["read"], feed["unread"], feed["pending"]
        assert seen == ("公開差戻し", document, proposal["title"], False, 1, 1)
    login("reader")
    with checked_response("returned-publication-non-owner", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    login("owner")
    resubmit = proposal | {"expected": returned["sequence"], "title": "公開の合成確認"}
    with checked_response("notice-resubmit-publication", path + "/revisions", json=resubmit) as response:
        ready = response.json()
        assert ready["published"] is None and ready["draft"] != new["draft"]
    login("approver")
    approval = dict(expected=ready["sequence"], revision=ready["draft"], accept=True)
    with checked_response("notice-accept-publication", path + "/votes", json=approval) as response:
        assert response.json()["published"] == ready["draft"]
    worker.process(ready["draft"])
    login("owner")
    with checked_response("published-document-feed", "/api/messages") as response:
        feed = response.json()
        [item] = feed["items"]
        seen = item["kind"], item["target"], item["title"], item["read"], feed["unread"], feed["pending"]
        assert seen == ("公開", document, resubmit["title"], False, 1, 0)
    login("outside")
    with checked_response("published-document-outsider", "/api/messages") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    from packages.backend.src.insights import audit_rows
    from packages.backend.src.wiki import Wiki
    from packages.database.src.store import transaction

    with transaction() as db:
        [event] = audit_rows(Wiki(db, None, "owner", True), None, None, None, document, "差戻し")
        assert event["revision"] == reject["revision"] and event["revision"] != ready["draft"]
        assert event["decision"]["id"] == "publication/" + reject["revision"]
        assert event["decision"]["reason_recorded"] and event["decision"]["actor"] == "approver"
        assert reject["reason"] not in str(event)

    import json

    from tests.notice_coherence125 import check_coherence

    # 別の合成DBで公開版と承認待ち版が共存する通知を同時更新から保護する。
    with monkeypatch.context() as isolated:
        measured = check_coherence(isolated, tmp_path)
    request.node.user_properties.append(("notification_coherence125", json.dumps(measured, ensure_ascii=False)))


def test_dictionary_scope(wiki, expected_error):
    """分類値の別名・判定語・除外語を表示範囲内で使い、同名の別分類や権限に影響させない。"""
    from packages.frontend.src.web_app.editor import suggestions

    wiki.admin = True
    wiki.configure("field", "unit", {"label": "分類", "visibility": "所属者", "expected": 0})
    first = group(
        wiki, "unit", name="企画", members=["reader"], aliases=["PLAN"], keywords=["立案"], exclusions=["中止"]
    )
    other = group(wiki, "unit", name="企画", aliases=["PLAN"])
    assert set(suggestions("ｐｌａｎ", wiki.groups())) == {first["id"], other["id"]}
    assert suggestions("中止 立案", wiki.groups()) == {}
    wiki.me = "reader"
    wiki.admin = False
    assert suggestions("立案", wiki.groups()) == {first["id"]: "立案"}
    assert suggestions("企画", wiki.groups()) == {first["id"]: "企画"}
    with expected_error(Problem):
        wiki.group({**first, "expected": 1, "keywords": []}, first["id"])
    with expected_error(Problem):
        group(wiki, keywords=["立案"])
    wiki.me = "owner"
    wiki.admin = True
    wiki.group({**first, "expected": 1, "keywords": ["新用語"]}, first["id"])
    assert not suggestions("立案", wiki.groups())


def test_personal_shelf(client, checked_response):
    """最近開いた文書とお気に入りを本人ごとに分け、削除後も監査を保持し、失効後は題名を隠す。"""
    from packages.database.src.store import transaction
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, _, _ = setup_lifecycle(client, checked_response, "draft", login)
    document = path.rsplit("/", 1)[-1]
    login("approver")
    with checked_response("shelf-publish", path + "/votes", json=vote) as response:
        row = response.json()
        seen = (row["id"], row["published"], row["draft"], row["sequence"])
        assert seen == (document, vote["revision"], None, vote["expected"] + 1)
    login("reader")
    with checked_response("shelf-request", path + "/access-requests") as response:
        request = response.json()
        seen = (request["document"], request["author"], request["status"], request["generation"], request["votes"])
        assert seen == (document, "reader", "承認待ち", 1, [])
    login("approver")
    access = "/api/access-requests/" + request["id"]
    with checked_response("shelf-grant", access + "/votes", json={"expected": 1, "accept": True}) as response:
        row = response.json()
        seen = (row["id"], row["status"], row["generation"], row["votes"])
        assert seen == (request["id"], "承認済み", 2, ["approver"])
    login("reader")
    with checked_response("shelf-read", path) as response:
        version = response.json()
        seen = (version["document"], version["id"], version["title"], version["status"])
        assert seen == (document, vote["revision"], "運用手順", "公開済み")
    url = "/api/shelf/" + document

    def change(key, action, revision=vote["revision"]):
        return checked_response(key, url, json=dict(action=action, revision=revision))

    def entries(key, kind):
        return checked_response(key, "/api/shelf", params={"kind": kind})

    with change("stale-favorite", "追加", "stale") as response:
        assert response.json() == {"detail": "公開版が変わりました。"}
    with change("add-favorite", "追加") as response:
        assert response.json()["favorite"] is True
    with entries("recent-start", "最近") as response:
        [row] = response.json()
        assert (row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")
    with entries("favorites", "お気に入り") as response:
        assert len(response.json()) == 1
    with change("hide-recent", "履歴から削除") as response:
        assert response.json() == {"favorite": True}
    with entries("hidden-recent", "最近") as response:
        assert response.json() == []
    with entries("favorite-after-hide", "お気に入り") as response:
        [row] = response.json()
        assert (row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")
    with checked_response("shelf-reopen", path) as response:
        assert response.json() == version
    with change("remove-favorite", "解除") as response:
        assert response.json() == {"favorite": False}
    with entries("recent-after-reopen", "最近") as response:
        [row] = response.json()
        assert (row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")
    with change("restore-favorite", "追加") as response:
        assert response.json() == {"favorite": True}
    login("approver")
    with entries("another-favorites", "お気に入り") as response:
        assert response.json() == []
    with checked_response("shelf-revoke", access + "/revocation", json={"expected": 2}) as response:
        row = response.json()
        seen = (row["id"], row["document"], row["status"], row["generation"])
        assert seen == (request["id"], document, "取消済み", 3)
    login("reader")
    with entries("recent-after-revoke", "最近") as response:
        assert response.json() == []
    with entries("favorites-after-revoke", "お気に入り") as response:
        assert response.json() == []
    with change("refuse-favorite", "追加") as response:
        assert set(response.json()) == {"detail"}
    with transaction() as db:
        assert len([r for r in db.rows("audit") if r["kind"] == "閲覧" and r["actor"] == "reader"]) == 2


def test_personal_notices(client, checked_response, monkeypatch, tmp_path, request):
    """管理者の送信前確認と所属を照合し、再送・二人の既読・所属変更・未対応の承認を独立に管理する。"""
    from tests.test_model_authorization import setup_lifecycle

    def login(subject, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, False, admin)

    def feed(operation):
        return checked_response(operation, "/api/messages")

    def mark(operation, row):
        return checked_response(operation, "/api/messages/" + row["id"] + "/read")

    login("owner", True)
    group = dict(kind="部署", leaders=["owner"], members=["one", "two"], name="編集部")
    with checked_response("bulletin-group", "/api/groups", json=group) as response:
        team = response.json()
        seen = team["name"], team["kind"], team["leaders"], team["members"], team["generation"]
        assert seen == ("編集部", "部署", ["owner"], ["one", "two"], 1)
    key = team["id"]
    body = dict(target=key, title="部署宛の連絡", nonce="n1")

    def send(operation, **options):
        return checked_response(operation, "/api/bulletins", json=body | options)

    with send("preview-bulletin") as response:
        preview = response.json()
        assert preview["count"] == 3 and preview["sent"] is False
    with feed("before-send") as response:
        assert response.json()["items"] == []
    with send("stale-bulletin", receipt="old") as response:
        assert response.json() == {"detail": "周知の対象が変わりました。もう一度確認してください。"}
    for action in ("send-bulletin", "repeat-bulletin"):
        with send(action, receipt=preview["receipt"]) as response:
            result = response.json()
            assert result["sent"] is True and result["count"] == 3 and result["receipt"] == preview["receipt"]
    login("one")
    with send("member-no-send") as response:
        assert set(response.json()) == {"detail"}
    with feed("first-recipient") as response:
        result = response.json()
        [first] = result["items"]
        seen = (first["kind"], first["title"], first["read"], result["unread"], result["pending"])
        assert seen == ("周知", "部署宛の連絡", False, 1, 0)
    for operation in ("mark-read", "mark-read-again"):
        with mark(operation, first) as response:
            result = response.json()
            [row] = result["items"]
            assert (row["id"], row["read"], result["unread"]) == (first["id"], True, 0)
    login("two")
    with feed("second-recipient") as response:
        result = response.json()
        [second] = result["items"]
        seen = (second["id"] != first["id"], second["title"], second["read"], result["unread"], result["pending"])
        assert seen == (True, "部署宛の連絡", False, 1, 0)
    with mark("first-read-is-personal", first) as response:
        assert set(response.json()) == {"detail"}
    login("owner", True)
    changes = group | dict(expected=1, members=["one"])
    with checked_response("bulletin-membership", "/api/groups/" + key, json=changes) as response:
        changed = response.json()
        seen = changed["id"], changed["leaders"], changed["members"], changed["generation"]
        assert seen == (key, ["owner"], ["one"], 2)
    with send("bulletin-membership-changed", receipt=preview["receipt"]) as response:
        assert response.json() == {"detail": "周知の対象が変わりました。もう一度確認してください。"}
    login("two")
    with feed("removed-recipient") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    path, _, _, _ = setup_lifecycle(client, checked_response, "draft", login)
    login("approver")
    with feed("approval-notice") as response:
        result = response.json()
        [task] = result["items"]
        seen = (task["kind"], task["target"], task["action"], task["read"], result["unread"], result["pending"])
        assert seen == ("公開承認依頼", path.rsplit("/", 1)[-1], True, False, 1, 1)
    with mark("read-approval-notice", task) as response:
        result = response.json()
        [row] = result["items"]
        assert (row["id"], row["read"], result["unread"], result["pending"]) == (task["id"], True, 0, 1)
    with feed("approval-stays-pending") as response:
        result = response.json()
        [row] = result["items"]
        assert (row["id"], row["read"], result["unread"], result["pending"]) == (task["id"], True, 0, 1)

    login("owner", True)
    project = dict(kind="プロジェクト", leaders=["owner"], members=["project-reader"], name="合成プロジェクト")
    with checked_response("project-bulletin-group", "/api/groups", json=project) as response:
        created = response.json()
        assert (created["name"], created["kind"]) == (project["name"], "プロジェクト")
    notice = dict(target=created["id"], title="プロジェクト限定連絡", nonce="project-fixture")
    with checked_response("project-bulletin-preview", "/api/bulletins", json=notice) as response:
        proposal = response.json()
        seen = (proposal["target"], proposal["kind"], proposal["count"], proposal["sent"])
        assert seen == (project["name"], "プロジェクト", 2, False)
    login("project-reader")
    with feed("project-bulletin-before-send") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}
    login("owner", True)
    with checked_response(
        "project-bulletin-send", "/api/bulletins", json=notice | {"receipt": proposal["receipt"]}
    ) as response:
        assert response.json() == proposal | {"sent": True}
    login("project-reader")
    with feed("project-bulletin-recipient") as response:
        result = response.json()
        [message] = result["items"]
        seen = (message["kind"], message["title"], message["read"], result["unread"], result["pending"])
        assert seen == ("周知", notice["title"], False, 1, 0)
    login("project-outsider")
    with feed("project-bulletin-outsider") as response:
        assert response.json() == {"items": [], "unread": 0, "pending": 0}

    import json

    from tests.notice125 import verify_notice_pages

    # 独立した合成原本で既存の通知条件の追加読出しを実測する。
    with monkeypatch.context() as isolated:
        measured = verify_notice_pages(isolated, tmp_path)
    request.node.user_properties.append(
        ("paging_notices125", json.dumps(measured, ensure_ascii=False, sort_keys=True))
    )


def test_usage_and_audit_export(client, checked_response):
    """利用者と公開状態で集計範囲を絞り、所属監査の出力を要求IDと期間で限定する。"""
    from packages.database.src.store import transaction
    from tests.test_model_authorization import setup_lifecycle

    def login(subject, audit=False):
        app.dependency_overrides[principal] = lambda: (subject, audit, False)

    path, submission, key, generation = setup_lifecycle(client, checked_response, "granted", login, model=True)
    document = path.rsplit("/", 1)[1]
    revision = submission["revision"]
    login("reader")
    for step, params in (("search-arrival", {"source": "検索"}), ("direct-view", {})):
        with checked_response(step, path, params=params) as response:
            row = response.json()
            assert (row["document"], row["id"]) == (document, revision)
    with checked_response("usage-answer", "/api/answers", json={"query": "復旧"}) as response:
        [citation] = response.json()["citations"]
        assert (citation["document"], citation["revision"], citation["section"]) == (document, revision, 1)
    url = "/api/audit-export"
    with checked_response("reader-export", url) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    with checked_response("hidden-usage", "/api/usage") as response:
        assert response.json() == []
    login("owner", True)
    usage = "/api/usage"
    expected = dict(document=document, title="運用手順", audience=3, readers=1, views=2, arrivals=1, citations=1)
    with checked_response("owner-usage", usage) as response:
        [summary] = response.json()
        assert summary == expected
    with checked_response("repeat-usage", usage) as response:
        assert response.json() == [summary]
    with checked_response("future-usage", usage, params={"start": "2100-01-01"}) as response:
        assert response.json() == [expected | dict(readers=0, views=0, arrivals=0, citations=0)]
    query = {"operation": "閲覧", "document": document}
    with checked_response("view-export", url, params=query) as response:
        output = response.json()
        events = [(r["document"], r["revision"], r["kind"], r["actor"]) for r in output]
        distinct = len({r["id"] for r in output}), len({r["trace"] for r in output})
        view = document, revision, "閲覧", "reader"
        text = "復旧手順"
        assert events == [view, view] and distinct == (2, 2) and text not in str(output)
    chosen = min(output, key=lambda r: r["trace"])
    with checked_response("trace-export", url, params={"trace": chosen["trace"]}) as response:
        assert response.json() == [chosen]
    with checked_response("future-audit", url, params={"start": "2100-01-01"}) as response:
        assert response.json() == []
    invalid = {"start": "2026-02-02", "end": "2026-01-01"}
    with checked_response("invalid-period", url, params=invalid) as response:
        assert response.json() == {"detail": "期間を確認してください。"}
    login("stranger", True)
    with checked_response("outside-audit", url) as response:
        assert response.json() == []
    with transaction() as db:
        assert len(db.rows("audit-export")) == 4
    login("owner", True)
    revoke = "/api/access-requests/" + key + "/revocation"
    with checked_response("revoke-reader", revoke, json={"expected": generation}) as response:
        grant = response.json()
        assert (grant["id"], grant["status"], grant["generation"]) == (key, "取消済み", generation + 1)
    revoked = expected | dict(audience=2, readers=0, views=0, arrivals=0, citations=0)
    with checked_response("revoked-usage", usage) as response:
        assert response.json() == [revoked]

    # 集計から外す対象と、監査のために保持する履歴を区別する。
    with checked_response("usage-workspace", path, params={"workspace": True}) as response:
        settings = response.json()["settings"]
        assert (settings["id"], settings["published"], settings["sequence"]) == (document, revision, 3)
    scope = {"project": settings["project"], "steps": ["project_leader"]}
    with checked_response("usage-unpublished", "/api/documents", json=scope) as response:
        draft = response.json()
        state = draft["project"], draft["steps"], draft["sequence"], draft["draft"], draft["published"]
        assert state == (scope["project"], scope["steps"], 1, None, None) and draft["id"] != document
    content = {
        "expected": draft["sequence"],
        "title": "集計に表示しない未公開資料",
        "sections": [{"heading": "手順", "text": "承認前に公開情報として集計しない。"}],
    }
    target = f"/api/documents/{draft['id']}/revisions"
    with checked_response("usage-submit", target, json=content) as response:
        candidate = response.json()
        state = candidate["id"], bool(candidate["draft"]), candidate["published"], candidate["sequence"]
        assert state == (draft["id"], True, None, draft["sequence"] + 1)
    with checked_response("exclude-unpublished", usage) as response:
        assert response.json() == [revoked], "[usage-no-unpublished]"
    with checked_response("usage-documents", "/api/documents", params={"workspace": True}) as response:
        rows = response.json()
        revisions = {row["id"]: (row["revision"], row["sequence"]) for row in rows}
        versions = {
            document: (revision, settings["sequence"]),
            draft["id"]: (candidate["draft"], candidate["sequence"]),
        }
        assert len(rows) == 2 and revisions == versions
    stop = {"action": "掲載停止", "expected": revisions[document][1]}
    with checked_response("usage-pause", path + "/publication", json=stop) as response:
        paused = response.json()
        state = paused["sequence"], paused["published"], paused["paused"]
        assert state == (stop["expected"] + 1, revision, True)
    with checked_response("exclude-paused", usage) as response:
        assert response.json() == [], "[usage-no-paused] 掲載停止中の文書を集計候補に残さない"
    with checked_response("retained-export", url, params=query) as response:
        assert sorted(response.json(), key=lambda r: r["id"]) == sorted(output, key=lambda r: r["id"])
    resume = {"action": "再公開", "expected": paused["sequence"]}
    with checked_response("usage-resume", path + "/publication", json=resume) as response:
        resumed = response.json()
        state = resumed["sequence"], resumed["published"], resumed["paused"]
        assert state == (resume["expected"] + 1, revision, False)
    with checked_response("reopened-usage", usage) as response:
        reason = "[usage-republished-stays-revoked] 再公開で失効した閲覧実績を対象に戻さない"
        assert response.json() == [revoked], reason


def test_usage_after_membership_move(client, checked_response):
    """兼務は一人として集計し、異動で閲覧権がなくなった後も所属監査の履歴は保持する。"""

    def login(subject, *, audit=False, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, audit, admin)

    def new_group(key, name, members, kind="部署"):
        body = {"name": name, "kind": kind, "leaders": ["writer"], "members": members}
        with checked_response(key, "/api/groups", json=body) as response:
            saved = response.json()
            group = saved["name"], saved["kind"], saved["leaders"], saved["members"], saved["generation"]
            assert group == (name, kind, body["leaders"], members, 1)
        return saved["id"], body

    def members(key, group, subjects):
        identity, body = group
        change = {**body, "members": subjects, "expected": 1}
        with checked_response(key, "/api/groups/" + identity, json=change) as response:
            saved = response.json()
            state = saved["id"], saved["leaders"], saved["members"], saved["generation"]
            assert state == (identity, body["leaders"], subjects, change["expected"] + 1)

    login("operations", admin=True)
    team = new_group("managed-team", "文書の管理", ["auditor"], "プロジェクト")
    first = new_group("first-team", "第一担当", ["auditor", "reader"])
    second = new_group("second-team", "兼務先", ["reader"])
    destination = new_group("transfer-team", "異動先", [])
    login("writer")
    scope = {"project": team[0], "viewers": [first[0], second[0]]}
    with checked_response("shared-document", "/api/documents", json=scope) as response:
        doc = response.json()
        state = doc["project"], doc["viewers"], doc["sequence"], doc["published"]
        assert state == (team[0], [first[0], second[0]], 1, None)
    document = doc["id"]
    path = "/api/documents/" + document
    content = {
        "expected": doc["sequence"],
        "title": "工数の照合手順",
        "sections": [{"heading": "照合", "text": "工数照合番号は台帳に記載します。"}],
    }
    with checked_response("publish-shared", path + "/revisions", json=content) as response:
        published = response.json()
        revision = published["published"]
        state = published["id"], bool(revision), published["draft"], published["sequence"]
        assert state == (document, True, None, doc["sequence"] + 1)
    login("reader")
    for step, params in (("search-arrival", {"source": "検索"}), ("direct-view", {})):
        with checked_response(step, path, params=params) as response:
            row = response.json()
            assert (row["document"], row["id"]) == (document, revision)
    with checked_response("usage-answer", "/api/answers", json={"query": "工数照合番号"}) as response:
        [citation] = response.json()["citations"]
        assert (citation["document"], citation["revision"], citation["section"]) == (document, revision, 1)
    usage = "/api/usage"
    with checked_response("reader-usage", usage) as response:
        assert response.json() == []
    period = {"start": "2000-01-01", "end": "2099-12-31"}
    login("auditor", audit=True)
    expected = dict(
        document=document, title=content["title"], audience=3, readers=1, views=2, arrivals=1, citations=1
    )
    with checked_response("shared-usage", usage, params=period) as response:
        before = response.json()
        assert before == [expected]
    with checked_response("shared-audit", path + "/audit") as response:
        audit = response.json()
        actions = [row["kind"] for row in audit if row["actor"] == "reader"]
        assert (actions.count("閲覧"), actions.count("回答参照")) == (2, 1)
    login("operations", admin=True)
    members("leave-first", first, ["auditor"])
    login("auditor", audit=True)
    with checked_response("single-role", usage, params=period) as response:
        assert response.json() == before

    login("operations", admin=True)
    members("leave-second", second, [])
    members("join-other", destination, ["reader"])
    login("reader", audit=True)
    with checked_response("outside-document", path) as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response("outside-document-audit", path + "/audit") as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    with checked_response("outside-usage", usage, params=period) as response:
        assert response.json() == []
    login("auditor", audit=True)
    with checked_response("moved-usage", usage, params=period) as response:
        remaining = expected | dict(audience=2, readers=0, views=0, arrivals=0, citations=0)
        reason = "[usage-current-membership] 異動後は対象外の閲覧・検索・引用を表示しない"
        assert response.json() == [remaining], reason
    with checked_response("retained-audit", path + "/audit") as response:
        assert response.json() == audit


def test_account_display_name(wiki):
    """ログイン中の表示名を画面上部で確認でき、アカウントを切り替えても前の人の氏名や連絡先は表示されない。"""
    from packages.backend.src.apis.profiles import me

    wiki.db.put("profile", dict(id=wiki.me, name="本人の氏名", display_name="編集担当", email="a@example.org"))
    assert "display_name" not in me(wiki)
    header = me(wiki, catalog=True)
    assert header["display_name"] == "編集担当"
    assert not {"name", "email", "verified_contact"}.intersection(header)
    wiki.me = "second-reader"
    assert "display_name" not in me(wiki, catalog=True)
    assert me(wiki, catalog=True)["subject"] == "second-reader"


def test_profile_suspension(checked_response):
    """本人情報の同時更新と権限の混入を防ぎ、利用停止後は既存セッション・同名者・古い確認票を区別する。"""
    from packages.database.src.store import transaction

    def login(subject, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, False, admin)

    path = "/api/profile"
    route = "/api/organization-changes"
    change = dict(action="利用停止", target="person")
    body = dict(name="同名", display_name="編集", expected=0)
    for actor, key in (("person", "first-profile"), ("second", "second-profile")):
        login(actor)
        with checked_response(key, path) as response:
            assert response.json()["generation"] == 0
        with checked_response("extra-" + key, path, json=body | dict(admin=True)) as response:
            issues = [(r["loc"], r["type"]) for r in response.json()["detail"]]
            assert issues == [(["body", "admin"], "extra_forbidden")]
        with checked_response("update-" + key, path, json=body) as response:
            saved = response.json()
            assert (saved["generation"], saved["display_name"]) == (1, body["display_name"])
        with checked_response("stale-" + key, path, json=body) as response:
            assert response.json() == {"detail": PROFILE_CONFLICT}
        with checked_response("restricted-" + key, route + "/preview", json=change) as response:
            assert response.json() == {"detail": DIRECTORY_RESTRICTED}
    login("person", True)
    with checked_response("profile-admin-before", "/api/me") as response:
        assert response.json() == {"subject": "person", "auditor": False, "admin": True}
    with checked_response("profile-self", route + "/preview", json=change) as response:
        assert response.json() == {"detail": "操作中の管理者を停止できません。"}
    project = dict(kind="プロジェクト", leaders=["person"], name="引継ぎ対象")
    with checked_response("profile-project", "/api/groups", json=project) as response:
        team = response.json()
        seen = team["kind"], team["leaders"], team["generation"]
        assert seen == (project["kind"], ["person"], 1)
    login("admin", True)

    with checked_response("sole-project", route + "/preview", json=change) as response:
        preview = response.json()
        assert preview["sole"] == [team["id"]]
    login("person")
    with checked_response("profile-change", path, json=body | dict(expected=1, display_name="変更")) as response:
        updated = response.json()
        seen = updated["id"], updated["generation"], updated["display_name"]
        assert seen == ("person", 2, "変更")
    login("admin", True)
    with checked_response(
        "profile-expired", route, json=dict(change=change, receipt=preview["receipt"])
    ) as response:
        assert response.json() == {"detail": CHANGE_REFRESH}
    with checked_response("profile-refresh", route + "/preview", json=change) as response:
        ticket = response.json()
        seen = ticket["profile_generation"], ticket["sole"], ticket["receipt"] != preview["receipt"]
        assert seen == (2, [team["id"]], True)
    with transaction(write=True) as db:
        db.put("doc", {"id": "owned", "owner": "person", "project": "other", "draft": None})
        db.put("doc", {"id": "review", "owner": "other", "project": team["id"], "draft": "revision"})
        db.put("doc", {"id": "unrelated", "owner": "other", "project": "other", "draft": "unrelated"})
        db.put("inquiry", {"id": "assigned", "assignee": "person", "status": "対応中"})
        db.put("inquiry", {"id": "closed", "assignee": "person", "status": "完了"})
        db.put("access", {"id": "applicant", "author": "person", "steps": [], "status": "承認待ち"})
        db.put("access", {"id": "reviewer", "author": "other", "steps": ["person/person"], "status": "承認待ち"})
        db.put("access", {"id": "accepted", "author": "person", "steps": ["person/person"], "status": "承認済み"})
    old_ticket = ticket
    with checked_response(
        "profile-stale-impact", route, json=dict(change=change, receipt=old_ticket["receipt"])
    ) as response:
        assert response.json() == {"detail": CHANGE_REFRESH}
    with checked_response("profile-work-impact", route + "/preview", json=change) as response:
        ticket = response.json()
        seen = ticket["documents"], ticket["pending"], ticket["tickets"], ticket["references"]
        assert seen == (["owned", "review"], ["applicant", "reviewer"], ["assigned"], 3)
    assert ticket["receipt"] != old_ticket["receipt"]
    assert ticket["profile_generation"] == old_ticket["profile_generation"]
    payload = dict(change=change, receipt=ticket["receipt"])
    with checked_response("profile-stop", route, json=payload) as response:
        stopped = response.json()
        seen = stopped["id"], stopped["actor"], stopped["command"], stopped["impact"]
        assert seen == (ticket["receipt"], "admin", change | {"parent": None}, ticket)
    with checked_response("profile-repeat", route, json=payload) as response:
        assert response.json() == stopped
    with checked_response("profile-admin-remains", "/api/me") as response:
        assert response.json() == {"subject": "admin", "auditor": False, "admin": True}
    login("person", True)
    with checked_response("profile-stopped-account", "/api/me") as response:
        assert response.json() == {"detail": PROFILE_SUSPENDED}
    with checked_response("profile-stopped-view", path) as response:
        assert response.json() == {"detail": PROFILE_SUSPENDED}
    login("second")
    with checked_response("profile-namesake", path) as response:
        other = response.json()
        seen = other["id"], other["name"], other["display_name"], other["generation"]
        assert seen == ("second", body["name"], body["display_name"], 1)
    with checked_response("profile-namesake-role", "/api/me") as response:
        assert response.json() == {"subject": "second", "auditor": False, "admin": False}


def test_reader_current_publication(checked_response, monkeypatch):
    """読者には現行版の公開日を日本時間で示し、記録のない日付や旧版を推測せず、編集・審査用の改訂理由を渡さない。"""
    from packages.backend.src.schemas import PublicationControl
    from packages.backend.src.wiki import Wiki
    from packages.database.src.objects import Objects
    from packages.database.src.store import transaction

    def login(actor):
        app.dependency_overrides[principal] = lambda: (actor, False, False)

    reason = "編集者だけの確認事項"
    with transaction(write=True) as db:
        wiki = Wiki(db, Objects(), "owner")
        project = group(wiki, leaders=["owner", "approver"])
        entry = doc(wiki, project, steps=["project_leader"])
        key = entry["id"]
        monkeypatch.setattr("packages.backend.src.wiki.now", lambda: "2026-01-01T12:00:00+00:00")
        waiting = wiki.revise(
            key,
            {
                "expected": entry["sequence"],
                "title": "申請の流れ",
                "reason": reason,
                "attachments": [],
                "sections": [{"heading": "手順", "text": "合成文書"}],
            },
        )
    path = "/api/documents/" + key
    login("reader")
    with checked_response("before-publication", path) as response:
        assert set(response.json()) == {"detail"}
    login("approver")
    with checked_response("review-reason", path + "?workspace=true") as response:
        assert response.json()["reason"] == reason
    monkeypatch.setattr("packages.backend.src.wiki.now", lambda: "2026-01-02T15:00:00+00:00")
    with transaction(write=True) as db:
        published = Wiki(db, Objects(), "approver").vote(key, waiting["draft"], True)
    login("reader")
    restricted = {"reason", "votes", "steps", "settings", "comparison_base", "current_release", "draft"}
    with checked_response("reader-current", path) as response:
        current = response.json()
        seen = current["id"], current["number"], current["published_on"], restricted.intersection(current)
        assert seen == (waiting["draft"], 2, "2026-01-03", set())
    with checked_response("reader-versions", path + "/versions") as response:
        assert set(response.json()) == {"detail"}
    login("owner")
    with checked_response("owner-versions", path + "/versions") as response:
        assert response.json()[0]["reason"] == reason
    with transaction(write=True) as db:
        pending = update(Wiki(db, Objects(), "owner"), published)
    login("reader")
    with checked_response("reader-pending", path) as response:
        assert response.json() == current
    with transaction(write=True) as db:
        replacement = Wiki(db, Objects(), "approver").vote(key, pending["draft"], True)
    with checked_response("reader-old", path, params={"revision": current["id"]}) as response:
        assert set(response.json()) == {"detail"}
    with checked_response("reader-new", path) as response:
        latest = response.json()
        assert latest["id"] == pending["draft"] and not restricted.intersection(latest)
    with transaction(write=True) as db:
        wiki = Wiki(db, Objects(), "owner")
        paused = wiki.control(key, PublicationControl(action="掲載停止", expected=replacement["sequence"]))
        monkeypatch.setattr("packages.backend.src.wiki.now", lambda: "2026-01-09T14:59:59+00:00")
        wiki.control(key, PublicationControl(action="再公開", expected=paused["sequence"]))
    with checked_response("reader-resumed", path) as response:
        assert response.json()["published_on"] == "2026-01-09"
    with transaction(write=True) as db:
        wiki = Wiki(db, Objects(), "reader")
        resumed = wiki.row("doc", key)
        wiki.db.put("doc", {**resumed, "current_release": published["current_release"]})
        assert not wiki.read(key).get("published_on"), "[reader-match] 別の版の公開日を流用しない"
        wiki.db.put("doc", {**resumed, "current_release": {"revision": resumed["published"]}})
        assert not wiki.read(key).get("published_on")
        resumed.pop("current_release")
        wiki.db.put("doc", resumed)
        assert not wiki.read(key).get("published_on")


def test_publication_control(client, checked_response):
    """個人の作業保存は公開版と履歴に混ぜず、掲載停止で添付・引用・通知を隠し、再公開時は閲覧承認を取り直す。"""
    from packages.backend.src.worker import process
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, submission, grant, generation = setup_lifecycle(client, checked_response, "granted", login, model=True)
    process(submission["revision"])
    login("owner")
    with checked_response("published-workspace", path, params={"workspace": "true"}) as response:
        settings = response.json()["settings"]
        sequence = settings["sequence"]
        assert (sequence, settings["published"], settings["draft"]) == (3, submission["revision"], None)
    draft = path + "/personal-draft"
    history = path + "/versions"
    content = dict(expected=sequence, generation=0, title="非公開案", text="作成中の文書")
    with checked_response("save-own-draft", draft, json=content) as response:
        saved = response.json()
        assert (saved["generation"], saved["title"], saved["text"]) == (1, content["title"], content["text"])
    with checked_response("stale-own-draft", draft, json=content) as response:
        assert response.json() == {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("own-draft", draft) as response:
        assert response.json()["draft"]["title"] == content["title"]
    with checked_response("public-history", history) as response:
        versions = [row["id"] for row in response.json()]
        assert versions == [submission["revision"]] and content["title"] not in response.text
    login("approver")
    with checked_response("approver-draft", draft) as response:
        assert response.json()["draft"] is None
    login("reader")
    with checked_response("reader-draft", draft) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    with checked_response("reader-history", history) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    with checked_response("visible-notice", "/api/notices") as response:
        assert [row["revision"] for row in response.json()] == [submission["revision"]]
    with checked_response("visible-document", path) as response:
        article = response.json()
        assert (article["id"], article["title"]) == (submission["revision"], "運用手順")

    def control(key, action, expected, paused, closed):
        login("owner")
        change = {"action": action, "expected": expected}
        with checked_response(key, path + "/publication", json=change) as response:
            row = response.json()
            seen = row["sequence"], row["published"], row["paused"], row.get("closed", False)
            assert seen == (expected + 1, submission["revision"], paused, closed)
        return row

    stopped = control("pause-publication", "掲載停止", sequence, True, False)
    stale = dict(action="掲載停止", expected=sequence)
    with checked_response("stale-pause", path + "/publication", json=stale) as response:
        assert response.json() == {"detail": "公開版を確認してください。"}
    with checked_response("paused-versions", history) as response:
        assert response.json()[0]["current"] is False
    login("reader")
    with checked_response("paused-document", path) as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response("paused-attachment", path + "/attachments/manual.txt") as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response("paused-list", "/api/documents") as response:
        assert response.json() == []
    with checked_response("paused-notices", "/api/notices") as response:
        assert response.json() == []
    with checked_response("paused-answer", "/api/answers", json={"query": "復旧"}) as response:
        answer = response.json()
        assert (answer["status"], answer["citations"]) == ("根拠不足", [])
    resumed = control("resume-publication", "再公開", stopped["sequence"], False, False)
    with checked_response("resumed-history", history) as response:
        [current] = response.json()
        assert current["id"] == submission["revision"] and current["current"] is True
    closed = control("close-intake", "受付停止", resumed["sequence"], False, True)
    login("reader")
    with checked_response("expired-grant", path) as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response("closed-request", path + "/access-requests") as response:
        assert response.json() == {"detail": "現在は新規の閲覧申請を受け付けていません。"}
    control("open-intake", "受付再開", closed["sequence"], False, False)
    login("reader")
    with checked_response("reopened-request", path + "/access-requests") as response:
        row = response.json()
        request = row["id"], row["status"], row["generation"], row["votes"]
        assert request == (grant, "承認待ち", generation + 1, [])


def test_personal_draft_attachments(client, checked_response):
    """添付を含む個人下書きは本人が再取得でき、公開・他人の下書きからは参照できない。"""
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, submission, _, _ = setup_lifecycle(client, checked_response, "granted", login, model=True)
    login("owner")
    with checked_response("published-workspace", path, params={"workspace": "true"}) as response:
        settings = response.json()["settings"]
        sequence = settings["sequence"]
        assert (sequence, settings["published"], settings["draft"]) == (3, submission["revision"], None)
    draft = path + "/personal-draft"
    attach = {"name": "旅費精算書.xlsx", "data": "YWJj"}
    record = dict(expected=sequence, generation=0, title="非公開案", text="精算票を確認。")
    for key, files, reason in (
        ("duplicate-file", [attach, attach], "添付名が重複"),
        ("invalid-file", [attach | {"data": "!"}], "base64"),
    ):
        with checked_response(key, draft, json=record | {"attachments": files}) as response:
            [issue] = response.json()["detail"]
            assert (issue["loc"], issue["type"], reason in issue["msg"]) == (["body"], "value_error", True)
    with checked_response("save-files", draft, json=record | {"attachments": [attach]}) as response:
        saved = response.json()
        assert (saved["generation"], saved["attachments"]) == (1, [attach])
    with checked_response("read-files", draft) as response:
        saved = response.json()["draft"]
        assert (saved["generation"], saved["attachments"]) == (1, [attach])
    assertion = dict(title="誤った経路", sections=[{"heading": "精算", "text": "公開しない"}], expected=sequence)
    change = assertion | {"expected_route": ["person/other"]}
    with checked_response("stale-route", path + "/revisions", json=change) as response:
        assert response.json() == {"detail": "承認経路が変わりました。最新の経路を確認してください。"}
    with checked_response("stale-own-draft", draft, json=record | {"attachments": []}) as response:
        assert response.json() == {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("keep-files", draft, json=record | {"generation": 1}) as response:
        saved = response.json()
        assert (saved["generation"], saved["attachments"]) == (2, [attach])
    login("approver")
    with checked_response("approver-draft", draft) as response:
        assert response.json()["draft"] is None
    login("reader")
    with checked_response("reader-draft", draft) as response:
        assert response.json() == {"detail": "この操作を行う権限がありません。"}
    with checked_response("public-files", path) as response:
        public = response.json()
        files = public["id"], public["attachments"]
        private_name = attach["name"].split(".")[0]
        assert files == (submission["revision"], ["manual.txt"]) and private_name not in response.text
    login("owner")
    change = record | {"generation": 2, "attachments": []}
    with checked_response("clear-files", draft, json=change) as response:
        saved = response.json()
        assert (saved["generation"], saved["attachments"]) == (3, [])
    with checked_response("read-cleared-files", draft) as response:
        saved = response.json()["draft"]
        assert (saved["generation"], saved["attachments"]) == (3, [])


def test_suspension_approval_impact(wiki, expected_error, checked_response, monkeypatch, tmp_path):
    """停止前に所属外の審査・委任・既承認の影響を照合し、古い票と停止後の経路を拒否する。同名の別人と残る管理者の操作を保持する。"""
    from packages.backend.src.directory import roster
    from packages.backend.src.organization_changes import administrators, apply, preview
    from packages.backend.src.schemas import OrganizationChange

    wiki.admin = True
    user = "target"
    for subject in (user, "peer"):
        wiki.db.put("profile", dict(id=subject, name="同名", display_name="同じ表示", private="非公開"))
    department = group(wiki, "部署", leaders=[user], members=["reader", "peer"])
    alternate = group(wiki, "部署", leaders=[user, "peer"], members=["reader"])
    project = group(wiki)
    direct = update(wiki, doc(wiki, project, steps=["person/" + user, "person/peer"]))
    waiting_doc = update(wiki, doc(wiki, project, access_steps=["delegate/" + department["id"]]))
    granted_doc = update(wiki, doc(wiki, project, access_steps=["delegate/" + department["id"]]))
    shared_doc = update(wiki, doc(wiki, project, access_steps=[alternate["id"]]))
    admin_doc = update(wiki, doc(wiki, project, steps=["admin"]))
    wiki.me, wiki.admin = "reader", False
    waiting = wiki.request_access(waiting_doc["id"])
    granted = wiki.request_access(granted_doc["id"])
    shared = wiki.request_access(shared_doc["id"])
    wiki.me = user
    approved = wiki.access_vote(granted["id"], granted["generation"], True)
    wiki.me = "reader"
    assert wiki.read(granted_doc["id"])["id"] == granted_doc["published"]
    wiki.me, wiki.admin = "owner", True
    change = OrganizationChange(action="利用停止", target=user)
    uncertain = preview(wiki, change)
    assert admin_doc["id"] in uncertain["admin_possible"] and admin_doc["id"] not in uncertain["reviews"]
    grant_role = OrganizationChange(action="付与", target=user)
    apply(wiki, grant_role, preview(wiki, grant_role)["receipt"])
    old = preview(wiki, change)
    assert old["admin_possible"] == []
    assert set(old["reviews"]) == {direct["id"], admin_doc["id"]}
    assert set(old["pending"]) == {waiting["id"], shared["id"]}
    assert old["grants"] == [approved["id"]]
    assert old["sole"] == [department["id"]]
    assert old["admin_retained"] == "owner"
    wiki.me = user
    advanced = wiki.vote(direct["id"], direct["draft"], True, expected=direct["sequence"])
    wiki.me = "owner"
    latest = preview(wiki, change)
    assert latest["reviews"] == old["reviews"] and latest["basis"] != old["basis"]
    with expected_error(Problem, match="影響範囲"):
        apply(wiki, change, old["receipt"])
    committed = apply(wiki, change, latest["receipt"])
    assert apply(wiki, change, latest["receipt"]) == committed
    assert committed["actor"] == "owner" and committed["command"]["target"] == user
    assert len([row for row in wiki.db.rows("org-audit") if row["command"]["action"] == "利用停止"]) == 1
    roles = administrators(wiki.db)
    assert user in roles["disabled"] and roles["roles"][user] is False
    assert wiki.row("profile", user)["disabled"]
    assert not wiki.row("profile", "peer").get("disabled")
    names = {row["subject"]: row for row in roster(wiki, department["id"])}
    assert names[user]["status"] == "利用停止" and names["peer"]["status"] == "有効"
    assert names[user]["name"] == names["peer"]["name"] == "同名"
    assert all("private" not in row for row in names.values())
    with expected_error(Problem, match="停止"):
        preview(wiki, OrganizationChange(action="付与", target=user))
    wiki.me = user  # 保持していた管理者属性だけでは、停止済みの主体は管理変更できない。
    with expected_error(Problem):
        preview(wiki, OrganizationChange(action="利用停止", target="peer"))
    with expected_error(Problem):
        apply(wiki, change, latest["receipt"])
    wiki.me, wiki.admin = "reader", False
    current = {row["id"]: row for row in wiki.access_requests()}
    assert current[waiting["id"]]["status"] == current[approved["id"]]["status"] == "再申請が必要"
    assert current[shared["id"]]["status"] == "承認待ち"
    assert not wiki.visible(wiki.row("doc", granted_doc["id"]))
    with expected_error(Problem, match="利用停止"):
        wiki.request_access(waiting_doc["id"])
    wiki.me = "peer"
    assert wiki.access_vote(shared["id"], shared["generation"], True)["status"] == "承認済み"
    with expected_error(Problem, match="承認者"):
        wiki.vote(direct["id"], advanced["draft"], True, expected=advanced["sequence"])
    wiki.me, wiki.admin = "owner", True
    unchanged = wiki.row("doc", direct["id"])
    assert unchanged["published"] is None and unchanged["sequence"] == advanced["sequence"]
    with expected_error(Problem, match="利用停止"):
        update(wiki, unchanged)

    # 直接操作の検査に加え、同等の独立合成状態をHTTP依存関係へ渡す。
    from packages.backend.src.wiki import Wiki
    from packages.database.src.objects import Objects
    from packages.database.src.store import transaction

    monkeypatch.setenv("WIKI_DB", str(tmp_path / "http-suspension.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "http-suspension-objects"))
    with transaction(True) as db:
        seed = Wiki(db, Objects(), "owner", admin=True)
        for subject in (user, "peer"):
            db.put("profile", dict(id=subject, name="同名", display_name="同じ表示", private="非公開"))
        delegated = group(seed, "部署", leaders=[user], members=["reader", "peer"])
        parallel = group(seed, "部署", leaders=[user, "peer"], members=["reader"])
        project = group(seed)
        review = update(seed, doc(seed, project, steps=["person/" + user, "person/peer"]))
        waiting_doc = update(seed, doc(seed, project, access_steps=["delegate/" + delegated["id"]]))
        granted_doc = update(seed, doc(seed, project, access_steps=["delegate/" + delegated["id"]]))
        shared_doc = update(seed, doc(seed, project, access_steps=[parallel["id"]]))
        admin_doc = update(seed, doc(seed, project, steps=["admin"]))
        seed.me, seed.admin = "reader", False
        waiting = seed.request_access(waiting_doc["id"])
        granted = seed.request_access(granted_doc["id"])
        shared = seed.request_access(shared_doc["id"])
        seed.me = user
        approved = seed.access_vote(granted["id"], granted["generation"], True)

    def login(subject, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, False, admin)

    route = "/api/organization-changes"
    path = "/api/documents/" + review["id"]
    approved_path = "/api/documents/" + granted_doc["id"]
    public_change = {"action": "利用停止", "target": user}
    login("reader")
    with checked_response("impact-readable-before", approved_path) as response:
        assert response.json()["id"] == granted_doc["published"]
    login("owner", True)
    with checked_response("impact-unknown-admin", route + "/preview", json=public_change) as response:
        uncertain = response.json()
        assert admin_doc["id"] in uncertain["admin_possible"] and admin_doc["id"] not in uncertain["reviews"]
    grant = {"action": "付与", "target": user}
    with checked_response("impact-grant-preview", route + "/preview", json=grant) as response:
        grant_ticket = response.json()
        assert grant_ticket["generation"] == 0
    with checked_response(
        "impact-grant", route, json={"change": grant, "receipt": grant_ticket["receipt"]}
    ) as response:
        assert response.json()["actor"] == "owner" and response.json()["command"]["target"] == user
    with checked_response("impact-stop-preview", route + "/preview", json=public_change) as response:
        before = response.json()
        seen = (
            set(before["reviews"]),
            set(before["pending"]),
            before["grants"],
            before["sole"],
            before["admin_retained"],
        )
        wanted = (
            {review["id"], admin_doc["id"]},
            {waiting["id"], shared["id"]},
            [approved["id"]],
            [delegated["id"]],
            "owner",
        )
        assert seen == wanted
    login(user, True)
    vote = {"expected": review["sequence"], "revision": review["draft"], "accept": True}
    with checked_response("impact-intervening-vote", path + "/votes", json=vote) as response:
        advanced = response.json()
        assert advanced["draft"] == review["draft"] and advanced["published"] is None
    login("owner", True)
    with checked_response(
        "impact-old-ticket", route, json={"change": public_change, "receipt": before["receipt"]}
    ) as response:
        assert response.json() == {"detail": CHANGE_REFRESH}
    with checked_response("impact-stop-refresh", route + "/preview", json=public_change) as response:
        latest = response.json()
        assert latest["reviews"] == before["reviews"] and latest["basis"] != before["basis"]
    payload = {"change": public_change, "receipt": latest["receipt"]}
    with checked_response("impact-stop", route, json=payload) as response:
        applied = response.json()
        seen = applied["id"], applied["actor"], applied["command"]["target"]
        assert seen == (latest["receipt"], "owner", user)
    with checked_response("impact-stop-repeat", route, json=payload) as response:
        assert response.json() == applied
    with checked_response("impact-retained-admin", "/api/me") as response:
        assert response.json() == {"subject": "owner", "auditor": False, "admin": True}
    with checked_response("impact-roster", "/api/groups/" + delegated["id"] + "/members") as response:
        roster_rows = {row["subject"]: row for row in response.json()}
        seen = roster_rows[user]["status"], roster_rows["peer"]["status"], "非公開" not in response.text
        assert seen == ("利用停止", "有効", True)
    # 停止前の認証情報を持つ同一主体でも、APIの現在権限の再評価で拒否する。
    login(user, True)
    with checked_response("impact-stopped-me", "/api/me") as response:
        assert response.json() == {"detail": PROFILE_SUSPENDED}
    with checked_response(
        "impact-stopped-profile", "/api/profile", json={"name": "非保存", "display_name": "非保存", "expected": 0}
    ) as response:
        assert response.json() == {"detail": PROFILE_SUSPENDED}
    with checked_response(
        "impact-stopped-admin", route + "/preview", json={"action": "利用停止", "target": "peer"}
    ) as response:
        assert response.json() == {"detail": PROFILE_SUSPENDED}
    login("reader")
    with checked_response("impact-access-state", "/api/access-requests") as response:
        statuses = {row["id"]: row["status"] for row in response.json()}
        seen = statuses[waiting["id"]], statuses[approved["id"]], statuses[shared["id"]]
        assert seen == ("再申請が必要", "再申請が必要", "承認待ち")
    with checked_response("impact-readable-after", approved_path) as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response("impact-attachment-after", approved_path + "/attachments/手順.txt") as response:
        assert response.json() == {"detail": "文書が見つかりません。"}
    with checked_response(
        "impact-reapply-blocked", "/api/documents/" + waiting_doc["id"] + "/access-requests"
    ) as response:
        assert response.json() == {"detail": "利用停止した担当者の承認経路を確認してください。"}
    login("peer")
    with checked_response(
        "impact-peer-continues",
        "/api/access-requests/" + shared["id"] + "/votes",
        json={"expected": shared["generation"], "accept": True},
    ) as response:
        assert response.json()["status"] == "承認済み"
    vote["expected"] = advanced["sequence"]
    with checked_response("impact-stale-review", path + "/votes", json=vote) as response:
        assert response.json() == {"detail": "承認者が変更されました。再提出してください。"}
    with transaction() as db:
        assert len([row for row in db.rows("org-audit") if row["command"]["action"] == "利用停止"]) == 1
        assert db.get("profile", user)["name"] == "同名" and db.get("profile", user)["disabled"]
        assert not db.get("profile", "peer").get("disabled")
        saved = db.get("doc", review["id"])
        assert saved["published"] is None and saved["sequence"] == advanced["sequence"]


def test_audit_scope_snapshot(client, checked_response, monkeypatch, tmp_path):
    """監査担当は要求ID・文書・日付・操作で実際の承認判断と版を照合し、許可された全頁と出力を同じ時点で読む。途中失効・遅延確定は取り直す。"""
    from datetime import datetime, timedelta
    from uuid import UUID

    from packages.database.src.store import transaction

    actor = ["auditor", True, False]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    trace = str(UUID(int=1))
    moment = "2026-12-01T15:00:00+00:00"
    next_day = "2026-12-02T15:00:00+00:00"

    def audit(key, document, time=moment, kind="閲覧", **extra):
        return dict(
            id=key,
            document=document,
            revision="version-1",
            trace=trace,
            kind=kind,
            actor="reader",
            time=time,
            **extra,
        )

    selected = [
        audit("old-a", "a"),
        audit("z/a/old", "a"),
        audit("y/a/new", "a", kind="閲覧差戻し", decision_key="access/one/2", applicant="applicant"),
        audit("y/b/new", "b"),
        audit("y/b/boundary", "b", time=next_day),
    ]
    excluded = audit("y/c/outside", "c")
    with transaction(True) as db:
        for name, people in (("g1", ["auditor"]), ("g2", ["auditor"]), ("g3", ["other"])):
            db.put("group", dict(id=name, leaders=[], members=people, parent=None))
        for name, group in (("a", "g1"), ("b", "g2"), ("c", "g3")):
            db.put("doc", dict(id=name, project=group))
        db.put(
            "decision",
            dict(
                id="access/one/2",
                author="applicant",
                actor="reader",
                time=moment,
                reason="Bearer private-token",
            ),
        )
        for row in selected + [excluded]:
            if row["id"].startswith("y/"):
                db.record_audit(row)
            else:
                db.put("audit", row)
    # 同じ時刻の ID が異なる行を複数ページで読む。別組織の同一要求IDは含まれない。
    query = {"trace": trace, "limit": 2}
    list_path = "/api/audit-records"
    export_path = "/api/audit-export"
    with checked_response("first-page", list_path, params=query) as response:
        first = response.json()
        assert (first["total"], first["page"], first["pages"]) == (5, 1, 3)
    snapshot = {"trace": trace, "as_of": first["as_of"], "snapshot": first["snapshot"]}
    # 初回ページの後に確定した正常な追加は検索時点より新しく、ページに混入しない。
    later = datetime.fromisoformat(first["as_of"]) + timedelta(microseconds=1)
    with transaction(True) as db:
        db.record_audit(audit("y/a/later", "a", time=later.isoformat()))
    with checked_response("second-page", list_path, params={**snapshot, "page": 2, "limit": 2}) as response:
        second = response.json()
        assert (second["total"], second["page"], second["snapshot"]) == (5, 2, first["snapshot"])
    with checked_response("third-page", list_path, params={**snapshot, "page": 3, "limit": 2}) as response:
        third = response.json()
        assert (third["total"], third["page"], len(third["rows"])) == (5, 3, 1)
    seen = first["rows"] + second["rows"] + third["rows"]
    assert [row["id"] for row in seen] == [
        row["id"] for row in sorted(selected, key=lambda item: (item["time"], item["id"]), reverse=True)
    ]
    assert len({row["id"] for row in seen}) == 5
    with checked_response("snapshot-export", export_path, params=snapshot) as response:
        assert response.json() == seen
    [judgment] = [row for row in seen if row["decision"]]
    assert judgment["decision"] == dict(
        id="access/one/2",
        actor="reader",
        time=moment,
        result="閲覧差戻し",
        reason_recorded=True,
    )
    assert judgment["revision"] == "version-1" and judgment["reason_recorded"]
    assert "Bearer private-token" not in str(seen) and "applicant" not in str(seen)
    filtered = dict(trace=trace, document="a", operation="閲覧差戻し", start="2026-12-02", end="2026-12-02")
    with checked_response("combined-filter", list_path, params=filtered) as response:
        assert response.json()["rows"] == [judgment]
    with checked_response(
        "jst-boundary", list_path, params={"trace": trace, "start": "2026-12-02", "end": "2026-12-02"}
    ) as response:
        assert {row["id"] for row in response.json()["rows"]} == {row["id"] for row in selected[:-1]}
    # 同時刻で遅れて確定する行は静かに混入・脱落させず、再検索を要求する。
    conflict = {"detail": "監査範囲または記録が変わりました。検索し直してください。"}
    with transaction(True) as db:
        db.record_audit(audit("y/a/late-commit", "a"))
    with checked_response("late-commit", list_path, params={**snapshot, "page": 2}) as response:
        assert response.json() == conflict
    with transaction(True) as db:
        db.remove("audit", "y/a/late-commit")
        group = db.get("group", "g2")
        group["members"] = []
        db.put("group", group)
    # 次頁と出力で認可を再計算し、一部だけ失効した旧検索も拒否する。再検索は許可範囲だけ。
    with checked_response("lost-page", list_path, params={**snapshot, "page": 2}) as response:
        assert response.json() == conflict
    with checked_response("lost-export", export_path, params=snapshot) as response:
        assert response.json() == conflict
    with checked_response("current-scope", list_path, params={"trace": trace}) as response:
        current = response.json()
        assert {row["document"] for row in current["rows"]} == {"a"}
    with checked_response(
        "current-export",
        export_path,
        params={"trace": trace, "as_of": current["as_of"], "snapshot": current["snapshot"]},
    ) as response:
        assert response.json() == current["rows"]
    actor[:] = ["reader", False, False]
    with checked_response("ordinary-list", list_path, params={"trace": trace}) as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    with checked_response("ordinary-export", export_path, params={"trace": trace}) as response:
        assert response.json() == {"detail": INQUIRY_NO_PERMISSION}
    with transaction() as db:
        exports = db.rows("audit-export")
        assert len(exports) == 2 and sorted(row["count"] for row in exports) == [4, 5]
        assert all(row["actor"] == "auditor" and row["snapshot"] and row["trace"] for row in exports)
        assert "Bearer private-token" not in str(exports)

    # 静的な合成行の照合だけでなく、実際の公開・閲覧の二段判断が作る記録を検査する。
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "actual-judgment.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "actual-judgment-objects"))
    actor[:] = ["owner", False, True]
    group_input = {
        "kind": "プロジェクト",
        "name": "判断記録の合成組織",
        "leaders": ["owner", "first-reviewer", "second-reviewer"],
        "members": ["auditor"],
    }
    with checked_response("actual-group", "/api/groups", json=group_input) as response:
        real_group = response.json()
        assert real_group["name"] == group_input["name"]
    steps = ["person/first-reviewer", "person/second-reviewer"]
    doc_input = {"project": real_group["id"], "steps": steps, "request_access": True, "access_steps": steps}
    with checked_response("actual-document", "/api/documents", json=doc_input) as response:
        created = response.json()
        assert created["project"] == real_group["id"]
    real_path = "/api/documents/" + created["id"]
    draft_input = {
        "expected": created["sequence"],
        "title": "判断記録の合成文書",
        "sections": [{"heading": "合成本文", "text": "本文の秘密を監査へ出さない"}],
    }
    with checked_response("actual-draft", real_path + "/revisions", json=draft_input) as response:
        pending = response.json()
        assert pending["draft"] and pending["published"] is None
    publication_reason, access_reason, rejection_reason = (
        "公開判断の合成非公開理由",
        "閲覧判断の合成非公開理由",
        "差戻しの合成非公開理由",
    )
    actor[:] = ["first-reviewer", False, False]
    vote = {
        "expected": pending["sequence"],
        "revision": pending["draft"],
        "accept": True,
        "reason": publication_reason,
    }
    with checked_response("actual-first-publication", real_path + "/votes", json=vote) as response:
        first_approval = response.json()
        assert first_approval["published"] is None
    actor[:] = ["second-reviewer", False, False]
    vote = {"expected": first_approval["sequence"], "revision": pending["draft"], "accept": True}
    with checked_response("actual-final-publication", real_path + "/votes", json=vote) as response:
        final_approval = response.json()
        assert final_approval["published"] == pending["draft"]
    actor[:] = ["reader", False, False]
    with checked_response("actual-access-request", real_path + "/access-requests") as response:
        access = response.json()
        assert access["status"] == "承認待ち"
    access_path = "/api/access-requests/" + access["id"] + "/votes"
    actor[:] = ["first-reviewer", False, False]
    with checked_response(
        "actual-first-access",
        access_path,
        json={"expected": access["generation"], "accept": True, "reason": access_reason},
    ) as response:
        first_access = response.json()
        assert first_access["status"] == "承認待ち"
    actor[:] = ["second-reviewer", False, False]
    with checked_response(
        "actual-final-access", access_path, json={"expected": first_access["generation"], "accept": True}
    ) as response:
        final_access = response.json()
        assert final_access["status"] == "承認済み"
    actor[:] = ["owner", False, True]
    with checked_response(
        "actual-new-draft", real_path + "/revisions", json={**draft_input, "expected": final_approval["sequence"]}
    ) as response:
        later_draft = response.json()
        assert later_draft["draft"] != final_approval["published"]
    actor[:] = ["first-reviewer", False, False]
    vote = {
        "expected": later_draft["sequence"],
        "revision": later_draft["draft"],
        "accept": False,
        "reason": rejection_reason,
    }
    with checked_response("actual-return", real_path + "/votes", json=vote) as response:
        returned = response.json()
        assert returned["published"] == final_approval["published"] and returned["draft"] is None

    with transaction() as db:
        candidate_events = {
            (e["kind"], e["actor"]): e
            for e in db.rows("audit")
            if e["document"] == created["id"] and e["kind"] in ("承認", "閲覧承認", "差戻し")
        }
        expected_decisions = [
            ("承認", "first-reviewer", pending["draft"], publication_reason),
            ("閲覧承認", "first-reviewer", pending["draft"], access_reason),
            ("差戻し", "first-reviewer", later_draft["draft"], rejection_reason),
        ]
        assert len(candidate_events) == 5
        assert len(db.rows("decision")) == 3
        for kind, subject, revision, reason in expected_decisions:
            e = candidate_events[kind, subject]
            saved = db.get("decision", e["decision_key"])
            assert saved["reason"] == reason and saved["reason_recorded"] is True
            assert (saved["event"], saved["document"], saved["revision"], saved["result"]) == (
                e["id"],
                created["id"],
                revision,
                kind,
            )
            assert e["actor"] == saved["actor"] == subject
        for kind in ("承認", "閲覧承認"):
            e = candidate_events[kind, "second-reviewer"]
            assert e["reason_recorded"] is False and "decision_key" not in e
    actor[:] = ["auditor", True, False]
    actual_query = {"document": created["id"], "trace": candidate_events["承認", "first-reviewer"]["trace"]}
    with checked_response("actual-decision-audit", list_path, params=actual_query) as response:
        actual = response.json()
        assert len(actual["rows"]) == 1 and actual["rows"][0]["decision"]["reason_recorded"] is True
    decision_row = actual["rows"][0]
    assert (decision_row["revision"], decision_row["kind"], decision_row["actor"]) == (
        pending["draft"],
        "承認",
        "first-reviewer",
    )
    assert publication_reason not in str(actual) and draft_input["sections"][0]["text"] not in str(actual)
    with checked_response(
        "actual-decision-export",
        export_path,
        params={**actual_query, "as_of": actual["as_of"], "snapshot": actual["snapshot"]},
    ) as response:
        assert response.json() == actual["rows"]
    # 同じ担当者の別版の判断レコードを誤って結び付けても、理由を記録済みと扱わない。
    with transaction(True) as db:
        bad = db.get("decision", decision_row["decision"]["id"])
        db.put("decision", {**bad, "revision": later_draft["draft"]})
    with checked_response("actual-mismatched-decision", list_path, params=actual_query) as response:
        mismatch = response.json()["rows"][0]
        assert mismatch["decision"] is None and mismatch["reason_recorded"] is None
    with transaction(True) as db:
        db.get("decision", bad["id"])
        db.put("decision", bad)
    actor[:] = ["outsider", True, False]
    with checked_response("actual-other-organization", list_path, params=actual_query) as response:
        assert response.json()["rows"] == []


def test_activity_trace_summary(client):
    """同じ要求IDでも本人・所属監査に許可された履歴だけを時刻順に投影し、他人・範囲外・失効後の調査を拒否する。"""
    from uuid import uuid4

    from packages.database.src.store import transaction

    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def post(route, body):
        response = client.post(route, json=body)
        assert response.status_code == 201
        return response.json()

    permitted = post(
        "/api/groups", {"kind": "プロジェクト", "name": "合成監査", "leaders": ["owner"], "members": ["auditor"]}
    )
    hidden = post("/api/groups", {"kind": "プロジェクト", "name": "別監査", "leaders": ["owner"]})
    doc, other_doc = [post("/api/documents", {"project": group["id"]}) for group in (permitted, hidden)]
    trace, other_trace = str(uuid4()), str(uuid4())
    expected = [
        {"kind": "閲覧", "time": "2026-12-01T00:02:00+00:00", "trace": trace},
        {"kind": "公開", "time": "2026-12-01T00:01:00+00:00", "trace": trace},
    ]
    secret = "fixture-private-document-question-token-signature"
    rows = [
        (expected[0], doc["id"], "reader"),
        (expected[1], doc["id"], "reader"),
        (expected[0] | {"time": "2026-12-01T03:00:00+00:00"}, other_doc["id"], "other"),
        (expected[0] | {"trace": other_trace}, doc["id"], "reader"),
    ]
    with transaction(write=True) as db:
        for event, document, subject in rows:
            db.put(
                "audit",
                {
                    "id": "z/" + document + "/" + str(uuid4()),
                    **event,
                    "document": document,
                    "actor": subject,
                    "revision": secret,
                    "question": secret,
                },
            )
    path = "/api/activity/" + trace
    actor[:] = ["reader", False, False]
    response = client.get(path)
    assert response.status_code == 200 and response.json() == expected
    assert client.get(path + "?scope=organization").status_code == 403
    actor[:] = ["auditor", True, False]
    response = client.get(path + "?scope=organization")
    assert response.status_code == 200 and response.json() == expected, (
        "[activity-scope] 同じ要求の範囲外履歴を返さない"
    )
    assert secret not in response.text and other_trace not in response.text
    actor[:] = ["outsider", True, False]
    assert client.get(path + "?scope=organization").status_code == 404
    actor[:] = ["owner", False, True]
    result = client.put(
        "/api/groups/" + permitted["id"],
        json={
            "expected": permitted["generation"],
            "kind": "プロジェクト",
            "name": "合成監査",
            "leaders": ["owner"],
            "members": [],
        },
    )
    assert result.status_code == 200
    actor[:] = ["auditor", True, False]
    assert client.get(path + "?scope=organization").status_code == 404, "[activity-revoked] 現在の所属で調査を拒否"


def session111(actor, path, *, method="GET", body=None, username=None, admin=False, cookie=None):
    """API Gateway が認証した合成クレームを、実セッション入口に渡す。"""
    import json
    from types import SimpleNamespace
    from uuid import uuid4

    from packages.backend.src.api import handler
    from packages.backend.src.browser_session import COOKIE, proof

    route, _, query = path.partition("?")
    token = "synthetic-account-" + actor
    claims = {
        "sub": actor,
        "token_use": "access",
        "cognito:groups": '["admins"]' if admin else "[]",
    }
    if username is not None:
        claims["username"] = username
    event = {
        "version": "2.0",
        "routeKey": "ANY /api/{proxy+}",
        "rawPath": route,
        "rawQueryString": query,
        "headers": {
            "authorization": "Bearer " + token,
            "content-type": "application/json",
            "x-fumitsugi-origin": "synthetic-test-origin",
        },
        "cookies": [COOKIE + "=" + (proof(token) if cookie is None else cookie)],
        "requestContext": {
            "http": {"method": method, "path": route, "sourceIp": "127.0.0.1"},
            "authorizer": {"jwt": {"claims": claims}},
        },
        "isBase64Encoded": False,
    }
    if body is not None:
        event["body"] = json.dumps(body, ensure_ascii=False)
    result = handler(event, SimpleNamespace(aws_request_id=str(uuid4())))
    return result["statusCode"], json.loads(result["body"]), result["headers"]


def test_verified_profile_contact(client, monkeypatch, caplog):
    """本人が必要なときだけ確認済みの連絡先を照合し、未確認・別人・取得失敗を開示せず、同期で氏名や所属を上書きしない。"""
    import io
    import json
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src.directory import provision
    from packages.database.src.store import transaction

    original = dict(
        id="contact-owner", name="本人が訂正した氏名", display_name="同名", generation=2, private="限定"
    )
    other = dict(id="contact-peer", name="同名利用者", display_name="同名", generation=1, private="別人限定")
    with transaction(write=True) as db:
        db.put("profile", original)
        db.put("profile", other)

    def snapshot():
        with transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    before = snapshot()
    route = "/api/profile"
    address = "verified-contact@example.invalid"
    identity = Mock()
    function = Mock()

    def provider(subject="contact-owner", verified="true", enabled=True, email=address):
        identity.admin_get_user.return_value = {
            "Enabled": enabled,
            "UserAttributes": [
                {"Name": k, "Value": v}
                for k, v in {
                    "sub": subject,
                    "email": email,
                    "email_verified": verified,
                    "name": "旧氏名",
                    "nickname": "旧表示名",
                    "custom:private": "外部限定",
                }.items()
            ],
        }

    def invoke(**options):
        data = json.loads(options["Payload"])
        assert data == {"operation": "verified_contact", "username": "identity-owner", "subject": "contact-owner"}
        try:
            result = provision(data, None)
        except ClientError:
            return {"FunctionError": "Unhandled"}
        return {"Payload": io.BytesIO(json.dumps(result).encode())}

    function.invoke.side_effect = invoke
    monkeypatch.setenv("POOL", "synthetic-pool")
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-directory")
    monkeypatch.setattr(
        boto3, "client", lambda service, **kw: {"cognito-idp": identity, "lambda": function}[service]
    )
    provider()
    status, body, _ = session111(original["id"], route, username="identity-owner")
    expected = {k: v for k, v in original.items() if k != "private"}
    assert (status, body, function.invoke.call_count) == (200, expected, 0)
    status, body, headers = session111(
        original["id"],
        route + "?contact=true&username=contact-peer&subject=contact-peer",
        username="identity-owner",
    )
    assert (status, body, headers["cache-control"]) == (
        200,
        expected | {"contact_status": "確認済み", "verified_contact": address},
        "private, no-store",
    )
    identity.admin_get_user.assert_called_once_with(UserPoolId="synthetic-pool", Username="identity-owner")
    assert not identity.admin_create_user.called
    for verified, mail in (("false", address), ("TRUE", address), ("true", "invalid")):
        provider(verified=verified, email=mail)
        status, body, _ = session111(original["id"], route + "?contact=true", username="identity-owner")
        assert (status, body) == (200, expected | {"contact_status": "未確認"}), (
            "[contact-verified-only] 確認されていない連絡先は返さない"
        )
    for mismatch in ({"subject": other["id"]}, {"enabled": False}):
        provider(**mismatch)
        status, body, _ = session111(original["id"], route + "?contact=true", username="identity-owner")
        assert (status, body) == (503, {"detail": "確認済みの連絡先を取得できません。"})
    provider()
    identity.admin_get_user.side_effect = ClientError({"Error": {"Code": "ThrottlingException"}}, "AdminGetUser")
    status, body, _ = session111(original["id"], route + "?contact=true", username="identity-owner")
    assert (status, body) == (503, {"detail": "確認済みの連絡先を取得できません。"})
    identity.admin_get_user.side_effect = None
    calls = function.invoke.call_count
    status, body, _ = session111(original["id"], route + "?contact=true")
    assert (status, body, function.invoke.call_count) == (
        503,
        {"detail": "確認済みの連絡先を取得できません。"},
        calls,
    )
    status, body, _ = session111(
        original["id"], route + "?contact=true", username="identity-owner", cookie="invalid"
    )
    assert (status, function.invoke.call_count) == (401, calls)
    assert snapshot() == before
    assert all(value not in caplog.text for value in (address, "identity-owner", "外部限定"))


def test_stopped_contact_session(client, monkeypatch, tmp_path):
    """利用停止前に発行された同じセッションでも、停止確定後の本人情報・委任・文書操作を拒み、連絡先照合中の停止も反映する。"""
    import io
    import json
    import sqlite3
    from unittest.mock import Mock

    import boto3

    from packages.database.src.store import transaction

    target = "stopping111"
    peer = "namesake111"
    with sqlite3.connect(tmp_path / "wiki.db") as conn:
        conn.execute("PRAGMA journal_mode=WAL")
    for actor in (target, peer):
        status, body, _ = session111(
            actor, "/api/profile", method="PUT", body={"name": "同名", "display_name": "同じ表示", "expected": 0}
        )
        assert (status, body["id"], body["generation"]) == (200, actor, 1)
    status, before, _ = session111(target, "/api/me", admin=True)
    assert (status, before["subject"], before["admin"]) == (200, target, True)
    change = {"action": "利用停止", "target": target}
    route = "/api/organization-changes"
    status, preview, _ = session111("remaining-admin", route + "/preview", method="POST", body=change, admin=True)
    assert (status, preview["admin_retained"]) == (200, "remaining-admin")
    calls = Mock()
    monkeypatch.setenv("INVITE_FUNCTION", "directory")

    def stop_during_lookup(**kwargs):
        status, audit, _ = session111(
            "remaining-admin",
            route,
            method="POST",
            body={"change": change, "receipt": preview["receipt"]},
            admin=True,
        )
        assert (status, audit["id"], audit["command"]["target"]) == (200, preview["receipt"], target)
        return {
            "Payload": io.BytesIO(json.dumps({"subject": target, "contact": "stopped@example.invalid"}).encode())
        }

    calls.invoke.side_effect = stop_during_lookup
    monkeypatch.setattr(boto3, "client", lambda service, **kw: calls)
    status, body, _ = session111(target, "/api/profile?contact=true", username="old-token", admin=True)
    assert (status, body) == (403, {"detail": "このアカウントの利用は停止されています。"}), (
        "[contact-stop-recheck] 連絡先照合中に確定した停止を再評価"
    )
    assert calls.invoke.call_count == 1

    def snapshot():
        with transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    stopped = snapshot()
    paths = [
        ("GET", "/api/me", None),
        ("GET", "/api/profile?contact=true", None),
        ("PUT", "/api/profile", {"name": "変更", "display_name": "上書き", "expected": 1}),
        ("GET", "/api/catalog", None),
        ("GET", "/api/groups", None),
        ("GET", "/api/access-requests", None),
        ("GET", "/api/documents/" + "a" * 32, None),
        ("POST", "/api/access-requests/" + "a" * 32 + "/votes", {"expected": 1, "accept": True}),
        ("POST", "/api/invitations", {"email": "old@example.invalid", "name": "旧", "display_name": "旧"}),
    ]
    for method, path, data in paths:
        status, body, _ = session111(target, path, method=method, body=data, admin=True, username="old-token")
        assert (status, body) == (403, {"detail": "このアカウントの利用は停止されています。"})
    assert calls.invoke.call_count == 1
    assert snapshot() == stopped
    status, body, _ = session111(peer, "/api/profile")
    assert (status, body["id"], body["generation"]) == (200, peer, 1)
    status, body, _ = session111("remaining-admin", "/api/me", admin=True)
    assert (status, body["admin"]) == (200, True)
    with transaction() as db:
        row = db.get("org-audit", preview["receipt"])
        assert row["actor"] == "remaining-admin" and row["command"]["target"] == target
        assert db.get("profile", target)["disabled"] is True
        assert not db.get("profile", peer).get("disabled")


def test_invitation_profile_rejoin_boundary(client, monkeypatch, caplog):
    """同名者の招待再送、本人訂正の別タブ、連絡先の同期失敗、停止と新しい主体での再参加を実セッションと確定行で照合する。"""
    import io
    import json
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src import directory
    from packages.backend.src.wiki import Wiki
    from packages.database.src.objects import Objects
    from packages.database.src.store import transaction

    first, peer, rejoined, admin = "old-111", "peer-111", "new-111", "admin-111"
    email, peer_email = "first111@example.invalid", "peer111@example.invalid"
    original = {"email": email, "name": "同名", "display_name": "同じ表示"}
    identity, function = Mock(), Mock()
    subjects = {email: first, peer_email: peer}
    accounts = {}
    ambiguous_result = True

    def attributes(address):
        return [
            {"Name": k, "Value": v}
            for k, v in {
                "sub": subjects[address],
                "email": address,
                "email_verified": "true",
                "name": original["name"],
                "nickname": original["display_name"],
                "custom:private": "外部非公開",
            }.items()
        ]

    def create(**options):
        address = options["Username"]
        if address in accounts:
            raise ClientError({"Error": {"Code": "UsernameExistsException"}}, "AdminCreateUser")
        accounts[address] = attributes(address)
        return {"User": {"Attributes": accounts[address], "Enabled": True}}

    def get(**options):
        return {"Enabled": True, "UserAttributes": accounts[options["Username"]]}

    def invoke(**options):
        nonlocal ambiguous_result
        data = json.loads(options["Payload"])
        result = directory.provision(data, None)
        if ambiguous_result:
            ambiguous_result = False
            return {"FunctionError": "Unhandled"}
        return {"Payload": io.BytesIO(json.dumps(result, ensure_ascii=False).encode())}

    identity.admin_create_user.side_effect = create
    identity.admin_get_user.side_effect = get
    function.invoke.side_effect = invoke
    monkeypatch.setenv("POOL", "synthetic-only")
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-only")
    monkeypatch.setattr(
        boto3, "client", lambda service, **kw: {"cognito-idp": identity, "lambda": function}[service]
    )

    def rows():
        with transaction() as db:
            return {
                (kind, key): (version, data)
                for kind, key, version, data in db.sql(
                    "SELECT kind,id,version,payload FROM entries ORDER BY kind,id"
                ).fetchall()
            }

    def call(subject, method, path, body=None, *, elevated=False, username=None):
        status, value, _ = session111(subject, path, method=method, body=body, admin=elevated, username=username)
        return status, value

    before = rows()
    # 外部の作成成功後に応答だけ消失しても、再試行で同じ識別子を取得する。
    assert call(admin, "POST", "/api/invitations", original, elevated=True)[0] == 503
    assert email in accounts and rows() == before
    for subject, address in ((first, email), (peer, peer_email)):
        code, invited = call(admin, "POST", "/api/invitations", original | {"email": address}, elevated=True)
        assert (code, invited) == (201, {"id": subject, "name": "同名", "display_name": "同じ表示"})
    before = rows()
    assert call(admin, "POST", "/api/invitations", original, elevated=True)[0] == 201
    assert rows() == before
    with transaction(write=True) as db:
        seed = Wiki(db, Objects(), admin, admin=True)
        team = group(seed, "部署", leaders=[first], members=[peer, admin])
        project = group(seed, leaders=[admin], members=[first, peer])
        document = update(seed, doc(seed, project, viewers=[team["id"]], access_steps=["delegate/" + team["id"]]))
        db.put("profile", db.get("profile", first) | {"private": "旧主体限定"})
        db.put("profile", db.get("profile", peer) | {"private": "別人限定"})
    change_route = "/api/organization-changes"

    def apply(command):
        code, ticket = call(admin, "POST", change_route + "/preview", command, elevated=True)
        assert code == 200
        code, event = call(
            admin, "POST", change_route, {"change": command, "receipt": ticket["receipt"]}, elevated=True
        )
        assert code == 200
        return ticket, event

    apply({"action": "付与", "target": first})
    code, left = call(first, "GET", "/api/profile")
    code2, right = call(first, "GET", "/api/profile")
    assert (code, code2, left, right) == (200, 200, left, left) and left["generation"] == 0
    before = rows()
    revised = {"name": "訂正氏名", "display_name": "新表示", "expected": left["generation"]}
    code, saved = call(first, "PUT", "/api/profile", revised)
    assert (code, saved) == (200, {"id": first, "name": "訂正氏名", "display_name": "新表示", "generation": 1})
    after = rows()
    assert after.keys() == before.keys()
    assert {key for key in before if before[key] != after[key]} == {("profile", first)}
    assert call(first, "PUT", "/api/profile", revised | {"display_name": "別タブ"}) == (
        409,
        {"detail": PROFILE_CONFLICT},
    )
    assert call(admin, "POST", "/api/invitations", original, elevated=True)[0] == 409
    assert rows() == after

    identity.admin_get_user.side_effect = ClientError({"Error": {"Code": "ThrottlingException"}}, "AdminGetUser")
    assert call(first, "GET", "/api/profile?contact=true", username=email)[0] == 503
    identity.admin_get_user.side_effect = get
    code, verified = call(first, "GET", "/api/profile?contact=true", username=email)
    assert (code, verified) == (200, saved | {"contact_status": "確認済み", "verified_contact": email})
    assert call(first, "GET", "/api/profile?contact=true", username=peer_email)[0] == 503
    assert rows() == after

    stop = {"action": "利用停止", "target": first}
    ticket, stopped = apply(stop)
    assert ticket["sole"] == [team["id"]] and ticket["admin_retained"] == admin
    assert stopped["actor"] == admin and stopped["command"]["target"] == first
    before = rows()
    assert call(admin, "POST", change_route, {"change": stop, "receipt": ticket["receipt"]}, elevated=True) == (
        200,
        stopped,
    )
    assert call(first, "GET", "/api/me", elevated=True) == (403, {"detail": PROFILE_SUSPENDED})
    assert call(admin, "POST", "/api/invitations", original, elevated=True)[0] == 409
    assert rows() == before

    # 外部識別子の再発行を合成。表示名やメールが同じでも旧subの権限・停止・監査は継承しない。
    subjects[email] = rejoined
    accounts[email] = attributes(email)
    code, invited = call(admin, "POST", "/api/invitations", original, elevated=True)
    assert (code, invited["id"]) == (201, rejoined)
    after = rows()
    assert after.keys() - before.keys() == {("profile", rejoined)}
    assert {key: after[key] for key in before} == before
    assert call(rejoined, "GET", "/api/me") == (200, {"subject": rejoined, "admin": False, "auditor": False})
    assert call(rejoined, "GET", "/api/groups/" + team["id"] + "/members")[0] == 404
    assert call(rejoined, "GET", "/api/documents/" + document["id"])[0] == 404
    assert call(rejoined, "POST", change_route + "/preview", stop)[0] == 403
    code, contact = call(rejoined, "GET", "/api/profile?contact=true", username=email)
    assert (code, contact["id"], contact["verified_contact"]) == (200, rejoined, email)
    assert call(first, "GET", "/api/profile?contact=true", username=email, elevated=True)[0] == 403
    code, namesake = call(peer, "GET", "/api/profile")
    assert (code, namesake) == (200, {"id": peer, "name": "同名", "display_name": "同じ表示", "generation": 0})
    assert call(admin, "GET", "/api/me", elevated=True)[1]["admin"] is True
    with transaction() as db:
        assert db.get("org-audit", ticket["receipt"]) == stopped
        assert db.get("profile", first)["private"] == "旧主体限定"
        assert db.get("profile", first)["disabled"] is True
        assert db.get("profile", peer)["private"] == "別人限定"
        assert "private" not in db.get("profile", rejoined)
        roles = db.get("governance", "administrators")
        assert first in roles["disabled"] and roles["roles"][first] is False and rejoined not in roles["roles"]
        assert all(rejoined not in row["leaders"] + row["members"] for row in db.rows("group"))
    assert all(secret not in repr(rows()) for secret in (email, peer_email, "外部非公開"))
    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))


def test_concurrent_profile_and_administrator_retirement(client, monkeypatch, tmp_path):
    """別セッションの相互停止・剥奪と本人訂正の競合を実通信と確定行で照合し、最後の管理者を維持する。"""
    import asyncio
    import json
    import sqlite3
    from concurrent.futures import ThreadPoolExecutor
    from contextlib import contextmanager
    from threading import Barrier, Event, Lock

    from packages.backend.src import authentication, directory, organization_changes
    from packages.backend.src.browser_session import proof

    route = "/api/organization-changes"
    profile = {"name": "同名", "display_name": "同じ表示", "expected": 0}

    def fresh(label):
        path = tmp_path / (label + ".db")
        monkeypatch.setenv("WIKI_DB", str(path))
        monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / (label + "-objects")))
        return path

    def call(actor, method, path, body=None, *, admin=False, cookie=None):
        status, response, headers = session111(actor, path, method=method, body=body, admin=admin, cookie=cookie)
        return status, response, headers

    def threaded(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    def rows(path):
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as conn:
            return {
                (kind, identifier): (version, json.loads(payload))
                for kind, identifier, version, payload in conn.execute(
                    "SELECT kind,id,version,payload FROM entries ORDER BY kind,id"
                )
            }

    def preview(actor, action, target):
        command = {"action": action, "target": target}
        status, data, _ = call(actor, "POST", route + "/preview", command, admin=True)
        assert status == 200
        return {"change": command, "receipt": data["receipt"]}

    def add(actor, *, admin=False):
        status, body, _ = call(actor, "PUT", "/api/profile", profile, admin=admin)
        assert (status, body) == (200, {"id": actor, "name": "同名", "display_name": "同じ表示", "generation": 1})

    for action in ("利用停止", "剥奪"):
        path = fresh("mutual-" + action)
        a, b, namesake = "admin-a", "admin-b", "namesake"
        for actor in (a, b, namesake):
            add(actor, admin=actor != namesake)
        # 管理対象を明示して、外部のトークン属性から最後の管理者数を推測しない。
        grant_b = preview(a, "付与", b)
        assert call(a, "POST", route, grant_b, admin=True)[0] == 200
        grant_a = preview(b, "付与", a)
        assert call(b, "POST", route, grant_a, admin=True)[0] == 200
        tickets = {a: preview(a, action, b), b: preview(b, action, a)}
        assert tickets[a]["receipt"] != tickets[b]["receipt"]
        before = rows(path)
        assert call(a, "POST", route, {**tickets[a], "receipt": tickets[b]["receipt"]}, admin=True)[0] == 409
        assert call(namesake, "POST", route, tickets[a])[0] == 403
        assert rows(path) == before
        gate, mutex, concurrent_attempt = Barrier(2), Lock(), Event()
        attempts = 0
        normal_tx, normal_apply = authentication.transaction, organization_changes.apply

        @contextmanager
        def overlapping_transaction(*, write=False):
            nonlocal attempts
            with mutex:
                attempts += 1
                if attempts == 2:
                    concurrent_attempt.set()
            with normal_tx(write=write) as db:
                yield db

        def overlapping_change(wiki, command_, receipt):
            assert concurrent_attempt.wait(5), "別管理者の同時トランザクションがありません。"
            return normal_apply(wiki, command_, receipt)

        def try_change(actor):
            gate.wait(timeout=5)
            return threaded(lambda: call(actor, "POST", route, tickets[actor], admin=True))

        with monkeypatch.context() as local:
            local.setattr(authentication, "transaction", overlapping_transaction)
            local.setattr(organization_changes, "apply", overlapping_change)
            with ThreadPoolExecutor(max_workers=2) as workers:
                responses = dict(zip((a, b), workers.map(try_change, (a, b)), strict=True))
        assert attempts == 2 and concurrent_attempt.is_set()
        assert sorted(r[0] for r in responses.values()) == [200, 403]
        [winner] = [actor for actor in (a, b) if responses[actor][0] == 200]
        loser = b if winner == a else a
        result = responses[winner][1]
        assert (result["actor"], result["command"], result["id"]) == (
            winner,
            tickets[winner]["change"] | {"parent": None},
            tickets[winner]["receipt"],
        )
        if action == "利用停止":
            assert responses[loser][1] == {"detail": PROFILE_SUSPENDED}
        else:
            assert responses[loser][1] == {"detail": DIRECTORY_RESTRICTED}
        after = rows(path)
        changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
        audit = ("org-audit", result["id"])
        expected = {("governance", "administrators"), ("policy", "workflow"), audit}
        if action == "利用停止":
            expected.add(("profile", loser))
        assert changed == expected
        assert after[audit] == (1, result)
        assert audit not in before
        previous = before[("governance", "administrators")][1]
        roles = after[("governance", "administrators")][1]
        assert roles["generation"] == previous["generation"] + 1
        assert after[("governance", "administrators")][0] == before[("governance", "administrators")][0] + 2
        assert after[("policy", "workflow")][0] == before[("policy", "workflow")][0] + 1
        assert after[("policy", "workflow")][1] == before[("policy", "workflow")][1]
        assert roles["roles"] == {winner: True, loser: False}
        assert roles.get("disabled", []) == ([loser] if action == "利用停止" else [])
        assert after[("profile", winner)] == before[("profile", winner)]
        assert after[("profile", namesake)] == before[("profile", namesake)]
        if action == "利用停止":
            stopped = after[("profile", loser)][1]
            assert stopped == before[("profile", loser)][1] | {"disabled": True, "generation": 2}
            assert after[("profile", loser)][0] == before[("profile", loser)][0] + 1
            assert call(loser, "GET", "/api/me", admin=True)[:2] == (403, {"detail": PROFILE_SUSPENDED})
        else:
            assert after[("profile", loser)] == before[("profile", loser)]
            assert call(loser, "GET", "/api/me", admin=True)[1]["admin"] is False
        assert call(winner, "GET", "/api/me", admin=True)[1]["admin"] is True
        assert call(namesake, "GET", "/api/me")[1]["admin"] is False
        assert call(winner, "GET", "/api/me", admin=True, cookie=proof("synthetic-account-" + loser))[0] == 401
        assert call(winner, "POST", route + "/preview", {"action": action, "target": winner}, admin=True)[0] == 422
        assert call(winner, "POST", route, tickets[winner], admin=True)[:2] == (200, result)
        assert call(loser, "POST", route, tickets[winner], admin=True)[0] == 403
        assert rows(path) == after

    # 先行要求が実際の書込みトランザクションに入った後で後行要求を開始する。
    # 呼出し先は元の処理をそのまま実行し、どちらを先に確定するかだけ合成する。
    for stop_first in (True, False):
        path = fresh("profile-first-" + str(stop_first))
        admin, actor, peer = "remaining-admin", "profile-target", "profile-peer"
        add(admin, admin=True)
        add(actor)
        add(peer)
        command = preview(admin, "利用停止", actor)
        changed_profile = {"name": "訂正", "display_name": "本人更新", "expected": 1}
        before = rows(path)
        entered, another_transaction = Event(), Event()
        original_apply, original_own, original_transaction = (
            organization_changes.apply,
            directory.own_profile,
            authentication.transaction,
        )

        def pause():
            entered.set()
            assert another_transaction.wait(5), "後行要求がトランザクションへの進入を試行していません。"

        @contextmanager
        def observe_transaction(*, write=False):
            if entered.is_set():
                another_transaction.set()
            with original_transaction(write=write) as db:
                yield db

        def apply_checked(wiki, command_, receipt):
            if stop_first:
                pause()
            return original_apply(wiki, command_, receipt)

        def own_checked(wiki, command_=None):
            if not stop_first and command_ is not None:
                pause()
            return original_own(wiki, command_)

        def stop():
            return call(admin, "POST", route, command, admin=True)

        def update_profile():
            return call(actor, "PUT", "/api/profile", changed_profile)

        first, second = (stop, update_profile) if stop_first else (update_profile, stop)

        def follow():
            assert entered.wait(5), "先行要求の書込みトランザクションが開始されていません。"
            return threaded(second)

        with monkeypatch.context() as local:
            local.setattr(authentication, "transaction", observe_transaction)
            local.setattr(organization_changes, "apply", apply_checked)
            local.setattr(directory, "own_profile", own_checked)
            with ThreadPoolExecutor(max_workers=2) as workers:
                future1 = workers.submit(threaded, first)
                future2 = workers.submit(follow)
                response1, response2 = future1.result(), future2.result()
        assert entered.is_set() and another_transaction.is_set()
        if stop_first:
            assert response1[0] == 200
            assert response2[:2] == (403, {"detail": PROFILE_SUSPENDED})
            stopped = response1[1]
            old = before[("profile", actor)][1]
            assert rows(path)[("profile", actor)][1] == old | {"generation": 2, "disabled": True}
        else:
            assert response1[:2] == (
                200,
                {"id": actor, "name": "訂正", "display_name": "本人更新", "generation": 2},
            )
            assert response2[:2] == (409, {"detail": CHANGE_REFRESH})
            intermediate = rows(path)
            assert {
                key for key in before.keys() | intermediate.keys() if before.get(key) != intermediate.get(key)
            } == {("profile", actor)}
            refreshed = preview(admin, "利用停止", actor)
            assert refreshed["receipt"] != command["receipt"]
            status, stopped, _ = call(admin, "POST", route, refreshed, admin=True)
            assert status == 200
            assert rows(path)[("profile", actor)][1] == response1[1] | {"generation": 3, "disabled": True}
        after = rows(path)
        audit = ("org-audit", stopped["id"])
        assert after[audit] == (1, stopped)
        assert (stopped["actor"], stopped["command"]["target"], stopped["impact"]["admin_retained"]) == (
            admin,
            actor,
            admin,
        )
        assert {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)} == {
            ("profile", actor),
            ("governance", "administrators"),
            ("policy", "workflow"),
            audit,
        }
        assert call(peer, "GET", "/api/profile")[1] == before[("profile", peer)][1]
        assert call(actor, "PUT", "/api/profile", changed_profile)[:2] == (403, {"detail": PROFILE_SUSPENDED})
        assert call(admin, "GET", "/api/me", admin=True)[1]["admin"] is True
        assert rows(path) == after


def test_external_directory_identity_boundary(client, monkeypatch, caplog):
    """外部本人照合が無効・曖昧・通信欠損なら招待と連絡先返却を確定しない。"""
    import io
    import json
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src import directory
    from packages.database.src.store import transaction

    address = "directory-test@example.invalid"
    invitation = {"email": address, "name": "同名", "display_name": "同じ表示"}
    attrs = [
        {"Name": key, "Value": value}
        for key, value in {
            "sub": "existing-directory-subject",
            "email": address,
            "email_verified": "true",
            "name": invitation["name"],
            "nickname": invitation["display_name"],
        }.items()
    ]
    identity, function = Mock(), Mock()
    monkeypatch.setenv("POOL", "synthetic-directory-pool")
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-directory")
    monkeypatch.setattr(
        boto3, "client", lambda service, **kw: {"cognito-idp": identity, "lambda": function}[service]
    )

    streams = []

    def local_invoke(**options):
        assert options["FunctionName"] == "synthetic-directory"
        result = directory.provision(json.loads(options["Payload"]), None)
        stream = io.BytesIO(json.dumps(result).encode())
        streams.append(stream)
        return {"Payload": stream}

    function.invoke.side_effect = local_invoke

    def snapshot():
        with transaction() as db:
            return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()

    def invite():
        status, data, _ = session111(
            "directory-admin", "/api/invitations", method="POST", body=invitation, admin=True
        )
        return status, data

    def contact():
        status, data, headers = session111(
            "existing-directory-subject", "/api/profile?contact=true", username=address
        )
        return status, data, headers

    before = snapshot()
    conflict = (409, {"detail": "登録済みの利用者情報と一致しません。"})
    unavailable = (503, {"detail": "確認済みの連絡先を取得できません。"})
    # 新規作成も旧IDの再送も、有効性・一意な属性が確認できるときだけ記録する。
    for retry in (False, True):
        identity.admin_create_user.side_effect = (
            ClientError({"Error": {"Code": "UsernameExistsException"}}, "AdminCreateUser") if retry else None
        )
        for extra, values in (
            ({"Enabled": False}, attrs),
            ({}, attrs),
            ({"Enabled": "true"}, attrs),
            ({"Enabled": True}, [{"Name": "sub", "Value": "other-subject"}, *attrs]),
            ({"Enabled": True}, [{"Name": "email", "Value": "other@example.invalid"}, *attrs]),
        ):
            identity.admin_create_user.return_value = {"User": {"Attributes": values, **extra}}
            identity.admin_get_user.return_value = {"UserAttributes": values, **extra}
            assert invite() == conflict
            assert contact()[:2] == unavailable
            assert snapshot() == before
            assert all(stream.closed for stream in streams)
    identity.admin_get_user.return_value = {"UserAttributes": attrs, "Enabled": True}
    assert invite() == (
        201,
        {"id": "existing-directory-subject", "name": "同名", "display_name": "同じ表示"},
    )
    confirmed = snapshot()
    status, body, headers = contact()
    assert (status, body["id"], body["verified_contact"], headers["cache-control"]) == (
        200,
        "existing-directory-subject",
        address,
        "private, no-store",
    )
    assert snapshot() == confirmed

    class Interrupted(io.BytesIO):
        def read(self, *args, **kwargs):
            raise OSError("合成外部通信の切断")

    interrupted = []

    def failed(**options):
        stream = Interrupted()
        interrupted.append(stream)
        return {"Payload": stream}

    function.invoke.side_effect = failed
    for _ in range(2):
        assert invite() == (503, {"detail": "招待の結果を取得できません。同じ内容で再度お試しください。"})
        assert contact()[:2] == unavailable
        assert all(stream.closed for stream in interrupted)
        assert snapshot() == confirmed

    # 実行関数のエラー応答も本文を読まずに閉じる。
    def function_error(**options):
        stream = Interrupted()
        interrupted.append(stream)
        return {"Payload": stream, "FunctionError": "Unhandled"}

    function.invoke.side_effect = function_error
    assert invite()[0] == 503 and contact()[:2] == unavailable
    assert all(stream.closed for stream in interrupted)

    class NoClose:
        def read(self):
            raise AssertionError("未確認の本文を読まない")

    function.invoke.side_effect = lambda **options: {"Payload": NoClose()}
    assert invite()[0] == 503 and contact()[:2] == unavailable
    assert snapshot() == confirmed
    function.invoke.side_effect = local_invoke
    assert invite()[0] == 201 and contact()[0] == 200
    assert snapshot() == confirmed
    assert all(stream.closed for stream in streams)
    assert all(secret not in repr(confirmed) + caplog.text for secret in (address, "other@example.invalid"))


@pytest.mark.parametrize(
    "mode",
    [
        "read-edit",
        "read-stop",
        "read-create",
        "edit-edit",
        "invite-edit",
        "edit-invite",
        "invite-stop",
        "stop-invite",
    ],
)
def test_profile_read_and_parallel_invitation_boundary(client, monkeypatch, tmp_path, request, mode):
    """本人情報の読取中停止、同じ世代の訂正、招待再送と訂正・停止の競合を確定行で区別する。"""
    import asyncio
    import io
    import json
    import sqlite3
    from concurrent.futures import ThreadPoolExecutor
    from contextlib import contextmanager
    from threading import Event
    from unittest.mock import Mock

    import boto3

    from packages.backend.src import authentication, directory, organization_changes

    owner, peer, admin = "profile314", "namesake314", "admin314"
    profile_url, change_url, invite_url = "/api/profile", "/api/organization-changes", "/api/invitations"
    data = {"name": "本人限定の氏名", "display_name": "同名", "expected": 0}
    invite_data = {
        "name": data["name"],
        "display_name": data["display_name"],
        "email": "synthetic314@example.invalid",
    }
    changed = {"name": "訂正した氏名", "display_name": "訂正表示", "expected": 1}
    report = []
    calls = Mock()
    calls.invoke.side_effect = lambda **options: {"Payload": io.BytesIO(json.dumps({"subject": owner}).encode())}
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-only")
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: calls if service == "lambda" else None)

    def fresh(mode):
        path = tmp_path / (mode + ".db")
        monkeypatch.setenv("WIKI_DB", str(path))
        with sqlite3.connect(path) as connection:
            assert connection.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)
        actors = (peer, admin) if mode == "read-create" else (owner, peer, admin)
        for actor in actors:
            assert write(actor, data) == (
                200,
                {"id": actor, "name": data["name"], "display_name": data["display_name"], "generation": 1},
            )
        return path

    def rows(path):
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as connection:
            return {
                (kind, key): (version, json.loads(value))
                for kind, key, version, value in connection.execute(
                    "SELECT kind,id,version,payload FROM entries ORDER BY kind,id"
                )
            }

    def call(actor, method, path, body=None):
        return session111(actor, path, method=method, body=body, admin=actor == admin)[:2]

    def write(actor, body):
        return call(actor, "PUT", profile_url, body)

    def read():
        return call(owner, "GET", profile_url)

    def invite():
        return call(admin, "POST", invite_url, invite_data)

    def stop_ticket():
        command = {"action": "利用停止", "target": owner}
        status, result = call(admin, "POST", change_url + "/preview", command)
        assert status == 200
        return {"change": command, "receipt": result["receipt"]}

    def threaded(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    def differences(before, after):
        return {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}

    def stopped_rows(before, after, result):
        audit = ("org-audit", result["id"])
        assert differences(before, after) == {
            ("profile", owner),
            ("governance", "administrators"),
            ("policy", "workflow"),
            audit,
        }
        assert after[("profile", owner)][1] == before[("profile", owner)][1] | {"disabled": True, "generation": 2}
        assert after[audit] == (1, result)
        assert result["actor"] == admin and result["command"]["target"] == owner
        assert result["impact"]["admin_retained"] == admin
        assert after[("governance", "administrators")][1]["roles"][owner] is False

    # 読取の入口認可・本人行の取得後、別要求が確定してから応答処理を続ける。
    if mode.startswith("read-"):
        path = fresh(mode)
        ticket = stop_ticket() if mode == "read-stop" else None
        before = rows(path)
        original = directory.own_profile
        entered, committed = Event(), Event()

        def pause(wiki, command=None):
            result = original(wiki, command)
            if wiki.me == owner and command is None and not entered.is_set():
                assert result == (
                    {"id": owner, "name": "", "display_name": "", "generation": 0}
                    if mode == "read-create"
                    else before[("profile", owner)][1]
                )
                entered.set()
                assert committed.wait(5)
            return result

        def other():
            assert entered.wait(5)
            try:
                if mode == "read-create":
                    return write(owner, changed | {"expected": 0})
                return write(owner, changed) if mode == "read-edit" else call(admin, "POST", change_url, ticket)
            finally:
                committed.set()

        with monkeypatch.context() as patch:
            patch.setattr(directory, "own_profile", pause)
            with ThreadPoolExecutor(max_workers=2) as workers:
                first = workers.submit(threaded, read)
                second = workers.submit(threaded, other)
                status, result = second.result()
                received = first.result()
        assert status == 200 and entered.is_set() and committed.is_set()
        after = rows(path)
        if mode != "read-stop":
            assert received == (200, result)
            assert differences(before, after) == {("profile", owner)}
            assert result == {
                "id": owner,
                "name": changed["name"],
                "display_name": changed["display_name"],
                "generation": 1 if mode == "read-create" else 2,
            }
        else:
            assert received == (403, {"detail": PROFILE_SUSPENDED})
            stopped_rows(before, after, result)
            assert read() == received
        assert rows(path) == after and after[("profile", peer)] == before[("profile", peer)]
        report.append({"case": mode, "reader": received[0], "writer": status, "reader_writes": 0})

    # 先行要求が書込みトランザクションを取得した後、後行要求が書込みを開始する。
    # 外部招待は合成された同一subjectの応答だけを用い、実配送しない。
    else:
        path = fresh(mode)
        ticket = stop_ticket()
        before = rows(path)
        entered, attempted = Event(), Event()
        normal_tx, normal_own, normal_invite, normal_apply = (
            authentication.transaction,
            directory.own_profile,
            directory.invite,
            organization_changes.apply,
        )
        original_calls = calls.invoke.call_count

        def pause():
            entered.set()
            assert attempted.wait(5)

        @contextmanager
        def transaction(*, write=False):
            if write and entered.is_set():
                attempted.set()
            with normal_tx(write=write) as db:
                yield db

        def own(wiki, command=None):
            if mode.startswith("edit-") and wiki.me == owner and command is not None and not entered.is_set():
                pause()
            return normal_own(wiki, command)

        def inviting(wiki, invitation):
            if mode.startswith("invite-"):
                pause()
            return normal_invite(wiki, invitation)

        def apply(wiki, command, receipt):
            if mode.startswith("stop-"):
                pause()
            return normal_apply(wiki, command, receipt)

        def stop():
            return call(admin, "POST", change_url, ticket)

        operations = {"edit": lambda: write(owner, changed), "invite": invite, "stop": stop}
        head, tail = mode.split("-")
        first = operations[head]
        second = (
            (lambda: write(owner, changed | {"display_name": "別タブ"}))
            if mode == "edit-edit"
            else operations[tail]
        )

        def follow():
            assert entered.wait(5)
            return second()

        with monkeypatch.context() as patch:
            patch.setattr(authentication, "transaction", transaction)
            patch.setattr(directory, "own_profile", own)
            patch.setattr(directory, "invite", inviting)
            patch.setattr(organization_changes, "apply", apply)
            with ThreadPoolExecutor(max_workers=2) as workers:
                leader = workers.submit(threaded, first)
                follower = workers.submit(threaded, follow)
                primary, later = leader.result(), follower.result()
        assert entered.is_set() and attempted.is_set()
        assert primary[0] == (201 if head == "invite" else 200)
        assert later[0] == (200 if head == "invite" else 409)
        assert calls.invoke.call_count - original_calls == (0 if mode == "edit-edit" else 1)
        after = rows(path)
        if "stop" in mode:
            stopped_rows(before, after, primary[1] if head == "stop" else later[1])
            assert read() == (403, {"detail": PROFILE_SUSPENDED})
        else:
            assert differences(before, after) == {("profile", owner)}
            assert after[("profile", owner)][1] == {
                "id": owner,
                "name": changed["name"],
                "display_name": changed["display_name"],
                "generation": 2,
            }
            assert read() == (200, after[("profile", owner)][1])
            assert after[("profile", owner)][0] == before[("profile", owner)][0] + 1
        assert after[("profile", peer)] == before[("profile", peer)]
        assert rows(path) == after
        report.append(
            {
                "case": mode,
                "first": primary[0],
                "second": later[0],
                "directory_calls": calls.invoke.call_count - original_calls,
            }
        )
    assert len(report) == 1
    request.node.user_properties.append(("profile_races314", json.dumps(report[0], ensure_ascii=False)))


@pytest.mark.parametrize("mode", ["stop", "edit", "repeat-edit"])
def test_contact_profile_final_snapshot(client, monkeypatch, tmp_path, request, mode):
    """確認済み連絡先の外部照合後に本人行を読む途中で停止・訂正が確定しても、古い情報を返さない。"""
    import asyncio
    import json
    import sqlite3
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    from packages.backend.src import directory
    from packages.database.src.store import transaction

    owner, peer, admin = "contact364", "namesake364", "admin364"
    route, change_route = "/api/profile", "/api/organization-changes"
    address = "verified364@example.invalid"
    name = {"name": "同名", "display_name": "本人限定の表示", "expected": 0}
    path = tmp_path / "wiki.db"
    with sqlite3.connect(path) as db:
        assert db.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)

    def call(actor, method, url, body=None, *, contact=False):
        return session111(
            actor,
            url,
            method=method,
            body=body,
            username="identity364" if contact else None,
            admin=actor == admin,
        )

    def save(actor, body):
        return call(actor, "PUT", route, body)[:2]

    for actor in (owner, peer, admin):
        assert save(actor, name) == (
            200,
            {"id": actor, "name": name["name"], "display_name": name["display_name"], "generation": 1},
        )
    with transaction(write=True) as db:
        db.put("profile", db.get("profile", owner) | {"private": "合成本人非公開"})

    def rows():
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
            return {
                (kind, key): (version, json.loads(value))
                for kind, key, version, value in db.execute(
                    "SELECT kind,id,version,payload FROM entries ORDER BY kind,id"
                )
            }

    command = {"action": "利用停止", "target": owner}
    status, ticket, _ = call(admin, "POST", change_route + "/preview", command)
    assert status == 200 and ticket["admin_retained"] == admin
    before = rows()
    lookups = []

    def lookup(payload, unavailable):
        assert payload == {"operation": "verified_contact", "username": "identity364", "subject": owner}
        assert unavailable == "確認済みの連絡先を取得できません。"
        lookups.append(payload)
        return {"subject": owner, "contact": address}

    monkeypatch.setattr(directory, "directory_request", lookup)
    count = 2 if mode == "repeat-edit" else 1
    observed, committed = [Event() for _ in range(count)], [Event() for _ in range(count)]
    normal = directory.own_profile
    reads = []

    def pause_after_profile(wiki, command_=None):
        result = normal(wiki, command_)
        if wiki.me == owner and command_ is None:
            reads.append(result)
            number = len(reads) - 1
            if number < count:
                observed[number].set()
                assert committed[number].wait(5)
        return result

    def threaded(fn):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return fn()
        finally:
            loop.close()
            asyncio.set_event_loop(None)

    def read():
        return call(owner, "GET", route + "?contact=true", contact=True)

    def overwrite():
        results = []
        for number in range(count):
            assert observed[number].wait(5)
            try:
                if mode == "stop":
                    results.append(
                        call(admin, "POST", change_route, {"change": command, "receipt": ticket["receipt"]})[:2]
                    )
                else:
                    results.append(
                        save(
                            owner,
                            {"name": "訂正後の氏名", "display_name": "訂正" + str(number), "expected": number + 1},
                        )
                    )
                assert results[-1][0] == 200
            finally:
                committed[number].set()
        return results

    with monkeypatch.context() as patch:
        patch.setattr(directory, "own_profile", pause_after_profile)
        with ThreadPoolExecutor(max_workers=2) as workers:
            first = workers.submit(threaded, read)
            second = workers.submit(threaded, overwrite)
            received = first.result()
            changes = second.result()

    after = rows()
    changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
    assert all(st.is_set() for st in [*observed, *committed])
    assert len(lookups) == 1, "再確認で外部照合を再実行しない"
    if mode == "stop":
        assert received[:2] == (403, {"detail": PROFILE_SUSPENDED}), (
            "[contact-final-stop] 本人行の読み取り中に確定した停止も連絡先返却前に確認"
        )
        event = changes[0][1]
        audit = ("org-audit", event["id"])
        assert changed == {("profile", owner), ("governance", "administrators"), ("policy", "workflow"), audit}
        assert after[audit] == (1, event)
        assert event["id"] == ticket["receipt"] and event["impact"] == ticket
        assert event["actor"] == admin and event["command"]["target"] == owner
        assert after[("profile", owner)][1] == before[("profile", owner)][1] | {"disabled": True, "generation": 2}
        assert read()[:2] == received[:2] and len(lookups) == 1
    else:
        assert changed == {("profile", owner)}
        assert after[("profile", owner)][1] == changes[-1][1] | {"private": "合成本人非公開"}
        assert after[("profile", owner)][0] == before[("profile", owner)][0] + count
        if mode == "edit":
            assert received[:2] == (
                200,
                changes[0][1] | {"contact_status": "確認済み", "verified_contact": address},
            ), "[contact-final-edit] 確認済み連絡先と訂正済み本人行を同じ応答で取得"
            assert received[2]["cache-control"] == "private, no-store"
        else:
            assert received[:2] == (409, {"detail": "一覧の内容が変わりました。再取得してください。"})
            assert address not in repr(received)
    assert after[("profile", peer)] == before[("profile", peer)]
    assert after[("profile", admin)] == before[("profile", admin)]
    assert all(secret not in repr(received) for secret in ("合成本人非公開", "identity364"))
    assert address not in repr(after)
    assert rows() == after
    request.node.user_properties.append(
        (
            "contact_final_snapshot364",
            json.dumps(
                {"case": mode, "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}
            ),
        )
    )
