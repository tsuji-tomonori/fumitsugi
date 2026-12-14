import base64
import struct
import zlib

from packages.backend.src.api import app, handler, principal
from packages.backend.src.worker import consume, process

LOGIN_REQUIRED = {"detail": "ログインが必要です。"}
UNPUBLISHED = {"detail": "対象の版がありません。"}
MISSING_ATTACHMENT = {"detail": "添付が見つかりません。"}
MISSING_DOCUMENT = {"detail": "文書が見つかりません。"}
WRONG_EDITION = {"detail": "この版を参照できません。"}
MISSING_COVER = {"detail": "カバーが見つかりません。"}


def test_portal_journey(checked_response):
    """通常のHTTP入口から公開・検索・回答・監査・通知を一巡する。"""
    with checked_response("anonymous", "/api/me") as response:
        assert response.json() == LOGIN_REQUIRED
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
    with checked_response("not-published", path) as response:
        assert response.json() == UNPUBLISHED
    fixture_file = b"sample"
    data = {
        "title": "復旧",
        "expected": d["sequence"],
        "sections": [{"heading": "手順", "text": "復旧を実施。"}],
        "attachments": [{"name": "資料.txt", "data": base64.b64encode(fixture_file).decode()}],
    }
    with checked_response("publish", path + "/revisions", json=data) as response:
        rev = response.json()
        seen = rev["id"], rev["sequence"], rev["draft"], bool(rev["published"])
        assert seen == (d["id"], data["expected"] + 1, None, True)
    with checked_response("stale-save", path + "/revisions", json=data) as response:
        assert response.json() == {"detail": "別の変更を読み込み直してください。"}
    with checked_response("published-documents", "/api/documents") as response:
        assert response.json()[0]["id"] == d["id"]
    with checked_response("read-publication", path) as response:
        body = response.json()
        seen = body["id"], body["title"], body["sections"]
        assert seen == (rev["published"], data["title"], data["sections"])
    with checked_response("download", path + "/attachments/資料.txt") as response:
        assert response.content == fixture_file
    with checked_response("missing-file", path + "/attachments/不存在") as response:
        assert response.json() == MISSING_ATTACHMENT
    with checked_response("search", "/api/search", json={"query": "復旧"}) as response:
        [hit] = response.json()
        assert (hit["document"], hit["revision"], hit["section"]) == (d["id"], rev["published"], 1)
    with checked_response("cited-answer", "/api/answers", json={"query": "復旧"}) as response:
        answer = response.json()
        [source] = answer["citations"]
        seen = answer["answer"], answer["status"], source["document"], source["revision"], source["section"]
        assert seen == (data["sections"][0]["text"], "引用", d["id"], rev["published"], 1)
    with checked_response("document-metrics", path + "/metrics") as response:
        assert response.json() == {"views": 1, "readers": 1, "citations": 1}
    with checked_response("document-audit", path + "/audit") as response:
        assert len(response.json()) == 5
    with checked_response("group-metrics", path + "/metrics?by_group=true") as response:
        groups = response.json()["by_group"]
        assert groups == [{"name": "開発", "kind": "プロジェクト", "readers": 1, "views": 1}]
    with checked_response("future-audit", path + "/audit?start=2100-01-01") as response:
        assert response.json() == []
    with checked_response("past-metrics", path + "/metrics?end=2000-01-01") as response:
        assert response.json() == {"views": 0, "readers": 0, "citations": 0}
    period = {"start": "2024-02-01", "end": "2024-01-01"}
    with checked_response("reverse-period", path + "/metrics", params=period) as response:
        assert response.json() == {"detail": "開始日は終了日以前にしてください。"}
    process(rev["published"])
    assert consume({"Records": [{"body": rev["published"], "messageId": "retry"}]}, None) == {
        "batchItemFailures": []
    }
    with checked_response("published-notices", "/api/notices") as response:
        assert response.json()[0]["revision"] == rev["published"]
    with checked_response("no-portal-rules", "/api/rules") as response:
        assert response.json() == []
    with checked_response("search-after-retry", "/api/search", json={"query": "復旧"}) as response:
        [hit] = response.json()
        seen = hit["document"], hit["revision"], hit["section"], hit["text"]
        assert seen == (d["id"], rev["published"], 1, data["sections"][0]["text"])


def test_validation(monkeypatch, checked_response):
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
    with checked_response("invalid-attachment", "/api/documents/a/revisions", json=data) as response:
        [problem] = response.json()["detail"]
        assert (problem["loc"], problem["type"]) == (["body"], "value_error")
    rule = {"project": "g", "title": "r", "checks": ["a", "a"]}
    with checked_response("distinct-rule-checks", "/api/rules", json=rule) as response:
        detail = response.json()["detail"][0]
        assert detail["loc"] == ["body"] and "観点は一度ずつ指定してください。" in detail["msg"]


