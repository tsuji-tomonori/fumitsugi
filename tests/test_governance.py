import pytest

from packages.backend.src.api import app, principal
from packages.backend.src.wiki import Problem
from tests.test_publication import doc, group, update


def test_field_visibility(wiki):
    """管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。"""
    field = {"label": "業務分類", "visibility": "所属者", "expected": 0}
    with pytest.raises(Problem):
        wiki.configure("field", "category", field)
    wiki.admin = True
    wiki.configure("field", "category", field)
    with pytest.raises(Problem):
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
    with pytest.raises(Problem):
        group(wiki, "category")
    with pytest.raises(Problem):
        group(wiki, "unknown")


def test_access_route(wiki):
    """閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。"""
    p = group(wiki, members=["editor"], leaders=["owner", "leader"])
    d = update(wiki, doc(wiki, p, request_access=True, access_steps=["project_leader", "person/editor"]))
    wiki.me = "reader"
    assert wiki.listing()[0]["requires_request"]
    assert not list(wiki.evidence_sections())
    with pytest.raises(Problem):
        wiki.read(d["id"], attachment="手順.txt")
    req = wiki.request_access(d["id"])
    assert wiki.request_access(d["id"]) == req
    assert wiki.access_requests()[0]["stages"][1]["status"] == "未到達"
    with pytest.raises(Problem):
        wiki.access_vote(req["id"], 1, True)
    wiki.me = "other"
    assert not wiki.access_requests()
    wiki.me = "leader"
    wiki.access_vote(req["id"], 1, False)
    wiki.me = "reader"
    assert wiki.access_requests()[0]["stages"][0]["actor"] == "leader"
    req = wiki.request_access(d["id"])
    wiki.me = "leader"
    with pytest.raises(Problem):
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


def test_publication_roles_and_history(wiki):
    """編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。"""
    wiki.admin = True
    wiki.configure("policy", "workflow", {"expected": 0, "steps": ["admin"], "access_steps": []})
    department = group(wiki, "部署", leaders=["owner", "manager"])
    project = group(wiki, parent=department["id"], members=["editor"])
    assert wiki.assigned("provider", {"project": project["id"]}, "editor")
    assert not wiki.assigned("person/editor", {}, "other")
    with pytest.raises(Problem):
        wiki.validate_routes({"steps": ["person/missing"]})
    document = update(wiki, doc(wiki, project, steps=["department"]))
    assert wiki.read(document["id"], True)["publication_plan"] == ["管理者", "上位部署のリーダー"]
    wiki.me = "admin"
    first = wiki.vote(document["id"], document["draft"], True)
    wiki.admin = False
    wiki.me = "manager"
    with pytest.raises(Problem, match="承認状態"):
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

    def make(kind):
        return client.post("/api/groups", json={"name": kind, "kind": kind, "leaders": ["owner"]}).json()["id"]

    tag, project = make("category"), make("プロジェクト")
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
    d = client.post("/api/documents", json={"project": project, "request_access": True}).json()
    url = "/api/documents/" + d["id"]
    revision = {
        "expected": d["sequence"],
        "title": "手順",
        "sections": [{"heading": "節", "text": "本文"}],
        "metadata": [tag],
    }
    assert client.post(url + "/revisions", json={**revision, "metadata": [project]}).status_code == 422
    assert client.post(url + "/revisions", json=revision).status_code == 201
    login("reader")
    assert client.get("/api/approval-policy").status_code == 403
    assert not client.get("/api/documents", params={"metadata": tag}).json()
    row = client.post(url + "/access-requests").json()
    with checked_response("pending-access", "/api/access-requests") as response:
        assert response.json()[0]["status"] == "承認待ち"
    login("owner", True)
    assert (
        client.post(
            "/api/access-requests/" + row["id"] + "/votes", json={"expected": 1, "accept": True}
        ).status_code
        == 200
    )
    login("reader")
    assert client.get("/api/documents", params={"metadata": tag}).json()[0]["metadata"] == {tag: "category"}
    login("owner", True)
    assert (
        client.put("/api/metadata/category", json={**field, "expected": 1, "visibility": "所属者"}).status_code
        == 200
    )
    login("reader")
    assert not client.get("/api/documents", params={"metadata": tag}).json()
    assert client.get(url).json()["metadata"] == {}


def test_reassigned_reviewer(wiki):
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
    with pytest.raises(Problem):
        wiki.read(d["id"], True)


def test_inherited_access_policy(wiki):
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
    with pytest.raises(Problem):
        wiki.read(document["id"])


