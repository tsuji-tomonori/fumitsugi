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
        seen = response.headers["content-type"], response.json()
        assert seen == ("application/json", {"detail": "ログインが必要です。"})


@pytest.mark.parametrize(
    ("method", "path"), [(method, path) for method, path, op in OPERATIONS if "requestBody" in op]
)
def test_invalid_body(client, method, path, boundary_http_assertions):
    """定義外の入力項目を送ると、どの更新操作でも項目名を含む検証エラーが返る。"""
    from packages.tools.testing.request_contract import validation_body

    app.dependency_overrides[principal] = lambda: ("staff", False, False)
    response = client.request(method, example_path(path), json={"unexpected": True})
    with boundary_http_assertions():
        assert response.status_code == 422
        body = response.json()
        known = validation_body(body) and any(
            error["loc"] == ["body", "unexpected"] and error["type"] == "extra_forbidden"
            for error in body["detail"]
        )
        seen = response.headers["content-type"], set(body), known
        assert seen == ("application/json", {"detail"}, True)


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


def setup_contract_group(checked_response, key, kind, name, owner):
    with checked_response(key, "/api/groups", json={"kind": kind, "name": name, "leaders": [owner]}) as response:
        body = response.json()
        saved = body["kind"], body["name"], body["leaders"], body["generation"]
        assert saved == (kind, name, [owner], 1)
    return body


def test_openapi_boundaries(client, checked_http, checked_response):
    """OpenAPIの必須・長さ・添付形式と実際の受付を照合し、不正入力で版や監査を増やさない。"""
    from packages.database.src.store import transaction

    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    spec = app.openapi()
    group = setup_contract_group(checked_response, "revision-group", "プロジェクト", "検査", "owner")
    with checked_response("revision-document", "/api/documents", json={"project": group["id"]}) as response:
        doc = response.json()
        initial = doc["project"], doc["sequence"], doc["draft"], doc["published"]
        assert initial == (group["id"], 1, None, None)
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
    for key, invalid, location, issue_type, reason in [
        ("title-empty", dict(title=""), ["body", "title"], "string_too_short", {"min_length": 1}),
        (
            "title-long",
            dict(title=normal["title"] + "字"),
            ["body", "title"],
            "string_too_long",
            {"max_length": limit},
        ),
        ("sections-empty", dict(sections=[]), ["body", "sections"], "too_short", {"min_length": 1}),
        ("duplicate-name", dict(attachments=normal["attachments"] * 2), ["body"], "value_error", "添付名が重複"),
        ("encoding", dict(attachments=[{"name": "a.txt", "data": "!"}]), ["body"], "value_error", "base64"),
        (
            "text-limit",
            dict(sections=[{"heading": "節", "text": "文" * 8000}] * 3),
            ["body"],
            "value_error",
            "本文は50 KB以内",
        ),
    ]:
        with checked_response(key, path + "/revisions", json={**normal, **invalid}) as response:
            errors = response.json()["detail"]
            observed = [
                (
                    row["loc"],
                    row["type"],
                    reason.items() <= row["ctx"].items() if isinstance(reason, dict) else reason in row["msg"],
                )
                for row in errors
            ]
            assert observed == [(location, issue_type, True)]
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


