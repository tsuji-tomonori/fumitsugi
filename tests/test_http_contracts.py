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


def test_approval_and_review_contract(client, checked_http, checked_response):
    """担当者が文書を承認し、公開した版の引用を根拠に規程の判定を再現できる。"""
    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    group = {"kind": "プロジェクト", "name": "品質", "leaders": ["owner"]}
    with checked_response("review-team", "/api/groups", json=group) as response:
        project = response.json()
        actual = project["leaders"], project["kind"], project["generation"]
        assert actual == (group["leaders"], group["kind"], 1)
    key = project["id"]
    change = {**group, "expected": project["generation"], "leaders": ["owner", "lead"]}
    with checked_response("update-leaders", "/api/groups/" + key, json=change) as response:
        saved = response.json()
        assert saved["leaders"] == ["owner", "lead"] and saved["generation"] == project["generation"] + 1
    with checked_response("review-document", "/api/documents", json={"project": key}) as response:
        doc = response.json()
        actual = doc["project"], doc["sequence"], doc["steps"], doc["published"], doc["draft"]
        assert actual == (key, 1, [], None, None)
    url = "/api/documents/" + doc["id"]
    settings = {"project": key, "expected": doc["sequence"], "steps": [key]}
    with checked_response("set-approval-steps", url + "/settings", json=settings) as response:
        updated = response.json()
        actual = (updated["id"], updated["project"], updated["steps"], updated["sequence"])
        assert actual == (doc["id"], key, [key], doc["sequence"] + 1)
    rev = {"title": "手順", "expected": updated["sequence"], "sections": [{"heading": "復旧", "text": "再開する"}]}
    with checked_response("review-submission", url + "/revisions", json=rev) as response:
        draft = response.json()
        seen = draft["id"], draft["sequence"], draft["published"], bool(draft["draft"])
        assert seen == (doc["id"], updated["sequence"] + 1, None, True)
    request = {"project": key, "title": "手順", "checks": ["復旧"]}

    def verify_new_rule(response):
        created = response.json()
        seen = created["project"], created["title"], created["checks"], created["author"], created["approved_by"]
        assert seen == (key, request["title"], request["checks"], "owner", None)

    rule = checked_http("create-rule", "/api/rules", verify_new_rule, json=request).json()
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


def test_concurrent_update_contract(client, checked_http, checked_response):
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
    with checked_response("revision-team", "/api/groups", json=group) as response:
        team = response.json()
        actual = team["leaders"], team["kind"], team["generation"]
        assert actual == (group["leaders"], group["kind"], 1)
    project = team["id"]
    with checked_response(
        "revision-document", "/api/documents", json={"project": project, "steps": [project]}
    ) as response:
        doc = response.json()
        actual = doc["project"], doc["sequence"], doc["steps"], doc["published"], doc["draft"]
        assert actual == (project, 1, [project], None, None)
    url = "/api/documents/" + doc["id"]
    request = {"project": project, "title": "規程", "checks": ["項目"]}
    with checked_response("new-unapproved-rule", "/api/rules", json=request) as response:
        rule = response.json()
        seen = rule["project"], rule["title"], rule["checks"], rule["author"], rule["approved_by"]
        assert seen == (project, request["title"], request["checks"], "owner", None)
    revision = {"expected": doc["sequence"], "title": "題名", "sections": [{"heading": "項目", "text": "本文"}]}
    with checked_response("revision-submission", url + "/revisions", json=revision) as response:
        saved = response.json()
        seen = saved["id"], saved["sequence"], saved["published"], bool(saved["draft"])
        assert seen == (doc["id"], doc["sequence"] + 1, None, True)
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


