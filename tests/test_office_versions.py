"""Office原本、配布物、共同編集と公開した版の境界。"""

import base64
from io import BytesIO

from openpyxl import load_workbook

from packages.backend.src.api import app, principal
from packages.backend.src.worker import process
from packages.model.src.office_create import blank, document, workbook
from tests.office_fixtures import Client, export, files, modify


def test_office_download_permissions(client, checked_response):
    """原本、編集用の出力と公開した配布物を区別し、読者が編集用の直リンクや過去の版を指定しても取得できない。"""
    app.dependency_overrides[principal] = lambda: ("owner", False)
    group = client.post(
        "/api/groups",
        json={
            "name": "旅費",
            "kind": "プロジェクト",
            "leaders": ["owner"],
            "members": ["writer"],
        },
    ).json()
    doc = client.post("/api/documents", json={"project": group["id"]}).json()
    url = "/api/documents/" + doc["id"]
    path = url + "/office"
    replacement = {"action": "create", "format": "docx", "retry_id": "a" * 32}
    with checked_response("new", path, json=replacement) as response:
        first = response.json()
        seen = first["generation"], first["report"]["format"], response.headers["cache-control"]
        assert seen == (1, "docx", "private, no-store")
    stale = replacement | {"retry_id": "b" * 32, "consent": True}
    with checked_response("conflict", path, json=stale) as response:
        assert "最新の内容と未送信の内容" in response.json()["detail"]
    original = {"action": "original", "generation": 1}
    app.dependency_overrides[principal] = lambda: ("writer", False)
    with checked_response("denied", path, json=original) as response:
        assert response.json() == {"detail": "原本の取得には文書の管理権限が必要です。"}
    assert client.post(path, json=original | {"action": "editable"}).status_code == 403, (
        "[office-original] 他の編集者へ全体を取得させない"
    )
    app.dependency_overrides[principal] = lambda: ("owner", False)
    source = client.post(path, json=original).json()
    assert base64.b64decode(source["file"]["data"]) == blank("docx")
    edit = {
        "action": "edit",
        "generation": 1,
        "retry_id": "c" * 32,
        "change": {"kind": "paragraph", "target": "1", "value": "承認対象"},
    }
    assert client.post(path, json=edit).json()["generation"] == 2
    scope = {"action": "preview", "generation": 2, "area": "1"}
    approved = client.post(path, json=scope).json()["preview"]["binding"]
    publish = {
        "title": "規程",
        "sections": [{"heading": "概要", "text": "申請"}],
        "expected": doc["sequence"],
        "office": approved | {"consent": True},
    }
    revision = client.post(url + "/revisions", json=publish).json()["published"]
    app.dependency_overrides[principal] = lambda: ("reader", False)
    for denied in ("original", "editable", "preview", "open"):
        assert client.post(path, json={"action": denied, "revision": revision}).status_code == 403
    distribution = {"action": "distribution", "revision": revision}
    public = client.post(path, json=distribution)
    assert public.status_code == 200
    assert public.json()["file"]["name"] == "配布用.docx"
    assert client.post(path, json=distribution | {"revision": "f" * 32}).status_code == 404, (
        "[office-version] 指定した公開版以外は配布しない"
    )


def test_office_456_3_failed_import(client):
    """確定前の検査と再試行でも外部参照や壊れた部品を拒否し、取消や失敗の後も原本と直前の下書きを取得できる。"""
    flow = Client(client)
    assert flow.run("open")["generation"] == 0
    original = workbook({"旅費": [[100]]})
    source = flow.source(original, "xlsx")
    assert flow.run("open")["generation"] == 0
    flow.run("import", 409, source=source | {"fingerprint": "a" * 64}, consent=True)
    flow.run("import", 409, source=source)
    assert flow.run("import", source=source, consent=True)["generation"] == 1
    assert flow.cell("B1", "=A1+5", "旅費", "formula")["generation"] == 2
    assert flow.run("create", 422, format="docx")["detail"].startswith("現在の下書き")
    assert "対象外" in flow.load(b"not a workbook", "unknown", 422)["detail"]
    unsafe = modify(original, "xl/worksheets/sheet1.xml", b"</worksheet>", b"<oleObject/></worksheet>")
    assert "外部接続" in flow.load(unsafe, "xlsx", 422)["detail"]
    bad = {"name": "試験.xlsx", "data": "abc?"}
    assert "形式" in flow.run("inspect", 422, source=bad)["detail"]
    for _ in range(2):
        result = flow.cell(
            "A1", '=WEBSERVICE("https://example.invalid/")', "旅費", "formula", code=422, retry_id="6" * 32
        )
        assert "外部参照" in result["detail"]
    good = flow.run("open", sheet="旅費", area="A1:B1")
    assert good["generation"] == 2
    assert [item["text"] for item in good["view"]["rows"][0]] == ["100", "105"]
    assert base64.b64decode(flow.run("original")["file"]["data"]) == original
    assert flow.run("preview", sheet="旅費", area="B1")["preview"]["sections"][0]["text"] == "105"
    assert "項目" in flow.run("edit", 422, change={"kind": "cell", "target": "B1"}, sheet="旅費")["detail"]