def test_openapi_error_shapes(client, checked_response):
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
    with checked_response("login-error", "/api/me") as response:
        assert response.json() == {"detail": "ログインが必要です。"}
    app.dependency_overrides[principal] = lambda: ("nobody", False, False)
    for key, path in [("inbox-error", "/api/inquiries"), ("document-error", "/api/documents/absent")]:
        with checked_response(key, path) as response:
            error = response.json()
            assert set(error) == {"detail"} and isinstance(error["detail"], str) and bool(error["detail"])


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

    def reject(key, path, body, loc, reason):
        with checked_response(key, path, json=body) as response:
            errors = response.json()["detail"]
            issues = [(row["loc"], row["type"], reason in row["msg"]) for row in errors]
            assert issues == [(loc, "value_error", True)]

    user = ["manager", False, True]
    app.dependency_overrides[principal] = lambda: tuple(user)
    destination = setup_contract_group(checked_response, "destination-group", "部署", "移管先", "manager")["id"]
    project = setup_contract_group(
        checked_response, "transfer-group", "プロジェクト", "移管する文書の所属", "manager"
    )["id"]
    move = {"action": "移管", "target": project, "parent": destination}
    remove = {"action": "削除", "target": project}
    with checked_response("preview-transfer", preview, json=move) as response:
        proposal = response.json()
        receipt = proposal["receipt"]
        impact = proposal["generation"], proposal["groups"], proposal["documents"], proposal["references"]
        assert impact == (1, [], [], 0) and re.fullmatch(r"[0-9a-f]{64}", receipt) is not None
    reason = "移管するときだけ移管先を指定してください。"
    kinds = ("group", "governance", "org-audit")
    before = snapshot(*kinds)
    for key, rejected in (
        ("missing-parent", {"action": "移管", "target": project}),
        ("null-parent", move | {"parent": None}),
        ("extra-parent", remove | {"parent": destination}),
    ):
        reject(key + "-preview", preview, rejected, ["body"], reason)
        assert snapshot(*kinds) == before
        reject(key + "-commit", commit, {"change": rejected, "receipt": receipt}, ["body", "change"], reason)
        assert snapshot(*kinds) == before
    with checked_response("preview-delete", preview, json=remove) as response:
        removal = response.json()
        impact = removal["generation"], removal["groups"], removal["documents"], removal["references"]
        assert impact == (1, [], [], 0) and removal["receipt"] != receipt
    with checked_response("preview-null", preview, json=remove | {"parent": None}) as response:
        assert response.json() == removal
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
    with checked_response("question", "/api/answers", json={"query": "問い合わせ例"}) as response:
        answer = response.json()
        result = answer["status"], answer["citations"], bool(answer["request_id"]), bool(answer["inquiry_proof"])
        assert result == ("根拠不足", [], True, True)
    submit = f"/api/activity/{answer['request_id']}/inquiries"
    with checked_response(
        "open-thread", submit, headers={"X-Fumitsugi-Answer": answer["inquiry_proof"]}
    ) as response:
        receipt = response.json()
        opened = receipt["trace"], receipt["status"], receipt["reporter"]
        assert opened == (answer["request_id"], "受付", "reader")
    path = inquiry.format(key=receipt["id"])
    user[:] = ["manager", False, True]
    kinds = ("inquiry", "inquiry-audit", "inquiry-notice")
    before = snapshot(*kinds)
    reason = "回答時だけ回答本文を指定してください。"
    reject("premature-answer", path, {"action": "引受", "expected": 0, "answer": "回答ではない"}, ["body"], reason)
    assert snapshot(*kinds) == before
    with checked_response("contract-take", path, json={"action": "引受", "expected": 0}) as response:
        accepted = response.json()
        state = (
            accepted["id"],
            accepted["assignee"],
            accepted["status"],
            accepted["generation"],
            accepted["answer"],
        )
        assert state == (receipt["id"], "manager", "対応中", 1, None)
    before = snapshot(*kinds)
    reply = {"action": "回答", "expected": 1}
    for key, rejected in (("missing-answer", reply), ("null-answer", reply | {"answer": None})):
        reject(key, path, rejected, ["body"], reason)
        assert snapshot(*kinds) == before
    with checked_response("contract-answer", path, json=reply | {"answer": "対応しました"}) as response:
        responded = response.json()
        state = responded["id"], responded["status"], responded["generation"], responded["answer"]
        assert state == (receipt["id"], "回答済み", 2, "対応しました")
    user[:] = ["reader", False, False]
    with checked_response(
        "contract-confirm", path, json={"action": "確認", "expected": 2, "answer": None}
    ) as response:
        confirmed = response.json()
        state = confirmed["id"], confirmed["status"], confirmed["generation"], confirmed["answer"]
        assert state == (receipt["id"], "完了", 3, "対応しました")


def contract_fixture(client):
    app.dependency_overrides[principal] = lambda: ("manager", False, True)
    group = client.post("/api/groups", json={"name": "契約", "kind": "プロジェクト", "leaders": ["manager"]})
    assert group.status_code == 201
    project = group.json()["id"]
    created = client.post("/api/documents", json={"project": project})
    assert created.status_code == 201
    doc = created.json()
    url = "/api/documents/" + doc["id"]
    revision = client.post(
        url + "/revisions",
        json={
            "title": "旧版",
            "expected": doc["sequence"],
            "sections": [{"heading": "節", "text": "本文"}],
            "attachments": [{"name": "file.txt", "data": "YWJj"}],
        },
    )
    assert revision.status_code == 201
    return project, url, revision.json()


def db_snapshot():
    from packages.database.src.store import transaction

    with transaction() as db:
        return db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()


def test_openapi_parameters(client, checked_response):
    """OpenAPIに制約を持つURL入力の正常・最小最大・不正境界を照合し、拒否時のJSONと全保存行の不変を確認する。"""
    from packages.tools.testing.parameter_contract import PARAMETERS, inventory
    from packages.tools.testing.request_contract import validation_body

    inventory(app.openapi())
    project, url, revision = contract_fixture(client)
    expected = [revision["id"]]
    for key, limit in (("list-min", 1), ("list-max", 100)):
        with checked_response(key, "/api/documents", params={"limit": limit, "workspace": False}) as response:
            seen = [row["id"] for row in response.json()]
            assert seen == expected
    expected = ["manager"]
    for key, limit in (("roster-min", 1), ("roster-max", 100)):
        with checked_response(
            key, "/api/groups/" + project + "/members", params={"limit": limit, "offset": 0}
        ) as response:
            seen = [row["subject"] for row in response.json()]
            assert seen == expected
    metadata_key = "a" * 63
    expected = (metadata_key, "項目", "全員")
    with checked_response(
        "valid-metadata-key", "/api/metadata/" + metadata_key, json={"label": "項目", "visibility": "全員"}
    ) as response:
        body = response.json()
        seen = body["id"], body["label"], body["visibility"]
        assert seen == expected
    expected = (revision["published"], "旧版")
    with checked_response(
        "valid-revision", url, params={"revision": revision["published"], "source": "検索"}
    ) as response:
        body = response.json()
        seen = body["id"], body["title"]
        assert seen == expected
    expected = (b"abc", "application/octet-stream", "private, no-store", "attachment; filename*=UTF-8''file.txt")
    with checked_response(
        "valid-attachment",
        url + "/attachments/file.txt",
        params={"revision": revision["published"], "purpose": "download"},
    ) as response:
        seen = (
            response.content,
            response.headers["content-type"],
            response.headers["cache-control"],
            response.headers["content-disposition"],
        )
        assert seen == expected

    before = db_snapshot()
    for parameter in PARAMETERS:
        defaults = {
            "key": project if "groups" in parameter.path else revision["id"],
            "trace": "00000000-0000-4000-a000-000000000001",
            "name": "file.txt",
        }
        for index, (key, (invalid, error_type)) in enumerate(zip(parameter.keys, parameter.failures, strict=True)):
            path_values = defaults.copy()
            params = {}
            options = {"json": {"label": "項目", "visibility": "全員"}} if parameter.method == "PUT" else {}
            if parameter.location == "path":
                path_values[parameter.name] = invalid
            elif invalid is not None:
                params[parameter.name] = invalid
            path = parameter.path.format(**path_values)
            location = parameter.location_for(index)
            with checked_response(key, path, params=params, **options) as response:
                body = response.json()
                seen = (
                    response.headers["content-type"],
                    set(body),
                    [(row["loc"], row["type"]) for row in body["detail"]] if validation_body(body) else [],
                )
                assert seen == ("application/json", {"detail"}, [(location, error_type)])
                assert db_snapshot() == before