def author_project(checked_response, name):
    app.dependency_overrides[principal] = lambda: ("writer", True)
    project = {"name": name, "kind": "プロジェクト", "leaders": ["writer"]}
    with checked_response("writer-project", "/api/groups", json=project) as response:
        group = response.json()
        seen = group["name"], group["kind"], group["leaders"], group["members"], group["generation"]
        assert seen == (name, "プロジェクト", ["writer"], [], 1)
        return group


def restricted_document(checked_response, key, group):
    scope = {"project": group["id"], "viewers": [group["id"]]}
    with checked_response(key, "/api/documents", json=scope) as response:
        doc = response.json()
        seen = doc["project"], doc["viewers"], doc["sequence"], doc["published"], doc["draft"]
        assert seen == (group["id"], [group["id"]], 1, None, None)
        return doc


def test_reader_citation_scope_and_revision(checked_response):
    """開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。"""
    group = author_project(checked_response, "出張検証")

    def write(key, doc, title, text, binary):
        edit = {
            "title": title,
            "expected": doc["sequence"],
            "sections": [{"heading": "手続", "text": text}],
            "attachments": [{"name": "旅費精算書.xlsx", "data": base64.b64encode(binary).decode()}],
        }
        with checked_response(key, "/api/documents/" + doc["id"] + "/revisions", json=edit) as response:
            saved = response.json()
            changed = bool(saved["published"]) and saved["published"] != doc["published"]
            seen = saved["id"], saved["sequence"], saved["draft"], changed
            assert seen == (doc["id"], doc["sequence"] + 1, None, True)
            return saved

    old_file, new_file = b"version one", b"new edition"
    main = restricted_document(checked_response, "guide-document", group)
    guide = write("guide-first", main, "国内出張ガイド", "旅費精算は帰着後3営業日以内。", old_file)
    other = restricted_document(checked_response, "other-document", group)
    distractor = write("other-first", other, "出張別冊", "旅費精算は帰着後15営業日以内。", b"other")
    guide_path = "/api/documents/" + guide["id"]
    file_path = guide_path + "/attachments/旅費精算書.xlsx"
    policy = {"query": "旅費精算", "document": guide["id"]}

    with checked_response("guide-answer", "/api/answers", json=policy) as response:
        answer = response.json()
        [source] = answer["citations"]
        seen = answer["status"], answer["answer"], source["document"], source["revision"], source["section"]
        expected = "引用", "旅費精算は帰着後3営業日以内。", guide["id"], guide["published"], 1
        assert seen == expected
    with checked_response("unknown-document", "/api/answers", json=policy | {"document": "9" * 32}) as response:
        body = response.json()
        assert (body["status"], body["citations"]) == ("根拠不足", [])
    with checked_response("invalid-document", "/api/answers", json=policy | {"document": "invalid"}) as response:
        [problem] = response.json()["detail"]
        assert (problem["loc"], problem["type"]) == (["body", "document"], "string_pattern_mismatch")
    original = {"revision": guide["published"]}
    details = {
        "name": "旅費精算書.xlsx",
        "media_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "size": 11,
    }
    with checked_response("first-details", guide_path, params=original) as response:
        body = response.json()
        assert (body["id"], body["attachment_details"]) == (guide["published"], [details])
    with checked_response("first-download", file_path, params=original) as response:
        assert response.content == old_file
    revised = write("guide-next", guide, "国内出張ガイド", "旅費精算は帰着後5営業日以内。", new_file)
    new_revision = revised["published"] != guide["published"]
    separate_document = guide["id"] != distractor["id"]
    assert new_revision and separate_document
    with checked_response("obsolete-download", file_path, params=original) as response:
        assert response.json() == WRONG_EDITION
    with checked_response("obsolete-document", guide_path, params=original) as response:
        assert response.json() == WRONG_EDITION
    current = {"revision": revised["published"]}
    with checked_response("current-download", file_path, params=current) as response:
        assert response.content == new_file
    with checked_response("current-answer", "/api/answers", json=policy) as response:
        answer = response.json()
        [source] = answer["citations"]
        seen = answer["status"], answer["answer"], source["document"], source["revision"], source["section"]
        expected = "引用", "旅費精算は帰着後5営業日以内。", guide["id"], revised["published"], 1
        assert seen == expected
    app.dependency_overrides[principal] = lambda: ("unaffiliated", False)
    with checked_response("outside-answer", "/api/answers", json=policy) as response:
        body = response.json()
        assert (body["status"], body["citations"]) == ("根拠不足", [])
    with checked_response("outside-download", file_path, params=current) as response:
        assert response.json() == MISSING_DOCUMENT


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