def test_conditional_approval(wiki):
    """所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。"""
    wiki.admin = True
    wiki.configure("field", "title", {"label": "役職", "visibility": "全員", "expected": 0})
    title = group(wiki, "title", members=["director"])
    dept = group(wiki, "部署", members=["staff"], leaders=["owner", "manager"])
    project = group(wiki, access_steps=["admin"])
    route = ["delegate/" + dept["id"]]
    with pytest.raises(Problem):
        wiki.validate_routes({"steps": route})
    with pytest.raises(Problem):
        wiki.validate_routes({"steps": [title["id"]]})
    d = update(wiki, doc(wiki, project, access_steps=route, auto_values=[title["id"]]))
    wiki.admin = False
    wiki.me = "director"
    req = wiki.request_access(d["id"])
    assert req["steps"] == ["admin"]
    wiki.me = "staff"
    assert wiki.request_access(d["id"])["steps"] == ["admin", dept["id"]]
    wiki.me = "other"
    assert wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"]
    wiki.me, wiki.admin = "owner", True
    wiki.access_vote(req["id"], 1, True)
    wiki.group({**title, "members": [], "expected": 1}, title["id"])
    wiki.me, wiki.admin = "director", False
    assert wiki.listing()[0]["requires_request"]
    assert wiki.access_requests()[0]["status"] == "再申請が必要"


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


def test_revoke_document_access(client, checked_http):
    """部署リーダーが既存の閲覧承認を取り消すと、本文・添付・検索へのアクセスが終了し、再度申請できる。"""
    from base64 import b64encode

    fixture_title = "手順"
    fixture_attachment = b"synthetic attachment for ACCESS-014"

    def actor(name):
        app.dependency_overrides[principal] = lambda: (name, False, False)

    actor("owner")
    department = client.post(
        "/api/groups", json={"kind": "部署", "name": "品質部", "leaders": ["owner", "manager"]}
    ).json()
    project = client.post(
        "/api/groups",
        json={"kind": "プロジェクト", "name": "品質", "leaders": ["owner"], "parent": department["id"]},
    ).json()
    doc = client.post("/api/documents", json={"project": project["id"], "access_steps": ["project_leader"]}).json()
    url = "/api/documents/" + doc["id"]
    file_url = url + "/attachments/checklist.txt"
    published = client.post(
        url + "/revisions",
        json={
            "expected": doc["sequence"],
            "title": fixture_title,
            "sections": [{"heading": "復旧", "text": "確認手順"}],
            "attachments": [{"name": "checklist.txt", "data": b64encode(fixture_attachment).decode()}],
        },
    )
    assert published.status_code == 201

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
    assert client.post(access + "/votes", json=payload).status_code == 409
    version = {"expected": granted["generation"]}
    actor("reader")
    checked_http("access-read", url, readable)
    checked_http("access-download", file_url, downloadable)
    actor("outsider")
    assert not client.get("/api/access-requests").json()
    checked_http("access-outsider", access + "/revocation", denied, json=version)
    actor("manager")
    assert client.get("/api/access-requests").json()[0]["can_revoke"]
    assert client.post(access + "/revocation", json={"expected": 1}).status_code == 409
    revoked = checked_http("access-revoke", access + "/revocation", cancelled, json=version).json()
    assert client.post(access + "/revocation", json=version).status_code == 409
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


def test_directory_invitation(client, checked_response, monkeypatch):
    """招待は管理者に限定し、氏名・表示名を持つ結果を同じ利用者IDに安全に再登録できる。"""
    import io
    from unittest.mock import Mock

    import boto3

    actor = ["admin", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    function = Mock()
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: function)
    monkeypatch.setenv("INVITE_FUNCTION", "directory-invite")
    body = {"email": "directory@example.invalid", "name": "招待氏名", "display_name": "表示名"}
    for missing in body:
        assert (
            client.post("/api/invitations", json={k: v for k, v in body.items() if k != missing}).status_code
            == 422
        )
    actor[2] = False
    assert client.post("/api/invitations", json=body).status_code == 403
    function.invoke.assert_not_called()
    actor[2] = True
    invited = {"id": "member", "name": body["name"], "display_name": body["display_name"]}
    for key in ("invite", "repeat-invite"):
        function.invoke.return_value = {"Payload": io.BytesIO(b'{"subject":"member"}')}
        with checked_response(key, "/api/invitations", json=body) as response:
            assert response.json() == invited
    function.invoke.return_value = {"Payload": io.BytesIO(b'{"conflict":true}')}
    assert client.post("/api/invitations", json=body).status_code == 409
    function.invoke.return_value = {"FunctionError": "Unhandled"}
    assert client.post("/api/invitations", json=body).status_code == 503
    group_ = client.post(
        "/api/groups", json={"kind": "部署", "name": "試験部", "leaders": ["admin"], "members": ["member"]}
    ).json()
    url = "/api/groups/" + group_["id"] + "/members"
    with checked_response("invited-member", url) as response:
        assert any(r["name"] == body["name"] for r in response.json())
    actor[:] = ["other", False, False]
    assert client.get(url).status_code == 404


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
    client.admin_create_user.return_value = {"User": {"Attributes": attrs}}
    assert directory.provision(event, None) == {"subject": "123"}
    assert client.admin_create_user.call_args.kwargs["DesiredDeliveryMediums"] == ["EMAIL"]
    client.admin_create_user.side_effect = ClientError(
        {"Error": {"Code": "UsernameExistsException"}}, "AdminCreateUser"
    )
    client.admin_get_user.return_value = {"UserAttributes": attrs}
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