def test_openapi_body_business_constraints(client, checked_response):
    """下書きのUTF-8サイズ・添付合計・名前重複と規程観点の個数・重複を実HTTPとOpenAPIで照合する。"""
    import base64

    schemas = app.openapi()["components"]["schemas"]
    draft = schemas["PersonalDraft"]
    checks = schemas["Rule"]["properties"]["checks"]
    assert (draft["x-text-max-bytes"], draft["x-files-max-bytes"], draft["x-unique-attachment-names"]) == (
        50000,
        1000000,
        True,
    )
    assert (checks["minItems"], checks["maxItems"], checks["uniqueItems"], checks["x-distinct-after-strip"]) == (
        1,
        24,
        True,
        True,
    )
    project, url, published = contract_fixture(client)
    path = url + "/personal-draft"
    text = "字" * 16666 + "ab"
    body = dict(title="作業中", text=text, expected=published["sequence"], generation=0)
    attachment = {"name": "file.txt", "data": "YWJj"}
    # 各ファイルは上限内でも合計が1MBを超える。JSON文字数や一件上限だけでは防げない。
    encoded = base64.b64encode(bytes(400000)).decode()
    too_many_bytes = [{"name": f"{i}.txt", "data": encoded} for i in range(3)]
    rule = dict(project=project, title="規程", checks=[str(i) for i in range(24)])
    before = db_snapshot()
    for key, target, data, location, error_type, reason in (
        ("draft-byte-over", path, body | {"text": text + "c"}, ["body"], "value_error", "本文は50 KB以内"),
        (
            "draft-duplicate-name",
            path,
            body | {"attachments": [attachment, attachment]},
            ["body"],
            "value_error",
            "添付名が重複",
        ),
        (
            "draft-attachment-total",
            path,
            body | {"attachments": too_many_bytes},
            ["body"],
            "value_error",
            "添付の合計は1 MB以内",
        ),
        (
            "rule-duplicate",
            "/api/rules",
            rule | {"checks": ["a", " a "]},
            ["body"],
            "value_error",
            "観点は一度ずつ",
        ),
        (
            "rule-count",
            "/api/rules",
            rule | {"checks": [*rule["checks"], "24"]},
            ["body", "checks"],
            "too_long",
            "at most 24",
        ),
    ):
        expected = ("application/json", {"detail"}, [(location, error_type, True)])
        with checked_response(key, target, json=data) as response:
            problem = response.json()
            seen = (
                response.headers["content-type"],
                set(problem),
                [(row["loc"], row["type"], reason in row["msg"]) for row in problem["detail"]],
            )
            assert seen == expected
            assert db_snapshot() == before

    expected = (body["title"], text, 1, [attachment])
    with checked_response("draft-byte-max", path, json=body | {"attachments": [attachment]}) as response:
        saved = response.json()
        seen = saved["title"], saved["text"], saved["generation"], saved["attachments"]
        assert seen == expected
    assert len(saved["text"].encode()) == 50000
    readback = client.get(path)
    assert readback.status_code == 200 and readback.json()["draft"] == saved
    original = client.get(url)
    assert original.status_code == 200 and (original.json()["id"], original.json()["title"]) == (
        published["published"],
        "旧版",
    )
    expected = (rule["title"], rule["checks"], project)
    with checked_response("rule-count-max", "/api/rules", json=rule) as response:
        created = response.json()
        seen = created["title"], created["checks"], created["project"]
        assert seen == expected


def test_openapi_internal_failure(client, monkeypatch, request, http_assertions):
    """内部障害が実HTTPの500になり、部分更新を残さず、再実行で初めて確定する。"""
    from fastapi.testclient import TestClient

    from packages.backend.src.wiki import Wiki
    from packages.tools.testing.http_trace import CASE_OPERATIONS, INTERNAL_FAILURE, observe

    app.dependency_overrides[principal] = lambda: ("manager", False, True)
    path = "/api/metadata/failure-test"
    before = db_snapshot()
    command = {"label": "項目", "visibility": "全員", "expected": 0}
    original = Wiki.configure

    def after_partial_write(wiki, kind, key, values):
        original(wiki, kind, key, values)
        raise RuntimeError("private-internal-fixture")

    properties = request.node.user_properties
    with TestClient(observe(app, properties), raise_server_exceptions=False) as transport:
        for key, fault in (("failed-write", True), ("retry-write", False)):
            monkeypatch.setattr(Wiki, "configure", after_partial_write if fault else original)
            number = len(properties)
            response = transport.put(path, json=command)
            (recorded,) = [value for item, value in properties[number:] if item == "http_trace"]
            operation = CASE_OPERATIONS[INTERNAL_FAILURE][key]
            observed_status = response.status_code
            if fault:
                expected = ("application/json", {"detail": "処理中に障害が発生しました。"}, False)
                seen = (
                    response.headers["content-type"],
                    response.json(),
                    "private-internal-fixture" in response.text,
                )
                with http_assertions(key, operation, recorded):
                    assert observed_status == operation.route[2]
                    assert seen == expected
                    assert db_snapshot() == before
            else:
                expected = ("failure-test", "項目", "全員", 1)
                result = response.json()
                seen = result["id"], result["label"], result["visibility"], result["generation"]
                with http_assertions(key, operation, recorded):
                    assert observed_status == operation.route[2]
                    assert seen == expected
    assert len(db_snapshot()) == len(before) + 1


