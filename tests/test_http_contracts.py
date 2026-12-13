"""OpenAPIに掲載する操作を利用者と承認者のHTTPリクエストで検証する。"""

import re

import pytest

from packages.backend.src.api import app, principal

OPERATIONS = [
    (method.upper(), path, operation)
    for path, item in app.openapi()["paths"].items()
    for method, operation in item.items()
    if "operationId" in operation
]


def example_path(path):
    return re.sub(r"\{[^}]+\}", "example", path)


@pytest.mark.parametrize(("method", "path"), [(method, path) for method, path, _ in OPERATIONS])
def test_login_required(client, method, path, boundary_http_assertions):
    """未ログインの利用者には、どのAPI操作でも本人確認を求める。"""
    response = client.request(method, example_path(path))
    with boundary_http_assertions():
        assert response.status_code == 401
        assert response.json()["detail"] == "ログインが必要です。"


@pytest.mark.parametrize(
    ("method", "path"), [(method, path) for method, path, op in OPERATIONS if "requestBody" in op]
)
def test_invalid_body(client, method, path, boundary_http_assertions):
    """定義外の入力項目を送ると、どの更新操作でも項目名を含む検証エラーが返る。"""
    app.dependency_overrides[principal] = lambda: ("staff", False, False)
    response = client.request(method, example_path(path), json={"unexpected": True})
    with boundary_http_assertions():
        assert response.status_code == 422
        assert any(error["loc"] == ["body", "unexpected"] for error in response.json()["detail"])


def test_approval_and_review_contract(client, checked_http):
    """担当者が文書を承認し、公開した版の引用を根拠に規程の判定を再現できる。"""
    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    group = {"kind": "プロジェクト", "name": "品質", "leaders": ["owner"]}
    project = client.post("/api/groups", json=group).json()
    key = project["id"]
    change = {**group, "expected": project["generation"], "leaders": ["owner", "lead"]}
    assert client.put("/api/groups/" + key, json=change).json()["leaders"] == ["owner", "lead"]
    doc = client.post("/api/documents", json={"project": key}).json()
    url = "/api/documents/" + doc["id"]
    settings = {"project": key, "expected": doc["sequence"], "steps": [key]}
    updated = client.put(url + "/settings", json=settings).json()
    rev = {"title": "手順", "expected": updated["sequence"], "sections": [{"heading": "復旧", "text": "再開する"}]}
    draft = client.post(url + "/revisions", json=rev).json()
    rule = client.post("/api/rules", json={"project": key, "title": "手順", "checks": ["復旧"]}).json()
    app.dependency_overrides[principal] = lambda: ("lead", False, False)

    def verify_vote(response):
        assert response.json()["published"] == draft["draft"]

    voted = checked_http(
        "publish-vote", url + "/votes", verify_vote, json={"revision": draft["draft"], "accept": True}
    ).json()
    rule_url = "/api/rules/" + rule["id"]

    def verify_approval(response):
        assert response.json()["approved_by"] == "lead"

    checked_http("approve-review-rule", rule_url + "/approve", verify_approval)
    fact = {
        "check": "復旧",
        "document": doc["id"],
        "revision": voted["published"],
        "section": 1,
        "quote": "再開する",
        "holds": True,
    }

    def verify_creation(response):
        body = response.json()
        evidence = body["trace"][0]["evidence"]
        seen = body["verdict"], evidence["document"], evidence["revision"], evidence["section"]
        assert seen == ("OK", doc["id"], draft["draft"], 1)

    reviewed = checked_http(
        "create-grounded-review", rule_url + "/reviews", verify_creation, json={"facts": [fact]}
    ).json()

    def verify_replay(response):
        assert response.json() == reviewed

    checked_http("read-grounded-review", "/api/reviews/" + reviewed["id"], verify_replay)