def test_admin_role_change(client):
    """管理権限の剥奪を次の要求で反映し、自己剥奪、古い確認結果と非権限者による再送を拒否する。"""
    from packages.database.src.store import transaction

    with transaction(write=True) as db:
        for key in ("operator", "other"):
            db.put("profile", {"id": key, "name": "利用者", "display_name": key})
    user = ["operator", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)
    route = "/api/organization-changes"
    command = {"action": "付与", "target": "other"}

    def prepare(change):
        return {"change": change, "receipt": client.post(route + "/preview", json=change).json()["receipt"]}

    payload = prepare(command)
    assert client.post(route, json=payload).status_code == 200
    assert client.post(route, json=payload).status_code == 200
    user[:] = ["other", False, False]
    assert client.get("/api/me").json()["admin"]
    stale = prepare({"action": "剥奪", "target": "operator"})
    assert client.post(route + "/preview", json={"action": "剥奪", "target": "other"}).status_code == 422
    user[:] = ["operator", False, True]
    revoked = prepare({"action": "剥奪", "target": "other"})
    assert client.post(route, json=revoked).status_code == 200
    assert client.post(route, json=revoked | {"receipt": "0" * 64}).status_code == 409
    user[:] = ["other", False, True]
    assert not client.get("/api/me").json()["admin"]
    assert client.post(route, json=stale).status_code == 403
    assert client.get("/api/approval-policy").status_code == 403

    user[:] = ["operator", False, True]
    left = client.post("/api/groups", json={"kind": "部署", "name": "第一部", "leaders": ["operator"]}).json()[
        "id"
    ]
    right = client.post("/api/groups", json={"kind": "部署", "name": "第二部", "leaders": ["operator"]}).json()[
        "id"
    ]
    target = client.post(
        "/api/groups", json={"kind": "プロジェクト", "name": "移管対象", "leaders": ["operator"]}
    ).json()["id"]
    from concurrent.futures import ThreadPoolExecutor

    candidates = [prepare({"action": "移管", "target": target, "parent": key}) for key in (left, right)]
    with ThreadPoolExecutor(max_workers=2) as workers:
        responses = list(workers.map(lambda body: client.post(route, json=body), candidates))
    assert sorted(r.status_code for r in responses) == [200, 409]
    with transaction() as db:
        assert len([e for e in db.rows("org-audit") if e["command"]["target"] == target]) == 1


def test_notification_organizations(client):
    """公開通知には閲覧者が参照できる部署・プロジェクト名だけを表示する。"""
    from packages.database.src.store import transaction

    user = ["operator", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)
    root = client.post("/api/groups", json={"kind": "部署", "name": "公開部署", "leaders": ["operator"]}).json()
    project = client.post(
        "/api/groups",
        json={"kind": "プロジェクト", "name": "所属者だけの名称", "parent": root["id"], "leaders": ["operator"]},
    ).json()
    document = client.post("/api/documents", json={"project": project["id"]}).json()
    revision = client.post(
        "/api/documents/" + document["id"] + "/revisions",
        json={
            "expected": document["sequence"],
            "title": "全員向けのお知らせ",
            "sections": [{"heading": "案内", "text": "本文"}],
        },
    ).json()
    with transaction(write=True) as db:
        db.put("notice", {"id": revision["published"], "document": document["id"]})
    assert client.get("/api/notices").json()[0]["organizations"] == ["公開部署", "所属者だけの名称"]
    user[:] = ["outside", False, False]
    notice = client.get("/api/notices").json()[0]
    assert notice["organizations"] == ["公開部署"] and "所属者だけの名称" not in str(notice)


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


