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


def test_reader_citation_scope_and_revision(client):
    """開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。"""
    app.dependency_overrides[principal] = lambda: ("writer", True)
    group = client.post(
        "/api/groups", json={"name": "出張検証", "kind": "プロジェクト", "leaders": ["writer"]}
    ).json()

    def draft_document():
        return client.post("/api/documents", json={"project": group["id"], "viewers": [group["id"]]}).json()

    def write(doc, title, text, binary):
        return client.post(
            "/api/documents/" + doc["id"] + "/revisions",
            json={
                "title": title,
                "expected": doc["sequence"],
                "sections": [{"heading": "手続", "text": text}],
                "attachments": [{"name": "旅費精算書.xlsx", "data": base64.b64encode(binary).decode()}],
            },
        ).json()

    guide = write(draft_document(), "国内出張ガイド", "旅費精算は帰着後3営業日以内。", b"version one")
    distractor = write(draft_document(), "出張別冊", "旅費精算は帰着後15営業日以内。", b"other")
    guide_path = "/api/documents/" + guide["id"]
    file_path = guide_path + "/attachments/旅費精算書.xlsx"
    policy = {"query": "旅費精算", "document": guide["id"]}

    answer = client.post("/api/answers", json=policy).json()
    assert answer["answer"] == "旅費精算は帰着後3営業日以内。"
    assert [(hit["document"], hit["revision"], hit["section"]) for hit in answer["citations"]] == [
        (guide["id"], guide["published"], 1)
    ]
    assert client.post("/api/answers", json=policy | {"document": "9" * 32}).json()["status"] == "根拠不足"
    assert client.post("/api/answers", json=policy | {"document": "invalid"}).status_code == 422
    assert client.get(guide_path, params={"revision": guide["published"]}).json()["attachment_details"] == [
        {
            "name": "旅費精算書.xlsx",
            "media_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "size": 11,
        }
    ]
    assert client.get(file_path, params={"revision": guide["published"]}).content == b"version one"
    revised = write(guide, "国内出張ガイド", "旅費精算は帰着後5営業日以内。", b"new edition")
    assert revised["published"] != guide["published"] and guide["id"] != distractor["id"]
    assert client.get(file_path, params={"revision": guide["published"]}).status_code == 404
    assert client.get(guide_path, params={"revision": guide["published"]}).status_code == 404
    assert client.get(file_path, params={"revision": revised["published"]}).content == b"new edition"
    assert client.post("/api/answers", json=policy).json()["answer"] == "旅費精算は帰着後5営業日以内。"
    app.dependency_overrides[principal] = lambda: ("unaffiliated", False)
    assert client.post("/api/answers", json=policy).json()["status"] == "根拠不足"
    assert client.get(file_path, params={"revision": revised["published"]}).status_code == 404