def test_openapi_conditional_inputs(client, checked_response):
    """移管先と回答本文を必要な操作だけで受け付け、組合せの契約と実際の応答を一致させる。"""
    from packages.database.src.store import transaction

    spec = app.openapi()
    schemas = spec["components"]["schemas"]
    preview = "/api/organization-changes/preview"
    commit = "/api/organization-changes"
    inquiry = "/api/inquiry-threads/{key}"

    def input_ref(path):
        return spec["paths"][path]["post"]["requestBody"]["content"]["application/json"]["schema"]["$ref"]

    for path, schema, action, field in (
        (preview, "OrganizationChange", "移管", "parent"),
        (inquiry, "InquiryAction", "回答", "answer"),
    ):
        assert input_ref(path) == f"#/components/schemas/{schema}"
        assert schemas[schema]["if"] == {"properties": {"action": {"const": action}}, "required": ["action"]}
        assert schemas[schema]["then"] == {"properties": {field: {"type": "string"}}, "required": [field]}
        assert schemas[schema]["else"] == {"properties": {field: {"type": "null"}}}
        assert field not in schemas[schema]["required"]
    assert input_ref(commit) == "#/components/schemas/ConfirmChange"
    assert schemas["ConfirmChange"]["properties"]["change"]["$ref"] == input_ref(preview)

    def snapshot(*kinds):
        with transaction() as db:
            return tuple(db.rows(kind) for kind in kinds)

    def reject(path, body, loc, reason):
        response = client.post(path, json=body)
        assert response.status_code == 422
        errors = response.json()["detail"]
        assert [(row["loc"], row["type"], reason in row["msg"]) for row in errors] == [(loc, "value_error", True)]

    user = ["manager", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)

    def group(kind, name):
        return client.post("/api/groups", json={"kind": kind, "name": name, "leaders": ["manager"]}).json()["id"]

    destination, project = group("部署", "移管先"), group("プロジェクト", "移管する文書の所属")
    move = {"action": "移管", "target": project, "parent": destination}
    remove = {"action": "削除", "target": project}
    receipt = client.post(preview, json=move).raise_for_status().json()["receipt"]
    reason = "移管するときだけ移管先を指定してください。"
    kinds = ("group", "governance", "org-audit")
    before = snapshot(*kinds)
    for rejected in (
        {"action": "移管", "target": project},
        move | {"parent": None},
        remove | {"parent": destination},
    ):
        reject(preview, rejected, ["body"], reason)
        reject(commit, {"change": rejected, "receipt": receipt}, ["body", "change"], reason)
        assert snapshot(*kinds) == before
    assert (
        client.post(preview, json=remove).raise_for_status().json()
        == client.post(preview, json=remove | {"parent": None}).raise_for_status().json()
    )
    with checked_response("move-project", commit, json={"change": move, "receipt": receipt}) as response:
        accepted_move = response.json()
        seen = (
            accepted_move["command"],
            accepted_move["actor"],
            accepted_move["id"],
            accepted_move["impact"]["receipt"],
        )
        assert seen == (move, "manager", receipt, receipt)

    user[:] = ["reader", False, False]
    answer = client.post("/api/answers", json={"query": "問い合わせ例"}).raise_for_status().json()
    submit = f"/api/activity/{answer['request_id']}/inquiries"
    receipt = (
        client.post(submit, headers={"X-Fumitsugi-Answer": answer["inquiry_proof"]}).raise_for_status().json()
    )
    path = inquiry.format(key=receipt["id"])
    user[:] = ["manager", False, True]
    kinds = ("inquiry", "inquiry-audit", "inquiry-notice")
    before = snapshot(*kinds)
    reason = "回答時だけ回答本文を指定してください。"
    reject(path, {"action": "引受", "expected": 0, "answer": "回答ではない"}, ["body"], reason)
    assert snapshot(*kinds) == before
    accepted = client.post(path, json={"action": "引受", "expected": 0}).raise_for_status().json()
    assert accepted["generation"] == 1 and accepted["assignee"] == "manager"
    before = snapshot(*kinds)
    reply = {"action": "回答", "expected": 1}
    for rejected in (reply, reply | {"answer": None}):
        reject(path, rejected, ["body"], reason)
        assert snapshot(*kinds) == before
    responded = client.post(path, json=reply | {"answer": "対応しました"}).raise_for_status().json()
    assert responded["generation"] == 2 and responded["answer"] == "対応しました"
    user[:] = ["reader", False, False]
    assert (
        client.post(path, json={"action": "確認", "expected": 2, "answer": None})
        .raise_for_status()
        .json()["status"]
        == "完了"
    )