def test_activity_inquiry_access(client, checked_response, checked_http):
    """本人の履歴・所属監査・運営受付を分け、失効後の詳細と問い合わせを拒否し本文とトークンを保存しない。"""
    from uuid import UUID, uuid4

    from packages.database.src.store import transaction

    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    team = client.post(
        "/api/groups",
        json={
            "kind": "プロジェクト",
            "name": "機密の部署",
            "leaders": ["owner"],
            "members": ["reader", "auditor"],
        },
    ).json()
    doc = client.post("/api/documents", json={"project": team["id"]}).json()
    path = "/api/documents/" + doc["id"]
    client.post(
        path + "/revisions",
        json={
            "expected": doc["sequence"],
            "title": "秘密の件名",
            "sections": [{"heading": "個人情報", "text": "非公開の本文"}],
        },
    ).raise_for_status()
    actor[:] = ["reader", False, False]
    client.get(path).raise_for_status()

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
    assert client.get("/api/activity?scope=organization").status_code == 403
    assert client.post(detail + "/inquiries", json={"body": "Bearer private-token"}).status_code == 422
    with checked_response("submit-inquiry", detail + "/inquiries") as submitted:
        record = submitted.json()
        seen = record["trace"], record["reporter"], record["status"]
        assert seen == (trace, "reader", "受付")
    with checked_response("repeat-inquiry", detail + "/inquiries") as response:
        assert response.json() == submitted.json()
    assert client.get("/api/inquiries").status_code == 403
    actor[:] = ["other", True, True]
    assert client.get(detail).status_code == 404 and client.get(detail + "?scope=organization").status_code == 404
    assert client.post(detail + "/inquiries?scope=organization").status_code == 404
    assert client.get(path + "/audit").status_code == 403
    actor[:] = ["auditor", True, False]
    assert client.get(detail + "?scope=organization").json() == [event]
    actor[:] = ["owner", False, True]
    roster = {
        "kind": "プロジェクト",
        "name": "機密の部署",
        "leaders": ["owner"],
        "members": ["reader"],
        "expected": team["generation"],
    }
    client.put("/api/groups/" + team["id"], json=roster).raise_for_status()
    actor[:] = ["auditor", True, False]
    assert client.get(detail + "?scope=organization").status_code == 404
    assert client.post(detail + "/inquiries?scope=organization").status_code == 404
    assert client.get("/api/activity/" + str(uuid4())).status_code == 404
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
    assert not any(
        value in str(saved) + str(event) for value in ("秘密の件名", "非公開の本文", "private-token", "機密の部署")
    )


def test_answer_handoff_requires_owner(client):
    """根拠不足の問い合わせは明示操作時だけ生成され、質問・本文や他人の受付番号を引き継がない。"""
    from packages.database.src.store import transaction

    actor = ["reader", False, False]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    result = client.post("/api/answers", json={"query": "合成の非公開語句"}).json()
    assert result["status"] == "根拠不足" and result["citations"] == []
    trace = result["request_id"]
    with transaction() as db:
        assert db.rows("inquiry") == []
        assert db.rows("answer-receipt") == []
    path = f"/api/activity/{trace}/inquiries?scope=self"
    headers = {"X-Fumitsugi-Answer": result["inquiry_proof"]}
    actor[0] = "other"
    assert client.post(path, headers=headers).status_code == 404
    actor[0] = "reader"
    assert client.post(path, headers=headers, json={"question": "送信しない"}).status_code == 422
    inquiry = client.post(path, headers=headers).json()
    assert inquiry == client.post(path, headers=headers).json()
    assert inquiry.keys() == {"id", "reporter", "trace", "time", "status"}


def test_inquiry_thread(client, checked_response):
    """問い合わせの担当交代後は旧担当の回答を拒み、回答の再送・完了の重複でも履歴と通知を増やさない。"""
    from packages.database.src.store import transaction

    actor = ["reporter", False, False]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    answer = client.post("/api/answers", json={"query": "個人の質問"}).json()
    submit = "/api/activity/" + answer["request_id"] + "/inquiries"
    receipt = client.post(submit, headers={"X-Fumitsugi-Answer": answer["inquiry_proof"]}).json()
    path = "/api/inquiry-threads"

    def send(action, generation, **options):
        return client.post(path + "/" + receipt["id"], json=dict(action=action, expected=generation, **options))

    actor[0] = "other"
    with checked_response("unrelated-inquiries", path) as response:
        assert response.json() == []
    assert send("引受", 0).status_code == 404
    actor[:] = ["one", False, True]
    thread = path + "/" + receipt["id"]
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
    assert send("回答", 1, answer="旧回答").status_code == 409
    assert send("回答", 2, answer="旧回答").status_code == 403
    actor[0] = "two"
    reply = dict(action="回答", expected=2, answer="処理しました")
    with checked_response("answer-inquiry", thread, json=reply) as response:
        row = response.json()
        seen = row["status"], row["generation"], row["answer"]
        assert seen == ("回答済み", 3, reply["answer"])
    assert send("回答", 2, answer="処理しました").status_code == 409
    actor[0] = "one"
    assert client.get(path).json()[0]["answer"] is None
    assert "処理しました" not in client.get("/api/inquiries").text
    actor[:] = ["reporter", False, False]
    assert client.get(path).json()[0]["answer"] == "処理しました"
    with checked_response("close-inquiry", thread, json=dict(action="確認", expected=3)) as response:
        row = response.json()
        assert (row["status"], row["generation"]) == ("完了", 4)
    assert send("確認", 3).status_code == 409
    with transaction() as db:
        assert len(db.rows("inquiry-notice")) == 1
        assert len(db.rows("inquiry-audit")) == 5
        assert "個人の質問" not in str(db.rows("inquiry"))


