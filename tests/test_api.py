import base64
import struct
import zlib

from packages.backend.src.api import app, handler, principal
from packages.backend.src.worker import consume, process


def test_portal_journey(client, checked_response):
    """通常のHTTP入口から公開・検索・回答・監査・通知を一巡する。"""
    assert client.get("/api/me").status_code == 401
    app.dependency_overrides[principal] = lambda: ("staff", True)
    with checked_response("auditor", "/api/me") as response:
        assert response.json()["auditor"] is True
    project = {"name": "開発", "kind": "プロジェクト", "leaders": ["staff"]}
    with checked_response("create-project", "/api/groups", json=project) as response:
        g = response.json()
        seen = g["kind"], g["leaders"], g["members"], g["generation"]
        assert seen == (project["kind"], project["leaders"], [], 1)
    with checked_response("my-groups", "/api/groups") as response:
        assert response.json()[0]["id"] == g["id"]
    with checked_response("create-blank", "/api/documents", json={"project": g["id"]}) as response:
        d = response.json()
        seen = d["project"], d["sequence"], d["published"], d["draft"]
        assert seen == (g["id"], 1, None, None)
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
    with checked_response("published-documents", "/api/documents") as response:
        assert response.json()[0]["id"] == d["id"]
    assert client.get(path).json()["title"] == "復旧"
    assert client.get(path + "/attachments/資料.txt").content == b"sample"
    assert client.get(path + "/attachments/不存在").status_code == 404
    assert client.post("/api/search", json={"query": "復旧"}).json()[0]["revision"] == rev["published"]
    with checked_response("cited-answer", "/api/answers", json={"query": "復旧"}) as response:
        answer = response.json()
        [source] = answer["citations"]
        seen = answer["answer"], answer["status"], source["document"], source["revision"], source["section"]
        assert seen == (data["sections"][0]["text"], "引用", d["id"], rev["published"], 1)
    with checked_response("document-metrics", path + "/metrics") as response:
        assert response.json() == {"views": 1, "readers": 1, "citations": 1}
    with checked_response("document-audit", path + "/audit") as response:
        assert len(response.json()) == 5
    groups = client.get(path + "/metrics?by_group=true").json()["by_group"]
    assert groups == [{"name": "開発", "kind": "プロジェクト", "readers": 1, "views": 1}]
    assert client.get(path + "/audit?start=2100-01-01").json() == []
    assert client.get(path + "/metrics?end=2000-01-01").json()["views"] == 0
    assert client.get(path + "/metrics?start=2024-02-01&end=2024-01-01").status_code == 422
    process(rev["published"])
    assert consume({"Records": [{"body": rev["published"], "messageId": "retry"}]}, None) == {
        "batchItemFailures": []
    }
    with checked_response("published-notices", "/api/notices") as response:
        assert response.json()[0]["revision"] == rev["published"]
    with checked_response("no-portal-rules", "/api/rules") as response:
        assert response.json() == []
    assert client.post("/api/search", json={"query": "復旧"}).json()


def test_validation(client, monkeypatch, checked_response):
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
    rule = {"project": "g", "title": "r", "checks": ["a", "a"]}
    with checked_response("distinct-rule-checks", "/api/rules", json=rule) as response:
        detail = response.json()["detail"][0]
        assert detail["loc"] == ["body"] and "観点は一度ずつ指定してください。" in detail["msg"]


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


def fixture_png(width=3, height=2, scan=b"\x00", color=b"\x16\x64\x59"):
    chunks = (
        (b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)),
        (b"IDAT", zlib.compress((scan + color * width) * height)),
        (b"IEND", b""),
    )
    return b"\x89PNG\r\n\x1a\n" + b"".join(
        struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))
        for kind, payload in chunks
    )


def test_revision_cover_roundtrip(client):
    """文書のカバーは添付した版に固定し、不正なPNG・別版・権限外の読み出しを拒否する。"""
    app.dependency_overrides[principal] = lambda: ("writer", True)
    group = client.post(
        "/api/groups", json={"name": "表紙検証", "kind": "プロジェクト", "leaders": ["writer"]}
    ).json()
    doc = client.post("/api/documents", json={"project": group["id"], "viewers": [group["id"]]}).json()
    path = f"/api/documents/{doc['id']}"
    raster = fixture_png()
    cover_name = "出張の表紙.png"

    def attachment(name, data):
        return {"name": name, "data": base64.b64encode(data).decode()}

    edit = {
        "title": "国内出張ガイド",
        "expected": doc["sequence"],
        "sections": [{"heading": "期限", "text": "帰着後3営業日以内。"}],
        "cover_attachment": cover_name,
        "attachments": [attachment(cover_name, raster), attachment("追加資料.png", raster)],
    }
    shape = app.openapi()["components"]["schemas"]["Revision"]
    assert "cover_attachment" in shape["properties"] and "cover_attachment" not in shape["required"]
    for invalid in (
        edit | {"cover_attachment": "../表紙.png"},
        edit | {"cover_attachment": "別文書の表紙.png"},
        edit | {"cover_attachment": "表紙.svg", "attachments": [attachment("表紙.svg", raster)]},
        *(
            edit | {"attachments": [attachment(cover_name, bad)]}
            for bad in (
                b"not an image",
                raster + b"tail",
                raster[:-1],
                raster + bytes(250_000),
                fixture_png(width=2049),
                fixture_png(scan=b"\x05"),
                raster[:28] + b"x" + raster[29:],
            )
        ),
    ):
        assert client.post(path + "/revisions", json=invalid).status_code == 422
        assert client.get(path).status_code == 404
    saved = client.post(path + "/revisions", json=edit)
    assert saved.status_code == 201, saved.text
    first = saved.json()
    revision = first["published"]
    cover = {"name": cover_name, "media_type": "image/png", "size": len(raster), "width": 3, "height": 2}
    assert client.get(path).json()["cover"] == cover
    pin = {"revision": revision, "purpose": "cover"}
    url = f"{path}/attachments/{cover_name}"
    read = client.get(url, params=pin)
    assert read.content == raster and read.headers["cache-control"] == "private, no-store"
    assert any(event["kind"] == "カバー表示" for event in client.get(path + "/audit").json())
    assert client.get(url, params={"purpose": "cover"}).status_code == 404
    assert client.get(path + "/attachments/追加資料.png", params=pin).status_code == 404
    assert client.get(path + "/attachments/追加資料.png", params={"revision": revision}).content == raster
    app.dependency_overrides[principal] = lambda: ("outsider", False)
    assert client.get(url, params=pin).status_code == client.get(path).status_code == 404
    app.dependency_overrides[principal] = lambda: ("writer", True)
    next_version = client.post(
        path + "/revisions", json=edit | {"expected": first["sequence"], "cover_attachment": None}
    ).json()
    assert next_version["published"] != revision and client.get(path).json()["cover"] is None
    assert client.get(url, params=pin).status_code == 404
    assert client.get(url, params=pin | {"revision": next_version["published"]}).status_code == 404