def test_openapi_private_errors(client, checked_response):
    """実在する非公開文書と不存在文書は同じ404を返し、権限外の操作は403で、添付・識別子・変更を残さない。"""
    project, url, revision = contract_fixture(client)
    command = {"project": project, "viewers": [project], "expected": revision["sequence"]}
    restricted = client.put(url + "/settings", json=command)
    assert restricted.status_code == 200
    app.dependency_overrides[principal] = lambda: ("outside", False, False)
    before = db_snapshot()
    absent = "/api/documents/" + "0" * 32
    for key, path, body, message in (
        (
            "forbidden",
            "/api/metadata/protected",
            {"label": "変更", "visibility": "全員"},
            "この操作を行う権限がありません。",
        ),
        ("private-document", url, None, "文書が見つかりません。"),
        ("absent-document", absent, None, "文書が見つかりません。"),
        ("private-attachment", url + "/attachments/file.txt", None, "文書が見つかりません。"),
        ("absent-attachment", absent + "/attachments/file.txt", None, "文書が見つかりません。"),
    ):
        expected = ("application/json", {"detail": message}, False, False)
        options = {"json": body} if body else {}
        with checked_response(key, path, **options) as response:
            seen = (
                response.headers["content-type"],
                response.json(),
                "content-disposition" in response.headers,
                revision["published"] in response.text,
            )
            assert seen == expected, "[private-document-existence] 非公開文書と不存在の区別を公開しない"
            assert db_snapshot() == before