def test_access_withdrawal(client, checked_response):
    """閲覧申請の取下げと差戻しの後に本人だけが理由を読め、前回の決裁を次の申請に使えない。"""
    from packages.database.src.store import transaction
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, _, key, generation = setup_lifecycle(client, checked_response, "pending", login)
    route = "/api/access-requests/" + key
    submit = path + "/access-requests"
    assert client.post(submit).json()["generation"] == generation
    login("approver")
    assert client.post(route + "/withdrawal", json={"expected": generation}).status_code == 403
    applicant = "reader"
    login(applicant)
    with checked_response("withdraw-access", route + "/withdrawal", json={"expected": generation}) as response:
        body = response.json()
        seen = body["id"], body["author"], body["status"], body["generation"]
        assert seen == (key, applicant, "取下げ", generation + 1)
    assert client.post(route + "/withdrawal", json={"expected": generation}).status_code == 409
    next_request = client.post(submit).json()
    login("approver")
    assert client.post(route + "/votes", json={"expected": generation, "accept": True}).status_code == 409
    assert (
        client.post(
            route + "/votes",
            json={"expected": next_request["generation"], "accept": False, "reason": "所属を再確認"},
        ).status_code
        == 200
    )
    assert "所属を再確認" not in client.get("/api/access-requests").text
    login("reader")
    assert client.get("/api/access-requests").json()[0]["decision"]["reason"] == "所属を再確認"
    assert client.post(submit).json()["votes"] == []
    with transaction() as db:
        assert {r["status"] for r in db.rows("access-history")} == {"差戻し", "取下げ"}


def test_publication_withdrawal(client, checked_response):
    """本人の公開取下げ後は古い承認を拒否し、差戻し理由を本人の作業画面だけに表示する。"""
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, vote, _, _ = setup_lifecycle(client, checked_response, "draft", login)
    withdraw = path + "/withdrawal"
    version = {"expected": vote["expected"]}
    login("approver")
    assert client.post(withdraw, json=version).status_code == 403
    login("owner")
    with checked_response("withdraw-publication", withdraw, json=version) as response:
        record = response.json()
        seen = record["draft"], record["published"], record["sequence"]
        assert seen == (None, None, version["expected"] + 1)
    assert client.post(withdraw, json=version).status_code == 409
    new = client.post(
        path + "/revisions",
        json={
            "expected": record["sequence"],
            "title": "再提出",
            "sections": [{"heading": "案内", "text": "確認"}],
        },
    ).json()
    assert new["draft"] != vote["revision"]
    login("approver")
    assert client.post(path + "/votes", json=vote).status_code == 409
    reject = dict(expected=new["sequence"], revision=new["draft"], accept=False, reason="確認待ち")
    assert client.post(path + "/votes", json=reject).status_code == 200
    assert "確認待ち" not in client.get(path + "?workspace=true").text
    login("owner")
    assert client.get(path + "?workspace=true").json()["decision"]["reason"] == "確認待ち"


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

    path, _, grant, generation = setup_lifecycle(client, checked_response, "granted", login)
    login("reader")
    version = client.get(path).json()
    url = "/api/shelf/" + version["document"]

    def change(action, revision=version["id"]):
        return client.put(url, json=dict(action=action, revision=revision))

    def entries(kind):
        return client.get("/api/shelf", params={"kind": kind}).json()

    assert change("追加", "stale").status_code == 409
    with checked_response("add-favorite", url, json={"action": "追加", "revision": version["id"]}) as response:
        assert response.json()["favorite"] is True
    assert len(entries("最近")) == 1
    with checked_response("favorites", "/api/shelf", params={"kind": "お気に入り"}) as response:
        assert len(response.json()) == 1
    assert change("履歴から削除").json()["favorite"]
    assert not entries("最近") and len(entries("お気に入り")) == 1
    client.get(path).raise_for_status()
    assert not change("解除").json()["favorite"] and len(entries("最近")) == 1
    change("追加").raise_for_status()
    login("approver")
    assert not entries("お気に入り")
    client.post("/api/access-requests/" + grant + "/revocation", json={"expected": generation}).raise_for_status()
    login("reader")
    assert entries("最近") == entries("お気に入り") == []
    assert change("追加").status_code == 404
    with transaction() as db:
        assert len([r for r in db.rows("audit") if r["kind"] == "閲覧" and r["actor"] == "reader"]) == 2


