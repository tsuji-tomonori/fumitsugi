from pathlib import Path

from packages.backend.src.api import app, principal
from packages.database.src.store import transaction


def test_approval_preview(client, checked_response, monkeypatch, tmp_path):
    """文書管理者は未保存の条件で次回の公開・閲覧経路を試行し、旧申請と全保存行を変えずに確認できる。"""

    def login(actor, admin=False):
        app.dependency_overrides[principal] = lambda: (actor, False, admin)

    def post(path, payload):
        response = client.post(path, json=payload)
        assert response.status_code == 201
        return response.json()

    def snapshot():
        with transaction() as db:
            rows = list(db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id"))
        return rows, {p.name: p.read_bytes() for p in Path(tmp_path / "objects").iterdir()}

    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    login("owner", True)
    department = post(
        "/api/groups",
        {"kind": "部署", "name": "部", "leaders": ["owner", "reviewer"], "members": ["reader"]},
    )["id"]
    project = post(
        "/api/groups",
        {"kind": "プロジェクト", "name": "事業", "leaders": ["owner", "reviewer"], "members": ["editor"]},
    )["id"]
    other = post(
        "/api/groups",
        {"kind": "部署", "name": "別の部", "leaders": ["owner"], "members": ["outsider"]},
    )["id"]
    assert department != other
    restricted_group = post(
        "/api/groups",
        {"kind": "部署", "name": "別の担当", "leaders": ["reviewer"]},
    )["id"]
    assert client.put("/api/approval-policy", json={"access_steps": ["admin"]}).status_code == 200
    settings = {
        "project": project,
        "request_access": True,
        "access_steps": ["delegate/" + department],
    }
    doc = post("/api/documents", settings)
    url = "/api/documents/" + doc["id"]
    revision = {"title": "文書", "sections": [{"heading": "節", "text": "旧版の本文"}]}
    published = post(url + "/revisions", {**revision, "expected": doc["sequence"]})
    assert published["published"] and published["draft"] is None
    response = client.put(
        url + "/settings",
        json={**settings, "expected": published["sequence"], "steps": ["person/reviewer"]},
    )
    assert response.status_code == 200
    submitted = post(url + "/revisions", {**revision, "title": "新版", "expected": response.json()["sequence"]})
    assert submitted["draft"] != submitted["published"] == published["published"]
    login("reader")
    request = post(url + "/access-requests", {})
    assert request["steps"] == ["admin", department] and request["status"] == "承認待ち"

    candidate = {
        **settings,
        "expected": submitted["sequence"],
        "steps": ["admin", "project_leader"],
        "auto_values": [department],
    }
    trial = {"applicant": "reader", "settings": candidate}
    before = snapshot()
    login("owner", True)
    saved = {
        "publication": ["person/reviewer"],
        "access": ["admin", department],
        "audience": True,
        "editor": False,
        "requires_access": True,
    }
    expected = {
        "document": doc["id"],
        "applicant": "reader",
        "sequence": submitted["sequence"],
        "saved": saved,
        "candidate": {**saved, "publication": ["admin", "project_leader"], "access": ["admin"]},
        "pending_publication": None,
        "pending_access": {"steps": ["admin", department], "status": "承認待ち"},
    }
    with checked_response("reader-route-preview", url + "/approval-preview", json=trial) as response:
        assert response.json() == expected
    owner = client.post(url + "/approval-preview", json={**trial, "applicant": "owner"})
    assert owner.status_code == 200
    assert owner.json()["pending_publication"] == {"steps": ["person/reviewer"], "status": "承認待ち"}
    assert owner.json()["candidate"]["publication"] == ["admin", "project_leader"]
    assert owner.json()["saved"]["editor"] is True

    outside = client.post(url + "/approval-preview", json={**trial, "applicant": "outsider"})
    assert outside.status_code == 200
    assert outside.json()["candidate"]["access"] == ["admin", "project_leader"]
    assert outside.json()["pending_access"] is None

    restricted = client.post(
        url + "/approval-preview", json={**trial, "settings": {**candidate, "viewers": [other]}}
    )
    assert restricted.status_code == 200
    assert restricted.json()["saved"]["audience"] and restricted.json()["candidate"]["audience"] is False
    manager_excluded = client.post(
        url + "/approval-preview", json={**trial, "settings": {**candidate, "viewers": [restricted_group]}}
    )
    assert manager_excluded.status_code == 403
    assert client.post(url + "/approval-preview", json={**trial, "applicant": "unknown"}).status_code == 422

    stale = client.post(
        url + "/approval-preview", json={**trial, "settings": {**candidate, "expected": doc["sequence"]}}
    )
    assert stale.status_code == 409
    missing = client.post(
        url + "/approval-preview", json={**trial, "settings": {**candidate, "steps": ["person/unknown"]}}
    )
    assert missing.status_code == 422
    login("owner")
    assert client.post(url + "/approval-preview", json=trial).status_code == 403
    assert client.post(url + "/approval-preview", json={**trial, "applicant": "owner"}).status_code == 200
    login("editor")
    assert client.post(url + "/approval-preview", json={**trial, "applicant": "editor"}).status_code == 403
    login("reader")
    assert client.post(url + "/approval-preview", json=trial).status_code == 403

    assert snapshot() == before, "[approval-preview-no-write] 試行は物理行と版を変えない"

    # 明示的に保存を確定した場合だけ次回の経路が更新される。
    login("owner", True)
    changed = client.put(url + "/settings", json=candidate)
    assert changed.status_code == 200
    new_sequence = changed.json()["sequence"]
    assert new_sequence == submitted["sequence"] + 1
    next_trial = {"settings": {**candidate, "expected": new_sequence}, "applicant": "reader"}
    old_access = client.post(url + "/approval-preview", json=next_trial).json()
    assert old_access["saved"]["access"] == ["admin"]
    assert old_access["pending_access"] == {"steps": ["admin", department], "status": "再申請が必要"}
    old_publication = client.post(url + "/approval-preview", json={**next_trial, "applicant": "owner"}).json()
    assert old_publication["saved"]["publication"] == ["admin", "project_leader"]
    assert old_publication["pending_publication"] == {"steps": ["person/reviewer"], "status": "再申請が必要"}
    with transaction() as db:
        original_pending = db.get("access", request["id"])
        original_revision = db.get("rev", submitted["draft"])
        assert original_pending["steps"] == ["admin", department] and original_pending["votes"] == []
        assert original_revision["steps"] == ["person/reviewer"] and original_revision["votes"] == []
        assert db.get("doc", doc["id"])["published"] == published["published"]