def test_openapi_all_stopped(client, checked_response):
    """利用停止確定後の全公開操作を実HTTPで拒否し、本人・管理者を問わず保存行が変化しないことを確認する。"""
    from packages.tools.testing.request_contract import ROUTES, operation_key, route_inventory

    route_inventory(app.openapi())
    actor = ["stopped-contract", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    initial = client.put("/api/profile", json={"name": "受入検査", "display_name": "合成", "expected": 0})
    assert initial.status_code == 200
    assert client.get("/api/me").status_code == 200
    actor[:] = ["retained-admin", False, True]
    change = {"action": "利用停止", "target": "stopped-contract"}
    preview = client.post("/api/organization-changes/preview", json=change)
    assert preview.status_code == 200
    stopped = client.post(
        "/api/organization-changes", json={"change": change, "receipt": preview.json()["receipt"]}
    )
    assert stopped.status_code == 200
    actor[:] = ["stopped-contract", False, True]
    before = db_snapshot()
    expected = ("application/json", {"detail": "このアカウントの利用は停止されています。"})
    for method, path, model in ROUTES:
        options = {"json": {}} if model else {}
        if path == "/api/profile" and method == "GET":
            options["params"] = {"contact": True}
        with checked_response(operation_key(method, path, 403), example_path(path), **options) as response:
            seen = response.headers["content-type"], response.json()
            assert seen == expected
            assert db_snapshot() == before


def test_openapi_all_failure(client, monkeypatch, request, http_assertions):
    """全公開操作が共通DB開始障害時に内部情報を隠した500応答を返し、永続状態を変更しない。"""
    from importlib import import_module

    from fastapi.testclient import TestClient

    from packages.tools.testing.http_trace import ALL_FAILURE, CASE_OPERATIONS, observe
    from packages.tools.testing.request_contract import ROUTES, operation_key, route_inventory

    route_inventory(app.openapi())
    actor = ["failure-contract", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)
    before = db_snapshot()

    def unavailable(**_options):
        raise RuntimeError("private-database-fixture")

    module = import_module("packages.backend.src.api")
    monkeypatch.setattr(module, "transaction", unavailable)
    properties = request.node.user_properties
    expected = ("application/json", {"detail": "処理中に障害が発生しました。"}, False)
    with TestClient(observe(app, properties), raise_server_exceptions=False) as transport:
        for method, path, model in ROUTES:
            options = {"json": {}} if model else {}
            if path == "/api/profile" and method == "GET":
                options["params"] = {"contact": True}
            number = len(properties)
            response = transport.request(method, example_path(path), **options)
            (recorded,) = [value for name, value in properties[number:] if name == "http_trace"]
            key = operation_key(method, path, 500)
            operation = CASE_OPERATIONS[ALL_FAILURE][key]
            observed_status = response.status_code
            with http_assertions(key, operation, recorded):
                assert observed_status == operation.route[2]
                seen = (
                    response.headers["content-type"],
                    response.json(),
                    "private-database-fixture" in response.text,
                )
                assert seen == expected
                assert db_snapshot() == before


def test_openapi_all_body_fields(client, checked_response):
    """固定した全本文入力モデルの必須・長さ・型・列挙・入れ子の不正境界を各HTTP操作で拒否し、保存行を変更しない。"""
    from packages.tools.testing.body_contract import body_inventory
    from packages.tools.testing.request_contract import validation_body

    app.dependency_overrides[principal] = lambda: ("contract", False, True)
    before = db_snapshot()
    expected = ("application/json", {"detail"}, True)
    for case in body_inventory(app.openapi()):
        with checked_response(case.key, example_path(case.path), json=case.body()) as response:
            body = response.json()
            found = any(
                error["loc"][: len(case.location)] == case.location and error["type"] == case.invalid.error
                for error in body["detail"]
            )
            seen = response.headers["content-type"], set(body), found and validation_body(body)
            assert seen == expected
            assert db_snapshot() == before


def test_openapi_positive_and_contact(client, checked_response, monkeypatch):
    """正常な最大値・旧入力互換性と連絡先取得の明示条件・依存先障害を実HTTPの応答・ヘッダー・副作用で照合する。"""
    from importlib import import_module

    from packages.backend.src import directory

    project, url, revision = contract_fixture(client)
    identifier = revision["id"]
    name = "字" * 200
    expected = ("manager", name, "表示", 1)
    with checked_response(
        "profile-padded-max",
        "/api/profile",
        json={"name": " " + name + " ", "display_name": " 表示 ", "expected": 0},
    ) as response:
        body = response.json()
        seen = body["id"], body["name"], body["display_name"], body["generation"]
        assert seen == expected
    profile = body
    module = import_module("packages.backend.src.api")
    monkeypatch.setattr(module, "jwt_claims", lambda request: {"username": "synthetic-subject"})
    address = "contract@example.invalid"
    requests = []
    provider = {"subject": "manager", "contact": address}

    def directory_call(data, unavailable):
        requests.append(data)
        return provider

    monkeypatch.setattr(directory, "directory_request", directory_call)
    before = db_snapshot()
    expected = (profile, "private, no-store", [])
    with checked_response("contact-false", "/api/profile", params={"contact": False}) as response:
        seen = response.json(), response.headers["cache-control"], requests
        assert seen == expected
    expected = (
        profile | {"contact_status": "確認済み", "verified_contact": address},
        "private, no-store",
        [{"operation": "verified_contact", "username": "synthetic-subject", "subject": "manager"}],
    )
    with checked_response("contact-true", "/api/profile", params={"contact": True}) as response:
        seen = response.json(), response.headers["cache-control"], requests
        assert seen == expected
    provider["subject"] = "other-person"
    expected = ("application/json", {"detail": "確認済みの連絡先を取得できません。"}, False)
    with checked_response("contact-unavailable", "/api/profile", params={"contact": True}) as response:
        seen = response.headers["content-type"], response.json(), address in response.text
        assert seen == expected
        assert db_snapshot() == before

    for key, enabled, expected in (
        ("identity-catalog-true", True, ("manager", True)),
        ("identity-catalog-false", False, ("manager", None)),
    ):
        with checked_response(key, "/api/me", params={"catalog": enabled}) as response:
            body = response.json()
            seen = body["subject"], body.get("catalog_paging")
            assert seen == expected
    expected = (0, 0, [], [(identifier, revision["published"])])
    with checked_response(
        "catalog-zero-maxrefs",
        "/api/catalog",
        params=[("number", 0), *(("references", identifier) for _ in range(200))],
    ) as response:
        body = response.json()
        seen = (
            body["number"],
            body["total"],
            body["rows"],
            [(row["id"], row["revision"]) for row in body["permitted"]],
        )
        assert seen == expected
    expected = (1, 1, [identifier])
    with checked_response("catalog-page-max", "/api/catalog", params={"number": 99999999}) as response:
        body = response.json()
        seen = body["number"], body["total"], [row["id"] for row in body["rows"]]
        assert seen == expected
    expected = [identifier]
    with checked_response(
        "document-filter", "/api/documents", params={"document": identifier, "workspace": True}
    ) as response:
        seen = [row["id"] for row in response.json()]
        assert seen == expected
    expected = (revision["published"], identifier, project)
    with checked_response("workspace-true", url, params={"workspace": True}) as response:
        body = response.json()
        seen = body["id"], body["settings"]["id"], body["settings"]["project"]
        assert seen == expected
    original = client.get(url)
    assert original.status_code == 200
    expected = []
    with checked_response("favorite-empty", "/api/shelf", params={"kind": "お気に入り"}) as response:
        seen = response.json()
        assert seen == expected
    expected = [identifier]
    with checked_response("recent-read", "/api/shelf", params={"kind": "最近"}) as response:
        seen = [row["id"] for row in response.json()]
        assert seen == expected
    from packages.database.src.store import transaction

    # 合成された通知対象は公開済みのこの文書だけ。
    with transaction(write=True) as db:
        if db.get("notice", revision["published"]) is None:
            db.put("notice", {"id": revision["published"]})
    for key, limit in (("notice-min", 1), ("notice-max", 100)):
        with checked_response(key, "/api/notices", params={"limit": limit}) as response:
            seen = [row["id"] for row in response.json()]
            assert seen == expected

    unpadded = client.post("/api/search", json={"query": "本文"})
    assert unpadded.status_code == 200
    assert any(
        row["document"] == identifier and row["revision"] == revision["published"] for row in unpadded.json()
    )
    expected = unpadded.json()
    with checked_response("search-padded", "/api/search", json={"query": " 本文 "}) as response:
        seen = response.json()
        assert seen == expected


def test_openapi_missing_target_and_preview(client, checked_response):
    """不存在の対象・参照先の404と古い世代の承認試行409を全保存行の不変・訂正後の正常な応答まで照合する。"""
    from copy import deepcopy

    from packages.tools.testing.body_contract import SAMPLES
    from packages.tools.testing.request_contract import MISSING_TARGETS, ROUTES, operation_key

    project, url, revision = contract_fixture(client)
    missing = "f" * 32
    models = {(method, path): model for method, path, model in ROUTES}
    before = db_snapshot()
    expected = ("application/json", {"detail": "対象が見つかりません。"})
    for method, path in MISSING_TARGETS:
        model = models[method, path]
        command = deepcopy(SAMPLES[model]) if model else None
        if path == "/api/groups":
            command["parent"] = missing
        elif path in {"/api/documents", "/api/rules"}:
            command["project"] = missing
        elif path in {"/api/bulletins", "/api/organization-changes/preview"}:
            command["target"] = missing
        elif path == "/api/organization-changes":
            command["change"]["target"] = missing
        options = {"json": command} if model else {}
        with checked_response(
            operation_key(method, path, 404), path.replace("{key}", missing), **options
        ) as response:
            seen = response.headers["content-type"], response.json()
            assert seen == expected
            assert db_snapshot() == before

    command = {"applicant": "manager", "settings": {"project": project, "expected": revision["sequence"] - 1}}
    expected = ("application/json", {"detail": "文書の設定が更新されています。"})
    with checked_response("stale-preview", url + "/approval-preview", json=command) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert db_snapshot() == before
    command["settings"]["expected"] = revision["sequence"]
    expected = ([], [], True, True)
    with checked_response("current-preview", url + "/approval-preview", json=command) as response:
        plan = response.json()["candidate"]
        seen = plan["publication"], plan["access"], plan["audience"], plan["editor"]
        assert seen == expected
        assert db_snapshot() == before


def test_openapi_browser_proof_boundaries(client, request, http_assertions):
    """同じ合成本人の認証クレームでも、ブラウザー証明不足・別トークンの証明は全操作で拒否する。

    Gatewayが検証済みとする合成クレームだけをASGI入口に設定し、製品のprincipalを差し替えない。
    CognitoによるJWT署名そのものの検証をこの試験で行ったとはみなさない。
    """
    from fastapi.testclient import TestClient

    from packages.backend.src.browser_session import COOKIE, proof
    from packages.database.src.store import transaction
    from packages.tools.testing.body_contract import SAMPLES
    from packages.tools.testing.http_trace import ALL_BROWSER_PROOF, CASE_OPERATIONS, observe
    from packages.tools.testing.request_contract import ROUTES, operation_key, route_inventory

    route_inventory(app.openapi())
    actor = "proof-contract"
    token = "synthetic-access-for-proof"
    bearer = {"Authorization": "Bearer " + token}
    matched = bearer | {"Cookie": COOKIE + "=" + proof(token)}
    wrong = bearer | {"Cookie": COOKIE + "=" + proof("synthetic-other-access")}
    with transaction(write=True) as db:
        db.put("profile", {"id": actor, "name": "合成名", "display_name": "合成表示", "generation": 1})

    async def gateway(scope, receive, send):
        if scope["type"] == "http":
            scope["aws.event"] = {
                "requestContext": {
                    "authorizer": {
                        "jwt": {"claims": {"sub": actor, "token_use": "access", "cognito:groups": '["admins"]'}}
                    }
                }
            }
        await app(scope, receive, send)

    properties = request.node.user_properties
    operations = CASE_OPERATIONS[ALL_BROWSER_PROOF]
    with TestClient(observe(gateway, properties)) as transport:
        number = len(properties)
        response = transport.get("/api/profile", headers=matched)
        (recorded,) = [value for name, value in properties[number:] if name == "http_trace"]
        operation = operations["valid-browser-proof"]
        observed_status = response.status_code
        expected = actor, "合成名", 1
        with http_assertions("valid-browser-proof", operation, recorded):
            assert observed_status == operation.route[2]
            body = response.json()
            seen = body["id"], body["name"], body["generation"]
            assert seen == expected
        before = db_snapshot()
        expected = ("application/json", {"detail": "再度ログインしてください。"}, False, False)
        for method, path, model in ROUTES:
            options = {"json": SAMPLES[model]} if model else {}
            concrete = path.replace("{key}", "a" * 32).replace("{trace}", "00000000-0000-4000-8000-000000000001")
            concrete = concrete.replace("{name}", "file.txt")
            for case, headers in (("missing-cookie", bearer), ("mismatched-cookie", wrong)):
                number = len(properties)
                response = transport.request(method, concrete, headers=headers, **options)
                (recorded,) = [value for name, value in properties[number:] if name == "http_trace"]
                key = operation_key(method, path, 401) + ":" + case
                operation = operations[key]
                observed_status = response.status_code
                with http_assertions(key, operation, recorded):
                    assert observed_status == operation.route[2]
                    seen = (
                        response.headers["content-type"],
                        response.json(),
                        "set-cookie" in response.headers,
                        "content-disposition" in response.headers,
                    )
                    assert seen == expected
                    assert db_snapshot() == before


def test_http_envelope_contract(client, checked_response, monkeypatch, tmp_path, expected_error):
    """各HTTP操作の認証と本文外形の不正を区別し、拒否で確定行・物体・応答ヘッダーを変更しない。"""
    import hashlib
    import json

    from packages.tools.testing.body_contract import SAMPLES
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, ENVELOPE_CONTRACT
    from packages.tools.testing.request_contract import ENVELOPE_VARIANTS, ROUTES, operation_key, route_inventory

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)
    specification = app.openapi()
    route_inventory(specification)

    def snapshot():
        return db_snapshot(), {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").glob("*")
            if file.is_file()
        }

    def concrete(path):
        return (
            path.replace("{key}", "a" * 32)
            .replace("{revision}", "b" * 32)
            .replace("{trace}", "00000000-0000-4000-8000-000000000001")
            .replace("{name}", "fixture.txt")
        )

    def headers(response):
        return response.headers["content-type"], not any(
            name in response.headers for name in ("set-cookie", "location", "content-disposition")
        )

    # すでに保存された文書と物体のある状態で拒否検査を行う。空DBでは副作用の漏れを見逃す。
    contract_fixture(client)
    initial = snapshot()
    assert initial[0] and initial[1]
    app.dependency_overrides.pop(principal, None)
    before = snapshot()
    expected = (("application/json", True), {"detail": "ログインが必要です。"})
    for method, path, model in ROUTES:
        options = {"json": SAMPLES[model]} if model else {}
        with checked_response(
            operation_key(method, path, 401) + ":anonymous", concrete(path), **options
        ) as response:
            seen = headers(response), response.json()
            assert seen == expected
            assert snapshot() == before

    app.dependency_overrides[principal] = lambda: ("manager", False, True)
    variants = {
        "missing": {"headers": {"Content-Type": "application/json"}},
        "json-null": {"headers": {"Content-Type": "application/json"}, "content": "null"},
        "json-array": {"headers": {"Content-Type": "application/json"}, "content": "[]"},
        "malformed-json": {"headers": {"Content-Type": "application/json"}, "content": '{"title":'},
        "plain-text": {"headers": {"Content-Type": "text/plain"}, "content": "{}"},
        "no-content-type": {"content": "{}"},
    }
    assert set(variants) == set(ENVELOPE_VARIANTS)
    for method, path, model in ROUTES:
        if not model:
            continue
        assert specification["paths"][path][method.lower()]["requestBody"]["required"] is True
        for name, options in variants.items():
            expected = ("application/json", True), {"detail"}, ENVELOPE_VARIANTS[name], True
            with checked_response(
                operation_key(method, path, 422) + ":" + name, concrete(path), **options
            ) as response:
                result = response.json()
                detail = result["detail"]
                seen = (
                    headers(response),
                    set(result),
                    detail[0]["type"],
                    len(detail) == 1 and detail[0]["loc"][0] == "body",
                )
                assert seen == expected
                assert snapshot() == before

    # 既存のapplication/json呼出と明示UTF-8 JSONの双方を入口から保存し、既存下書き等は更新しない。
    profile = "/api/profile"
    for generation, key, options in (
        (0, "legacy-profile-json", {"headers": {"Content-Type": "application/json"}}),
        (1, "explicit-profile-json", {"headers": {"Content-Type": "application/json; charset=utf-8"}}),
    ):
        expected = ("application/json", True), "契約保存", generation + 1
        body = {"name": "契約保存", "display_name": "契約表示", "expected": generation}
        with checked_response(
            key, profile, content=json.dumps(body, ensure_ascii=False).encode(), **options
        ) as response:
            seen = headers(response), response.json()["name"], response.json()["generation"]
            assert seen == expected
        result = client.get(profile).json()
        assert (result["name"], result["generation"]) == ("契約保存", generation + 1)
    changed = snapshot()
    assert changed[1] == before[1]
    original_rows = {(r[0], r[1]): r for r in before[0]}
    current_rows = {(r[0], r[1]): r for r in changed[0]}
    assert {
        key
        for key in original_rows.keys() | current_rows.keys()
        if original_rows.get(key) != current_rows.get(key)
    } == {
        ("profile", "manager"),
    }
    with monkeypatch.context() as local:
        baseline = CASE_OPERATIONS[ENVELOPE_CONTRACT]
        local.setitem(CASE_OPERATIONS, ENVELOPE_CONTRACT, dict(list(baseline.items())[1:]))
        with expected_error(ValueError, match="HTTP本文外形・媒体・認証の検査が未登録"):
            negative_operations(specification)