def test_personal_notices(client, checked_response):
    """管理者の送信前確認と所属を照合し、再送・二人の既読・所属変更・未対応の承認を独立に管理する。"""
    from tests.test_model_authorization import setup_lifecycle

    def login(subject, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, False, admin)

    def feed():
        return client.get("/api/messages").json()

    def mark(row):
        return client.put("/api/messages/" + row["id"] + "/read")

    login("owner", True)
    group = dict(kind="部署", leaders=["owner"], members=["one", "two"], name="編集部")
    key = client.post("/api/groups", json=group).json()["id"]
    body = dict(target=key, title="部署宛の連絡", nonce="n1")

    def send(**options):
        return client.post("/api/bulletins", json=body | options)

    with checked_response("preview-bulletin", "/api/bulletins", json=body) as response:
        preview = response.json()
        assert preview["count"] == 3 and preview["sent"] is False
    with checked_response("before-send", "/api/messages") as response:
        assert response.json()["items"] == []
    assert send(receipt="old").status_code == 409
    for action in ("send-bulletin", "repeat-bulletin"):
        delivery = body | {"receipt": preview["receipt"]}
        with checked_response(action, "/api/bulletins", json=delivery) as response:
            result = response.json()
            assert result["sent"] is True and result["count"] == 3 and result["receipt"] == preview["receipt"]
    login("one")
    assert send().status_code == 403
    [first] = feed()["items"]
    for operation in ("mark-read", "mark-read-again"):
        with checked_response(operation, "/api/messages/" + first["id"] + "/read") as response:
            result = response.json()
            [row] = result["items"]
            assert (row["id"], row["read"], result["unread"]) == (first["id"], True, 0)
    login("two")
    assert feed()["unread"] == 1 and mark(first).status_code == 404
    login("owner", True)
    assert client.put("/api/groups/" + key, json=group | dict(expected=1, members=["one"])).status_code == 200
    assert send(receipt=preview["receipt"]).status_code == 409
    login("two")
    assert feed() == dict(items=[], unread=0, pending=0)
    setup_lifecycle(client, checked_response, "draft", login)
    login("approver")
    task = next(row for row in feed()["items"] if row["kind"] == "公開承認依頼")
    assert mark(task).json()["pending"] == 1 and feed()["unread"] == 0


def test_usage_and_audit_export(client, checked_response):
    """利用者と公開状態で集計範囲を絞り、所属監査の出力を要求IDと期間で限定する。"""
    from packages.database.src.store import transaction
    from tests.test_model_authorization import setup_lifecycle

    def login(subject, audit=False):
        app.dependency_overrides[principal] = lambda: (subject, audit, False)

    path, _, key, generation = setup_lifecycle(client, checked_response, "granted", login)
    login("reader")
    assert client.get(path, params={"source": "検索"}).status_code == 200
    assert client.get(path).status_code == 200
    assert client.post("/api/answers", json={"query": "復旧"}).json()["citations"]
    url = "/api/audit-export"
    assert client.post(url).status_code == 403
    with checked_response("hidden-usage", "/api/usage") as response:
        assert response.json() == []
    login("owner", True)

    def usage():
        return client.get("/api/usage").json()

    [summary] = usage()
    assert usage() == [summary] and summary["audience"] == 3 and summary["readers"] == 1
    assert (summary["views"], summary["arrivals"], summary["citations"]) == (2, 1, 1)
    assert client.get("/api/usage?start=2100-01-01").json()[0]["views"] == 0
    output = client.post(url, params={"operation": "閲覧", "document": summary["document"]}).json()
    assert len(output) == 2 and "復旧手順" not in str(output)
    assert len({r["id"] for r in output}) == 2
    assert client.post(url, params={"trace": output[0]["trace"]}).json() == [output[0]]
    with checked_response("future-audit", url, params={"start": "2100-01-01"}) as response:
        assert response.json() == []
    assert client.post(url + "?start=2026-02-02&end=2026-01-01").status_code == 422
    login("stranger", True)
    with checked_response("outside-audit", url) as response:
        assert response.json() == []
    with transaction() as db:
        assert len(db.rows("audit-export")) == 4
    login("owner", True)
    assert (
        client.post("/api/access-requests/" + key + "/revocation", json={"expected": generation}).status_code
        == 200
    )
    assert usage()[0]["readers"] == 0

    # 集計から外す対象と、監査のために保持する履歴を区別する。
    published = client.get(path, params={"workspace": True}).raise_for_status().json()
    project = published["settings"]["project"]
    draft = client.post("/api/documents", json={"project": project, "steps": ["project_leader"]})
    assert draft.status_code == 201
    draft = draft.json()
    candidate = (
        client.post(
            f"/api/documents/{draft['id']}/revisions",
            json={
                "expected": draft["sequence"],
                "title": "集計に表示しない未公開資料",
                "sections": [{"heading": "手順", "text": "承認前に公開情報として集計しない。"}],
            },
        )
        .raise_for_status()
        .json()
    )
    assert candidate["draft"] and not candidate["published"]
    assert [row["document"] for row in usage()] == [summary["document"]], "[usage-no-unpublished]"
    current = next(
        r
        for r in client.get("/api/documents?workspace=true").raise_for_status().json()
        if r["id"] == summary["document"]
    )
    paused = (
        client.post(path + "/publication", json={"action": "掲載停止", "expected": current["sequence"]})
        .raise_for_status()
        .json()
    )
    assert usage() == [], "[usage-no-paused] 掲載停止中の文書を集計候補に残さない"
    assert [
        entry["trace"]
        for entry in client.post(
            url,
            params={
                "operation": "閲覧",
                "document": summary["document"],
            },
        )
        .raise_for_status()
        .json()
    ] == [row["trace"] for row in output]
    client.post(
        path + "/publication", json={"action": "再公開", "expected": paused["sequence"]}
    ).raise_for_status()
    restored = usage()
    assert [row["document"] for row in restored] == [summary["document"]]
    assert (restored[0]["readers"], restored[0]["views"], restored[0]["arrivals"], restored[0]["citations"]) == (
        0,
        0,
        0,
        0,
    ), "[usage-republished-stays-revoked] 再公開で失効した閲覧実績を対象に戻さない"


