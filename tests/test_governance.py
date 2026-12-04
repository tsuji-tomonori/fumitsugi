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


def test_governance_http(client):
    """文書に付けた属性で公開一覧を絞り込み、非公開にした属性は一覧・本文・絞り込みから消える。"""

    def login(name, admin=False):
        app.dependency_overrides[principal] = lambda: (name, False, admin)

    login("owner", True)
    field = {"label": "分類", "visibility": "全員"}
    assert client.put("/api/metadata/category", json=field).status_code == 200
    assert len(client.get("/api/metadata").json()) == 3

    def make(kind):
        return client.post("/api/groups", json={"name": kind, "kind": kind, "leaders": ["owner"]}).json()["id"]

    tag, project = make("category"), make("プロジェクト")
    assert client.get("/api/approval-policy").json()["generation"] == 0
    assert client.put("/api/approval-policy", json={"access_steps": ["admin"]}).status_code == 200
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
    assert client.get("/api/access-requests").json()[0]["status"] == "承認待ち"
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


def test_revoke_document_access(client):
    """部署リーダーが既存の閲覧承認を取り消すと、読者の本文と検索へのアクセスが終了し、再度申請できる。"""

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
    assert (
        client.post(
            url + "/revisions",
            json={
                "expected": doc["sequence"],
                "title": "手順",
                "sections": [{"heading": "復旧", "text": "確認手順"}],
            },
        ).status_code
        == 201
    )
    actor("reader")
    row = client.post(url + "/access-requests").json()
    access = "/api/access-requests/" + row["id"]
    actor("owner")
    granted = client.post(access + "/votes", json={"accept": True, "expected": row["generation"]}).json()
    assert client.post(access + "/votes", json={"accept": True, "expected": row["generation"]}).status_code == 409
    version = {"expected": granted["generation"]}
    actor("reader")
    assert client.get(url).status_code == 200
    actor("outsider")
    assert not client.get("/api/access-requests").json()
    assert client.post(access + "/revocation", json=version).status_code == 403
    actor("manager")
    assert client.get("/api/access-requests").json()[0]["can_revoke"]
    assert client.post(access + "/revocation", json={"expected": 1}).status_code == 409
    assert client.post(access + "/revocation", json=version).json()["status"] == "取消済み"
    assert client.post(access + "/revocation", json=version).status_code == 409
    actor("reader")
    assert client.get(url).status_code in (403, 404)
    assert not client.post("/api/search", json={"query": "手順"}).json()
    assert client.post(url + "/access-requests").json()["status"] == "承認待ち"
