import base64

from packages.backend.src.api import app, handler, principal
from packages.backend.src.worker import consume, process


def test_portal_journey(client):
    """通常のHTTP入口から公開・検索・回答・監査・通知を一巡する。"""
    assert client.get("/api/me").status_code == 401
    app.dependency_overrides[principal] = lambda: ("staff", True)
    assert client.get("/api/me").json()["auditor"]
    g = client.post("/api/groups", json={"name": "開発", "kind": "プロジェクト", "leaders": ["staff"]}).json()
    assert client.get("/api/groups").json()[0]["id"] == g["id"]
    d = client.post("/api/documents", json={"project": g["id"]}).json()
    path = "/api/documents/" + d["id"]
    assert client.get(path).status_code == 404
    data = {
        "title": "復旧",
        "expected": d["sequence"],
        "sections": [{"heading": "手順", "text": "復旧を実施。"}],
        "attachments": [{"name": "資料.txt", "data": base64.b64encode(b"sample").decode()}],
    }
    rev = client.post(path + "/revisions", json=data).json()
    assert client.post(path + "/revisions", json=data).status_code == 409
    assert client.get("/api/documents").json()[0]["id"] == d["id"]
    assert client.get(path).json()["title"] == "復旧"
    assert client.get(path + "/attachments/資料.txt").content == b"sample"
    assert client.get(path + "/attachments/不存在").status_code == 404
    assert client.post("/api/search", json={"query": "復旧"}).json()[0]["revision"] == rev["published"]
    assert client.post("/api/answers", json={"query": "復旧"}).json()["answer"] == "復旧を実施。"
    assert client.get(path + "/metrics").json() == {"views": 1, "readers": 1, "citations": 1}
    assert len(client.get(path + "/audit").json()) == 5
    groups = client.get(path + "/metrics?by_group=true").json()["by_group"]
    assert groups == [{"name": "開発", "kind": "プロジェクト", "readers": 1, "views": 1}]
    assert client.get(path + "/audit?start=2100-01-01").json() == []
    assert client.get(path + "/metrics?end=2000-01-01").json()["views"] == 0
    assert client.get(path + "/metrics?start=2024-02-01&end=2024-01-01").status_code == 422
    process(rev["published"])
    assert consume({"Records": [{"body": rev["published"], "messageId": "retry"}]}, None) == {
        "batchItemFailures": []
    }
    assert client.get("/api/notices").json()[0]["revision"] == rev["published"]
    assert client.get("/api/rules").json() == []
    assert client.post("/api/search", json={"query": "復旧"}).json()


def test_validation(client, monkeypatch):
    """接続元の検査と入力の検査は権限を変更しない。"""
    monkeypatch.setenv("ORIGIN_SECRET", "origin-for-test")
    assert handler({"headers": {}}, None)["statusCode"] == 403
    app.dependency_overrides[principal] = lambda: ("a", False)
    data = {
        "title": "a",
        "expected": 1,
        "sections": [{"heading": "節", "text": "本文"}],
        "attachments": [{"name": "a", "data": "??"}],
    }
    assert client.post("/api/documents/a/revisions", json=data).status_code == 422
    assert client.post("/api/rules", json={"project": "g", "title": "r", "checks": ["a", "a"]}).status_code == 422