def test_revision_cover_roundtrip(checked_response):
    """文書のカバーは添付した版に固定し、不正なPNG・別版・権限外の読み出しを拒否する。"""
    group = author_project(checked_response, "表紙検証")
    doc = restricted_document(checked_response, "cover-document", group)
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
    selection = "カバーはこの版に添付するPNGファイルから選択してください。"
    image = "カバーは250 KB以内の静止PNG（最大2048ピクセル・約207万画素）を指定してください。"
    invalid_covers = {
        "filename": (
            {"cover_attachment": "../表紙.png"},
            (["body", "cover_attachment"], "string_pattern_mismatch"),
        ),
        "absent": ({"cover_attachment": "別文書の表紙.png"}, selection),
        "extension": (
            {"cover_attachment": "表紙.svg", "attachments": [attachment("表紙.svg", raster)]},
            selection,
        ),
    }
    for case, bad in (
        ("format", b"not an image"),
        ("trailing", raster + b"tail"),
        ("truncated", raster[:-1]),
        ("oversize", raster + bytes(250_000)),
        ("width", fixture_png(width=2049)),
        ("scan", fixture_png(scan=b"\x05")),
        ("checksum", raster[:28] + b"x" + raster[29:]),
    ):
        invalid_covers[case] = ({"attachments": [attachment(cover_name, bad)]}, image)
    for case, (changes, expected) in invalid_covers.items():
        with checked_response("reject-" + case, path + "/revisions", json=edit | changes) as response:
            detail = response.json()["detail"]
            result = (
                (detail[0]["loc"], detail[0]["type"]) if isinstance(detail, list) and len(detail) == 1 else detail
            )
            assert result == expected
        with checked_response("unpublished-" + case, path) as response:
            assert response.json() == UNPUBLISHED
    with checked_response("save-cover", path + "/revisions", json=edit) as response:
        first = response.json()
        revision = first["published"]
        seen = first["id"], first["sequence"], first["draft"], bool(revision)
        assert seen == (doc["id"], edit["expected"] + 1, None, True)
    cover = {"name": cover_name, "media_type": "image/png", "size": len(raster), "width": 3, "height": 2}
    with checked_response("cover-details", path) as response:
        body = response.json()
        assert (body["id"], body["cover"]) == (revision, cover)
    pin = {"revision": revision, "purpose": "cover"}
    url = f"{path}/attachments/{cover_name}"
    with checked_response("cover-bytes", url, params=pin) as response:
        assert response.content == raster and response.headers["cache-control"] == "private, no-store"
    with checked_response("cover-audit", path + "/audit") as response:
        views = [row["revision"] for row in response.json() if row["kind"] == "カバー表示"]
        assert views == [revision]
    with checked_response("unversioned-cover", url, params={"purpose": "cover"}) as response:
        assert response.json() == MISSING_COVER
    other_url = path + "/attachments/追加資料.png"
    with checked_response("not-cover", other_url, params=pin) as response:
        assert response.json() == MISSING_COVER
    with checked_response("ordinary-bytes", other_url, params={"revision": revision}) as response:
        assert response.content == raster
    app.dependency_overrides[principal] = lambda: ("outsider", False)
    with checked_response("outside-cover", url, params=pin) as response:
        assert response.json() == MISSING_DOCUMENT
    with checked_response("outside-document", path) as response:
        assert response.json() == MISSING_DOCUMENT
    app.dependency_overrides[principal] = lambda: ("writer", True)
    remove = edit | {"expected": first["sequence"], "cover_attachment": None}
    with checked_response("clear-cover", path + "/revisions", json=remove) as response:
        next_version = response.json()
        changed = bool(next_version["published"]) and next_version["published"] != revision
        seen = next_version["id"], next_version["sequence"], next_version["draft"], changed
        assert seen == (doc["id"], first["sequence"] + 1, None, True)
    with checked_response("cleared-details", path) as response:
        body = response.json()
        assert (body["id"], body["cover"]) == (next_version["published"], None)
    with checked_response("obsolete-cover", url, params=pin) as response:
        assert response.json() == WRONG_EDITION
    with checked_response("cleared-cover", url, params=pin | {"revision": next_version["published"]}) as response:
        assert response.json() == MISSING_COVER