def test_sensitive_role_boundaries(client, checked_response, monkeypatch, tmp_path, expected_error):
    """同じ有効対象への主体別拒否を停止アカウントの共通拒否と区別し、秘匿応答と保存原本を確認する。"""
    import hashlib

    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, ROLE_BOUNDARY_CONTRACT
    from packages.tools.testing.request_contract import ROLE_BOUNDARIES

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)

    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def login(name, admin=False):
        actor[:] = [name, False, admin]

    def snapshot():
        return db_snapshot(), {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").glob("*")
            if file.is_file()
        }

    def success(method, path, body=None, status=200):
        result = client.request(method, path, **({"json": body} if body is not None else {}))
        assert result.status_code == status, result.text
        return result.json()

    department = success(
        "POST",
        "/api/groups",
        {"kind": "部署", "name": "合成部署", "leaders": ["owner"], "members": ["member"]},
        201,
    )
    project = success(
        "POST",
        "/api/groups",
        {
            "kind": "プロジェクト",
            "name": "合成担当",
            "parent": department["id"],
            "leaders": ["owner"],
            "members": ["member"],
        },
        201,
    )
    created = success("POST", "/api/documents", {"project": project["id"]}, 201)
    url = "/api/documents/" + created["id"]
    doc = success(
        "POST",
        url + "/revisions",
        {
            "expected": created["sequence"],
            "title": "合成版",
            "sections": [{"heading": "明細", "text": "合成根拠"}],
            "attachments": [{"name": "fixture.txt", "data": "YWJj"}],
        },
        201,
    )
    rule = success("POST", "/api/rules", {"project": project["id"], "title": "合成規程", "checks": ["観点"]}, 201)
    login("member")
    member_rule = success(
        "POST", "/api/rules", {"project": project["id"], "title": "確認規程", "checks": ["観点"]}, 201
    )
    login("owner", True)
    approved = success("POST", "/api/rules/" + member_rule["id"] + "/approve")
    assert approved["approved_by"] == "owner"
    review = success("POST", "/api/rules/" + member_rule["id"] + "/reviews", {"facts": []}, 201)
    policy = success("GET", "/api/approval-policy")
    published_before = success("GET", url)
    assert published_before["id"] == doc["published"]
    before = snapshot()
    assert before[0] and before[1]

    settings = {"project": project["id"], "expected": doc["sequence"], "viewers": [department["id"]]}
    change_group = {
        "kind": "プロジェクト",
        "name": "変更不可",
        "parent": department["id"],
        "leaders": ["owner"],
        "members": ["member"],
        "expected": project["generation"],
    }
    rule_input = {"project": project["id"], "title": "拒否規程", "checks": ["観点"]}
    cases = (
        ("nonadmin-policy-read", "member", False, "/api/approval-policy", None),
        (
            "nonadmin-policy-write",
            "member",
            False,
            "/api/approval-policy",
            {"expected": policy["generation"], "steps": [], "access_steps": []},
        ),
        (
            "outside-parent-create",
            "outside",
            False,
            "/api/groups",
            {"kind": "プロジェクト", "name": "拒否担当", "parent": department["id"], "leaders": ["outside"]},
        ),
        ("member-group-edit", "member", False, "/api/groups/" + project["id"], change_group),
        ("outside-document-create", "outside", False, "/api/documents", {"project": project["id"]}),
        ("admin-not-member-create", "outside-admin", True, "/api/documents", {"project": project["id"]}),
        ("outside-document-settings", "outside", False, url + "/settings", settings),
        ("member-document-settings", "member", False, url + "/settings", settings),
        (
            "member-approval-preview",
            "member",
            False,
            url + "/approval-preview",
            {"applicant": "member", "settings": settings},
        ),
        (
            "owner-other-applicant-preview",
            "owner",
            False,
            url + "/approval-preview",
            {"applicant": "member", "settings": settings},
        ),
        (
            "outside-publication-control",
            "outside",
            False,
            url + "/publication",
            {"action": "掲載停止", "expected": doc["sequence"]},
        ),
        (
            "member-publication-control",
            "member",
            False,
            url + "/publication",
            {"action": "掲載停止", "expected": doc["sequence"]},
        ),
        ("outside-rule-create", "outside", False, "/api/rules", rule_input),
        ("leader-self-approve", "owner", True, "/api/rules/" + rule["id"] + "/approve", None),
        ("member-rule-approve", "member", False, "/api/rules/" + rule["id"] + "/approve", None),
        ("member-rule-evaluate", "member", False, "/api/rules/" + member_rule["id"] + "/reviews", {"facts": []}),
        ("leader-unapproved-evaluate", "owner", True, "/api/rules/" + rule["id"] + "/reviews", {"facts": []}),
        ("outside-review-replay", "outside", False, "/api/reviews/" + review["id"], None),
        ("outside-roster-hidden", "outside", False, "/api/groups/" + project["id"] + "/members", None),
        ("absent-roster-hidden", "outside", False, "/api/groups/" + "f" * 32 + "/members", None),
    )
    assert tuple(item[0] for item in cases) == tuple(ROLE_BOUNDARIES)
    for key, name, admin, path, body in cases:
        login(name, admin)
        reason = (
            "所属一覧が見つかりません。"
            if key.endswith("roster-hidden")
            else "管理者権限が必要です。"
            if key == "nonadmin-policy-read"
            else "この操作を行う権限がありません。"
        )
        expected = ("application/json", {"detail": reason}, False, False, False)
        with checked_response(key, path, **({"json": body} if body is not None else {})) as response:
            seen = (
                response.headers["content-type"],
                response.json(),
                "set-cookie" in response.headers,
                "location" in response.headers,
                "content-disposition" in response.headers,
            )
            assert seen == expected
            assert snapshot() == before
    login("owner", True)
    assert success("GET", "/api/approval-policy") == policy
    assert success("GET", "/api/reviews/" + review["id"])["id"] == review["id"]
    assert success("GET", url) == published_before
    with monkeypatch.context() as local:
        original = CASE_OPERATIONS[ROLE_BOUNDARY_CONTRACT]
        local.setitem(
            CASE_OPERATIONS,
            ROLE_BOUNDARY_CONTRACT,
            {k: v for k, v in original.items() if k != "member-document-settings"},
        )
        with expected_error(ValueError, match="主体別権限拒否・秘匿の検査が未登録"):
            negative_operations(app.openapi())