def test_usage_after_membership_move(client):
    """兼務は一人として集計し、異動で閲覧権がなくなった後も所属監査の履歴は保持する。"""

    def login(subject, *, audit=False, admin=False):
        app.dependency_overrides[principal] = lambda: (subject, audit, admin)

    def new_group(name, members, kind="部署"):
        body = {"name": name, "kind": kind, "leaders": ["writer"], "members": members}
        saved = client.post("/api/groups", json=body).raise_for_status().json()
        return "/api/groups/" + saved["id"], body

    def members(group, subjects):
        path, body = group
        return client.put(path, json={**body, "members": subjects, "expected": 1}).raise_for_status()

    login("operations", admin=True)
    team = new_group("文書の管理", ["auditor"], "プロジェクト")
    first = new_group("第一担当", ["auditor", "reader"])
    second = new_group("兼務先", ["reader"])
    destination = new_group("異動先", [])
    login("writer")
    doc = (
        client.post(
            "/api/documents",
            json={"project": team[0].split("/")[-1], "viewers": [g[0].split("/")[-1] for g in (first, second)]},
        )
        .raise_for_status()
        .json()
    )
    path = "/api/documents/" + doc["id"]
    revision = (
        client.post(
            path + "/revisions",
            json={
                "expected": doc["sequence"],
                "title": "工数の照合手順",
                "sections": [{"heading": "照合", "text": "工数照合番号は台帳に記載します。"}],
            },
        )
        .raise_for_status()
        .json()
    )
    assert revision["published"] and not revision["draft"]
    login("reader")
    assert client.get(path, params={"source": "検索"}).status_code == 200
    assert client.get(path).status_code == 200
    answer = client.post("/api/answers", json={"query": "工数照合番号"}).raise_for_status().json()
    assert [row["document"] for row in answer["citations"]] == [doc["id"]]
    assert client.get("/api/usage").json() == []

    def usage():
        return (
            client.get("/api/usage", params={"start": "2000-01-01", "end": "2099-12-31"}).raise_for_status().json()
        )

    login("auditor", audit=True)
    before = usage()
    assert before == [
        {
            "document": doc["id"],
            "title": "工数の照合手順",
            "audience": 3,
            "readers": 1,
            "views": 2,
            "arrivals": 1,
            "citations": 1,
        }
    ]
    audit = client.get(path + "/audit").raise_for_status().json()
    assert sum(row["kind"] == "閲覧" and row["actor"] == "reader" for row in audit) == 2
    assert sum(row["kind"] == "回答参照" and row["actor"] == "reader" for row in audit) == 1

    login("operations", admin=True)
    members(first, ["auditor"])
    login("auditor", audit=True)
    assert usage() == before

    login("operations", admin=True)
    members(second, [])
    members(destination, ["reader"])
    login("reader", audit=True)
    assert client.get(path).status_code == 404
    assert client.get(path + "/audit").status_code == 403
    assert usage() == []
    login("auditor", audit=True)
    assert usage() == [before[0] | dict(audience=2, readers=0, views=0, arrivals=0, citations=0)], (
        "[usage-current-membership] 異動後は対象外の閲覧・検索・引用を表示しない"
    )
    assert client.get(path + "/audit").json() == audit


def test_profile_suspension(client, checked_response):
    """本人情報の同時更新と権限の混入を防ぎ、利用停止後は既存セッション・同名者・古い確認票を区別する。"""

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
        assert client.put(path, json=body | dict(admin=True)).status_code == 422
        with checked_response("update-" + key, path, json=body) as response:
            saved = response.json()
            assert (saved["generation"], saved["display_name"]) == (1, body["display_name"])
        assert client.put(path, json=body).status_code == 409
        assert client.post(route + "/preview", json=change).status_code == 403
    login("person", True)
    assert client.post(route + "/preview", json=change).status_code == 422
    team = client.post("/api/groups", json=dict(kind="プロジェクト", leaders=["person"], name="引継ぎ対象")).json()
    login("admin", True)

    def prepare():
        return client.post(route + "/preview", json=change).json()

    with checked_response("sole-project", route + "/preview", json=change) as response:
        preview = response.json()
        assert preview["sole"] == [team["id"]]
    login("person")
    assert client.put(path, json=body | dict(expected=1, display_name="変更")).status_code == 200
    login("admin", True)

    def commit(data):
        return client.post(route, json=dict(change=change, receipt=data["receipt"]))

    assert commit(preview).status_code == 409
    ticket = prepare()
    stopped = commit(ticket)
    assert stopped.status_code == 200 and stopped.json() == commit(ticket).json()
    login("person", True)
    assert client.get("/api/me").status_code == 403
    assert client.get(path).status_code == 403
    login("second")
    assert client.get(path).json()["display_name"] == "編集"
    assert not client.get("/api/me").json()["admin"]