def test_office_457_3_publication(client, monkeypatch):
    """承認待ち・差し戻し中は旧版だけを検索、引用、配布し、承認で申請時の値へ切り替え、失効後の取得を拒否し、旧版を復元できる。"""
    monkeypatch.delenv("ENCODER", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    flow = Client(client, approval=True)
    path = flow.path
    secret = "privatehidden"
    flow.load(workbook({"提出用": [["firstmarker", 6500, secret]]}))

    def verify_reader(revision, term, total):
        flow.actor("reader")
        current = client.get(path)
        assert current.status_code == 200 and current.json()["id"] == revision
        assert current.json()["sections"][-1] == {"heading": "Excel 公開範囲", "text": term + "\t" + str(total)}
        for key in ("firstmarker", "secondmarker", "unsentmarker", secret):
            hits = flow.post("/api/search", {"query": key})
            answer = flow.post("/api/answers", {"document": flow.doc["id"], "query": key})
            if key == term:
                assert [row["revision"] for row in hits] == [revision]
                assert answer["citations"] == hits and term in answer["answer"]
            else:
                assert answer["citations"] == hits == [] and key not in answer["answer"]
        download = flow.run("distribution", revision=revision)["file"]
        raw = base64.b64decode(download["data"])
        assert list(load_workbook(BytesIO(raw)).active.values) == [(term, total)]
        assert secret not in str(current.json()) and secret.encode() not in b"".join(files(raw).values())
        flow.actor("owner")
        return download["fingerprint"]

    first = flow.prepare("提出用", "A1:B1")
    assert "確認" in flow.submit(first | {"consent": False}, 422)["detail"]
    assert "再確認" in flow.submit(first | {"receipt": "3" * 64}, 409)["detail"]
    pending = flow.submit(first)
    assert pending["draft"] and not pending["published"]
    initial = flow.vote()["published"]
    process(initial)
    saved = verify_reader(initial, "firstmarker", 6500)
    flow.cell("A1", "secondmarker", "提出用", "text")
    assert "比較" in flow.submit(first, 409)["detail"]
    assert "公開範囲" in flow.submit(None, 409)["detail"]
    flow.cell("B1", 7000, "提出用")
    second = flow.prepare("提出用", "A1:B1")
    new = flow.submit(second)
    assert new["published"] == initial and new["draft"] != initial
    assert verify_reader(initial, "firstmarker", 6500) == saved
    flow.actor("reader")
    assert "公開版" in flow.run("distribution", 404, revision=new["draft"])["detail"]
    rejected = flow.vote(False)
    assert rejected["published"] == initial and rejected["draft"] is None
    assert verify_reader(initial, "firstmarker", 6500) == saved
    revised = flow.submit(second)
    flow.cell("A1", "unsentmarker", "提出用", "text")
    flow.actor("approver")
    comparison = client.get(path, params={"workspace": True}).json()
    assert comparison["id"] == revised["draft"] and "secondmarker" in str(comparison["sections"])
    assert secret not in str(comparison) and "unsentmarker" not in str(comparison)
    newest = flow.vote()["published"]
    assert newest == revised["draft"]
    process(newest)
    assert verify_reader(newest, "secondmarker", 7000) != saved
    assert flow.run("distribution", 404, revision=initial)["detail"]
    recovered = flow.run("restore", revision=initial, consent=True)
    assert recovered["view"]["rows"][0][1]["value"] == "6500"
    flow.submit(flow.prepare("提出用", "A1:B1"))
    restored = flow.vote()["published"]
    process(restored)
    assert restored != initial and verify_reader(restored, "firstmarker", 6500) == saved
    target = flow.settings | {"expected": flow.doc["sequence"], "viewers": [flow.group["id"]]}
    assert client.put(path + "/settings", json=target).status_code == 200
    flow.actor("reader")
    assert client.get(path).status_code == 404
    assert flow.run("distribution", 404, revision=restored)["detail"]
    assert flow.post("/api/search", {"query": "firstmarker"}) == []
    assert flow.post("/api/answers", {"document": flow.doc["id"], "query": "firstmarker"})["citations"] == []
    app.dependency_overrides[principal] = lambda: ("owner", True)
    audit = client.get(path + "/audit")
    assert audit.status_code == 200 and secret not in audit.text and "firstmarker" not in audit.text


def test_office_460_1_concurrent_positions(client):
    """共同編集で作業中の位置を共有し、別のセルや段落の変更を採り入れ、同じ位置の変更と構造を変える操作の競合を検出する。"""
    flow = Client(client)
    flow.run("create", format="xlsx")
    presence = dict(kind="cell", target="a1")
    first = flow.run("sync", sheet="Sheet1", change=presence)
    assert first["people"] == []
    flow.actor("writer")
    assert flow.run("sync")["people"][0]["position"] == "Sheet1!A1"
    assert flow.cell("A1", 55)["generation"] == 2
    flow.actor("owner")
    merged = flow.cell("B1", 66, generation=1)
    assert merged["merged"] and [x["text"] for x in merged["view"]["rows"][0][:2]] == ["55", "66"]
    assert "比較" in flow.cell("a1", 70, generation=1, code=409)["detail"]
    assert "比較" in flow.change("removeRow", "1", generation=1, code=409)["detail"]
    flow.load(document([(0, "初め"), (0, "次")]), "docx")
    generation = flow.generation
    flow.change("paragraph", "1", "最初")
    flow.actor("writer")
    moved = flow.change("paragraph", "2", "後ろ", generation=generation)
    assert moved["merged"] and [r["text"] for r in moved["view"]["rows"]] == ["最初", "後ろ"]
    flow.run("sync", change={"kind": "paragraph", "target": "1"})
    flow.actor("owner")
    assert flow.run("sync")["people"][0]["actor"] == "writer"
    assert "比較" in flow.change("paragraph", "1", "競合", generation=generation, code=409)["detail"]
    flow.change("comment", "1", "確認してください")
    assert "比較" in flow.change("deleteParagraph", "1", generation=moved["generation"], code=409)["detail"]
    assert flow.run("open")["view"]["threads"] == 1


def test_office_460_2_resend(client):
    """別タブの再送で版を増やさず、他の編集者の確定を取り消せず、手元で再編集したファイルの基準版がずれた場合は再取込を止める。"""
    flow = Client(client)
    replaced = {"format": "xlsx", "retry_id": "d" * 32, "generation": 0}
    original = flow.run("create", **replaced)
    assert original["generation"] == 1 and flow.run("create", **replaced)["repeated"]
    assert flow.run("create", 409, **(replaced | {"format": "docx"}))["detail"].startswith("同じ再試行ID")
    flow.cell("A1", 100)
    candidate = base64.b64decode(flow.run("editable")["file"]["data"])
    sheet = load_workbook(BytesIO(candidate))
    sheet.active["A1"] = 101
    updated = export(sheet)
    assert flow.load(updated)["view"]["rows"][0][0]["text"] == "101"
    flow.actor("writer")
    flow.cell("B1", 200)
    flow.actor("owner")
    assert "取り消せません" in flow.run("undo", 409)["detail"]
    assert "一致しません" in flow.load(updated, code=409)["detail"]
    flow.actor("writer")
    assert flow.run("undo")["view"]["rows"][0][1]["text"] == ""
    flow.actor("owner")
    assert "取り消せません" in flow.run("redo", 409)["detail"]
    flow.actor("writer")
    redone = flow.run("redo")
    assert redone["view"]["rows"][0][1]["text"] == "200"
    assert flow.cell("B1", 201)["redo"] is False
    assert "指定" in flow.run("edit", 422, retry_id=None)["detail"]


def test_office_460_3_revoked(client):
    """申請後に共同下書きを編集しても申請版は変わらず、担当者から外れると再同期、入力、プレビュー、原本と編集用の取得が止まる。"""
    flow = Client(client, approval=True)
    flow.load(document([(0, "申請済み")]), "docx")
    first = flow.submit(flow.prepare(None, "1"))
    flow.actor("writer")
    flow.run("sync", change={"kind": "paragraph", "target": "1"})
    flow.actor("owner")
    assert flow.run("sync")["people"][0]["position"] == "段落1"
    flow.actor("writer")
    flow.change("paragraph", 1, "申請後")
    assert flow.run("open")["view"]["rows"][0]["text"] == "申請後"
    flow.actor("owner")
    assert flow.run("sync")["people"] == []
    flow.actor("writer")
    flow.run("sync", change={"kind": "paragraph", "target": "1"})
    flow.actor("owner")
    roster = flow.roster | {"expected": flow.group["generation"], "members": []}
    response = client.put("/api/groups/" + flow.group["id"], json=roster)
    assert response.status_code == 200
    assert flow.run("sync")["people"] == []
    flow.actor("writer")
    for action in ("sync", "open", "preview", "original", "editable", "undo", "redo", "edit", "analyze"):
        assert set(flow.run(action, 403)) == {"detail"}
    approved = flow.vote()
    assert approved["published"] == first["draft"]
    flow.actor("reader")
    assert client.get(flow.path).json()["sections"][-1]["text"] == "申請済み"