def test_concurrent_update_contract(client, checked_http):
    """設定・組織・文書・承認の競合理由を操作ごとに応答と照合し、対象や監査を変えない。"""
    from packages.database.src.store import transaction

    def snapshot():
        with transaction() as db:
            return {kind: db.rows(kind) for kind in ("field", "policy", "group", "doc", "rev", "rule", "audit")}

    def verify_settings(response):
        assert response.json() == {"detail": "設定が更新されています。"}

    def verify_document(response):
        assert response.json() == {"detail": "文書の設定が更新されています。"}

    def verify_rule(response):
        assert response.json() == {"detail": "この規程は承認済みです。"}

    def verify_vote(response):
        assert response.json() == {"detail": "承認状態が変わりました。"}

    app.dependency_overrides[principal] = lambda: ("owner", False, True)
    checked_http("empty-rules", "/api/rules")
    field = {"label": "情報", "visibility": "全員", "expected": 100}
    policy = {"expected": 100}
    group = {"kind": "プロジェクト", "name": "品質", "leaders": ["owner", "lead"]}
    project = client.post("/api/groups", json=group).json()["id"]
    doc = client.post("/api/documents", json={"project": project, "steps": [project]}).json()
    url = "/api/documents/" + doc["id"]
    rule = client.post("/api/rules", json={"project": project, "title": "規程", "checks": ["項目"]}).json()
    revision = {"expected": doc["sequence"], "title": "題名", "sections": [{"heading": "項目", "text": "本文"}]}
    saved = client.post(url + "/revisions", json=revision).json()
    before = snapshot()
    checked_http("metadata-conflict", "/api/metadata/topic", verify_settings, json=field)
    checked_http("policy-conflict", "/api/approval-policy", verify_settings, json=policy)
    checked_http("group-conflict", "/api/groups/" + project, verify_settings, json={**group, "expected": 100})
    checked_http(
        "document-conflict", url + "/settings", verify_document, json={"project": project, "expected": 100}
    )
    assert snapshot() == before

    app.dependency_overrides[principal] = lambda: ("lead", False, False)
    approve = f"/api/rules/{rule['id']}/approve"
    checked_http("rule-approve", approve)
    before = snapshot()
    checked_http("rule-conflict", approve, verify_rule)
    vote = {"revision": saved["draft"], "expected": saved["sequence"] + 1, "accept": True}
    checked_http("vote-conflict", url + "/votes", verify_vote, json=vote)
    assert snapshot() == before


def test_openapi_boundaries(client, checked_http):
    """OpenAPIの必須・長さ・添付形式と実際の受付を照合し、不正入力で版や監査を増やさない。"""
    from packages.database.src.store import transaction

    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    spec = app.openapi()
    group = client.post("/api/groups", json={"kind": "プロジェクト", "name": "検査", "leaders": ["owner"]}).json()
    doc = client.post("/api/documents", json={"project": group["id"]}).json()
    path = "/api/documents/" + doc["id"]
    schema = spec["components"]["schemas"]["Revision"]
    assert set(schema["required"]) == {"expected", "title", "sections"}
    assert schema["additionalProperties"] is False and schema["x-text-max-bytes"] == 50000
    assert spec["components"]["schemas"]["Attachment"]["properties"]["data"]["contentEncoding"] == "base64"
    limit = schema["properties"]["title"]["maxLength"]
    normal = dict(
        expected=doc["sequence"],
        title="文" * limit,
        sections=[{"heading": "題", "text": "本文"}],
        attachments=[{"name": "a.txt", "data": "YWJj"}],
    )
    with transaction() as db:
        before = db.rows("audit")
    for invalid in [
        dict(title=""),
        dict(title=normal["title"] + "字"),
        dict(sections=[]),
        dict(attachments=normal["attachments"] * 2),
        dict(attachments=[{"name": "a.txt", "data": "!"}]),
        dict(sections=[{"heading": "節", "text": "文" * 8000}] * 3),
    ]:
        result = client.post(path + "/revisions", json={**normal, **invalid})
        assert result.status_code == 422 and isinstance(result.json()["detail"], list)
    with transaction() as db:
        assert db.rows("audit") == before and not db.rows("rev")

    def verify_published(response):
        body = response.json()
        assert body["sequence"] == doc["sequence"] + 1 and bool(body["published"])

    expected_attachment = (b"abc", "private, no-store", True)

    def verify_attachment(response):
        seen = (
            response.content,
            response.headers["cache-control"],
            response.headers["content-disposition"].startswith("attachment;"),
        )
        assert seen == expected_attachment

    checked_http("publish-valid-revision", path + "/revisions", verify_published, json=normal)
    checked_http("download-original-attachment", path + "/attachments/a.txt", verify_attachment)


def test_openapi_error_shapes(client):
    """認証拒否・秘匿・入力拒否・内部障害の形式を検査し、OpenAPIとHTTPの対応漏れを検出する。"""
    spec = app.openapi()
    for methods in spec["paths"].values():
        for op in methods.values():
            for code in ("401", "403", "404", "500", "503"):
                assert op["responses"][code]["content"]["application/json"]["schema"]["$ref"].endswith(
                    "/ErrorDetail"
                )
            if "requestBody" in op:
                assert op["requestBody"]["required"]
                assert {"$ref": "#/components/schemas/ErrorDetail"} in op["responses"]["422"]["content"][
                    "application/json"
                ]["schema"]["anyOf"]
    assert client.get("/api/me").status_code == 401
    app.dependency_overrides[principal] = lambda: ("nobody", False, False)
    for path, code in [("/api/inquiries", 403), ("/api/documents/absent", 404)]:
        denied = client.get(path)
        assert denied.status_code == code and set(denied.json()) == {"detail"}
        assert isinstance(denied.json()["detail"], str)