def test_reader_current_publication(checked_response, monkeypatch):
    """読者には現行版の公開日を日本時間で示し、記録のない日付や旧版を推測せず、編集・審査用の改訂理由を渡さない。"""
    from packages.backend.src.schemas import PublicationControl
    from packages.backend.src.wiki import Wiki
    from packages.database.src.store import Objects, transaction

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

    path, submission, _, _ = setup_lifecycle(client, checked_response, "granted", login)
    process(submission["revision"])
    login("owner")
    settings = client.get(path + "?workspace=true").json()["settings"]
    sequence = settings["sequence"]
    draft = path + "/personal-draft"
    history = path + "/versions"
    content = dict(expected=sequence, generation=0, title="非公開案", text="作成中の文書")
    with checked_response("save-own-draft", draft, json=content) as response:
        saved = response.json()
        assert (saved["generation"], saved["title"], saved["text"]) == (1, content["title"], content["text"])
    assert client.put(draft, json=content).status_code == 409
    with checked_response("own-draft", draft) as response:
        assert response.json()["draft"]["title"] == content["title"]
    assert "非公開案" not in client.get(history).text
    login("approver")
    assert client.get(draft).json()["draft"] is None
    login("reader")
    assert client.get(draft).status_code == 403 and client.get(history).status_code == 403
    assert client.get("/api/notices").json()
    assert client.get(path).json()["title"] == "運用手順"

    def control(key, action, expected, paused, closed):
        login("owner")
        change = {"action": action, "expected": expected}
        with checked_response(key, path + "/publication", json=change) as response:
            row = response.json()
            seen = row["sequence"], row["published"], row["paused"], row.get("closed", False)
            assert seen == (expected + 1, submission["revision"], paused, closed)
        return row

    stopped = control("pause-publication", "掲載停止", sequence, True, False)
    assert client.post(path + "/publication", json=dict(action="掲載停止", expected=sequence)).status_code == 409
    with checked_response("paused-versions", history) as response:
        assert response.json()[0]["current"] is False
    login("reader")
    assert client.get(path).status_code == client.get(path + "/attachments/manual.txt").status_code == 404
    assert client.get("/api/documents").json() == client.get("/api/notices").json() == []
    assert client.post("/api/answers", json={"query": "復旧"}).json()["citations"] == []
    resumed = control("resume-publication", "再公開", stopped["sequence"], False, False)
    assert client.get(history).json()[0]["current"]
    closed = control("close-intake", "受付停止", resumed["sequence"], False, True)
    login("reader")
    assert client.get(path).status_code == 404
    assert client.post(path + "/access-requests").status_code == 409
    control("open-intake", "受付再開", closed["sequence"], False, False)
    login("reader")
    assert client.post(path + "/access-requests").json()["status"] == "承認待ち"


def test_personal_draft_attachments(client, checked_response):
    """添付を含む個人下書きは本人が再取得でき、公開・他人の下書きからは参照できない。"""
    from tests.test_model_authorization import setup_lifecycle

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    path, _, _, _ = setup_lifecycle(client, checked_response, "granted", login)
    login("owner")
    expected = client.get(path + "?workspace=true").json()["settings"]["sequence"]
    draft = path + "/personal-draft"
    attach = {"name": "旅費精算書.xlsx", "data": "YWJj"}
    record = dict(expected=expected, generation=0, title="非公開案", text="精算票を確認。")
    assert client.put(draft, json=record | {"attachments": [attach, attach]}).status_code == 422
    assert client.put(draft, json=record | {"attachments": [attach | {"data": "!"}]}).status_code == 422
    assert client.put(draft, json=record | {"attachments": [attach]}).json()["attachments"] == [attach]
    assert client.get(draft).json()["draft"]["attachments"] == [attach]
    assertion = dict(title="誤った経路", sections=[{"heading": "精算", "text": "公開しない"}], expected=expected)
    assert (
        client.post(path + "/revisions", json=assertion | {"expected_route": ["person/other"]}).status_code == 409
    )
    assert client.put(draft, json=record | {"attachments": []}).status_code == 409
    assert client.put(draft, json=record | {"generation": 1}).json()["attachments"] == [attach]
    login("approver")
    assert client.get(draft).json()["draft"] is None
    login("reader")
    assert client.get(draft).status_code == 403
    assert "旅費精算書" not in client.get(path).text
    login("owner")
    assert client.put(draft, json=record | {"generation": 2, "attachments": []}).json()["attachments"] == []
    assert not client.get(draft).json()["draft"]["attachments"]
