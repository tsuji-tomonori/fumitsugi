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
    return re.sub(r"\{[^}]+\}", "example", path.replace("{revision}", "a" * 32))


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
        forbidden = "unexpected_keyword_argument" if path == "/api/documents/{key}/office" else "extra_forbidden"
        known = validation_body(body) and any(
            error["loc"] == ["body", "unexpected"] and error["type"] == forbidden for error in body["detail"]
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
    with checked_response("valid-archive", url + "/versions/" + revision["published"]) as response:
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

    module = import_module("packages.backend.src.authentication")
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
    module = import_module("packages.backend.src.apis.profiles")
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


def test_native_workbook_http_boundaries(client, checked_response, monkeypatch):
    """表計算の型付き値・書式・正規化容量の正負境界を公開と本人下書きの両HTTPで照合する。"""
    import json
    from copy import deepcopy

    from packages.backend.src.spreadsheet import Workbook
    from packages.tools.testing.body_contract import NATIVE_STYLE_ERRORS, NATIVE_VALUE_ERRORS
    from packages.tools.testing.request_contract import validation_body

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    _, url, published = contract_fixture(client)
    identifier = published["id"]
    table_id = identifier + "/contract"
    marker = "<!--表計算:" + table_id + "-->"
    values = [
        {"kind": "blank", "value": None},
        {"kind": "text", "value": "😀" * 8000},
        {"kind": "number", "value": 10**15},
        {"kind": "number", "value": -(10**15)},
        {"kind": "boolean", "value": True},
        {"kind": "date", "value": "20240229"},
        {"kind": "time", "value": "23:59"},
        {"kind": "datetime", "value": "2024-02-29T23:59"},
        {"kind": "error", "value": "#REF!"},
    ]

    def book(inputs):
        return {
            "format_version": 1,
            "document": identifier,
            "tables": [
                {
                    "id": table_id,
                    "name": "境界",
                    "sheets": [
                        {
                            "id": "sheet",
                            "name": "型",
                            "rows": [{"id": "r1"}],
                            "columns": [{"id": "c" + str(i + 1)} for i in range(len(inputs))],
                            "cells": [
                                {"row": "r1", "column": "c" + str(i + 1), "input": value}
                                for i, value in enumerate(inputs)
                            ],
                        }
                    ],
                }
            ],
            "placements": [{"section": 1, "table": table_id}],
        }

    normal = book(values)
    normal["tables"][0]["sheets"][0]["cells"][1]["style"] = {"font_size": 8, "orientation": "horizontal"}
    normal["tables"][0]["sheets"][0]["cells"][2]["style"] = {"font_size": 40, "orientation": "vertical"}

    # 独立したJSONバイト計算で正規化後ちょうど500,000バイトを構成する。
    # 素のJSONでなく、全既定値を含む現在の正常形から算出する。
    maximum = Workbook.model_validate(book([{"kind": "text", "value": ""}] * 64)).model_dump()

    def size(data):
        return len(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))

    cells = maximum["tables"][0]["sheets"][0]["cells"]
    remainder = 500000 - size(maximum)
    for cell in cells:
        count = min(8000, remainder)
        cell["input"]["value"] = "a" * count
        remainder -= count
    assert remainder == 0 and size(maximum) == 500000
    oversized = deepcopy(maximum)
    available = next(
        cell for cell in oversized["tables"][0]["sheets"][0]["cells"] if len(cell["input"]["value"]) < 8000
    )
    available["input"]["value"] += "x"
    assert size(oversized) == 500001

    def payload(data, sequence, mode, generation=0):
        item = {"title": "表計算のHTTP境界", "expected": sequence, "spreadsheet": data}
        if mode == "publication":
            return item | {"sections": [{"heading": "概要", "text": marker}]}
        return item | {"generation": generation, "text": "## 概要\n" + marker}

    before = db_snapshot()
    for mode, target in (("publication", url + "/revisions"), ("personal-draft", url + "/personal-draft")):
        for case, value in (
            *NATIVE_VALUE_ERRORS.items(),
            *NATIVE_STYLE_ERRORS.items(),
            ("normalized-byte-over", None),
        ):
            invalid = deepcopy(normal)
            first = invalid["tables"][0]["sheets"][0]["cells"][0]
            if case in NATIVE_VALUE_ERRORS:
                first["input"] = value
                field = "input"
            elif case in NATIVE_STYLE_ERRORS:
                first["style"] = value
                field = "style"
            else:
                invalid = oversized
                field = None
            expected = ("application/json", {"detail"}, True)
            with checked_response(
                mode + "-" + case, target, json=payload(invalid, published["sequence"], mode)
            ) as response:
                body = response.json()
                errors = body["detail"]
                if field:
                    prefix = ["body", "spreadsheet", "tables", 0, "sheets", 0, "cells", 0, field]
                    matched = any(item["loc"][: len(prefix)] == prefix for item in errors)
                else:
                    matched = any(
                        item["loc"] == ["body", "spreadsheet"] and "500 KB" in item["msg"] for item in errors
                    )
                seen = response.headers["content-type"], set(body), validation_body(body) and matched
                assert seen == expected
                assert db_snapshot() == before

    sequence = published["sequence"]
    # #199: error型そのものは契約上有効だが、新規公開は未解決セルを拒否する。
    # 旧値を消さず下書き正常例に残し、公開では訂正後の8型を保持する。
    expected = ("application/json", True, True)
    with checked_response(
        "publication-typed-error", url + "/revisions", json=payload(normal, sequence, "publication")
    ) as response:
        seen = (
            response.headers["content-type"],
            "#REF!" in response.json()["detail"],
            "I1" in response.json()["detail"],
        )
        assert seen == expected
        assert db_snapshot() == before
    corrected = deepcopy(normal)
    corrected_value = {"kind": "text", "value": "訂正"}
    corrected["tables"][0]["sheets"][0]["cells"][-1]["input"] = corrected_value
    expected = (identifier, sequence + 1, True)
    with checked_response(
        "typed-publication", url + "/revisions", json=payload(corrected, sequence, "publication")
    ) as response:
        recorded = response.json()
        seen = recorded["id"], recorded["sequence"], bool(recorded["published"])
        assert seen == expected
    sequence = recorded["sequence"]
    expected = (values[:-1] + [corrected_value], 8, 40)
    with checked_response("typed-publication-read", url) as response:
        rows = response.json()["spreadsheet"]["tables"][0]["sheets"][0]["cells"]
        seen = [row["input"] for row in rows], rows[1]["style"]["font_size"], rows[2]["style"]["font_size"]
        assert seen == expected

    expected = ("表計算のHTTP境界", 1)
    with checked_response(
        "typed-personal-draft", url + "/personal-draft", json=payload(normal, sequence, "personal-draft")
    ) as response:
        draft = response.json()
        seen = draft["title"], draft["generation"]
        assert seen == expected
    expected = (values, 8, 40)
    with checked_response("typed-personal-draft-read", url + "/personal-draft") as response:
        rows = response.json()["draft"]["spreadsheet"]["tables"][0]["sheets"][0]["cells"]
        seen = [row["input"] for row in rows], rows[1]["style"]["font_size"], rows[2]["style"]["font_size"]
        assert seen == expected

    expected = ("表計算のHTTP境界", 2)
    with checked_response(
        "max-personal-draft", url + "/personal-draft", json=payload(maximum, sequence, "personal-draft", 1)
    ) as response:
        draft = response.json()
        seen = draft["title"], draft["generation"]
        assert seen == expected
    expected = (500000, maximum)
    with checked_response("max-personal-draft-read", url + "/personal-draft") as response:
        saved = response.json()["draft"]["spreadsheet"]
        seen = size(saved), saved
        assert seen == expected
    expected = (identifier, sequence + 1, True)
    with checked_response(
        "max-publication", url + "/revisions", json=payload(maximum, sequence, "publication")
    ) as response:
        recorded = response.json()
        seen = recorded["id"], recorded["sequence"], bool(recorded["published"])
        assert seen == expected
    expected = (500000, maximum)
    with checked_response("max-publication-read", url) as response:
        saved = response.json()["spreadsheet"]
        seen = size(saved), saved
        assert seen == expected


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
            concrete = concrete.replace("{name}", "file.txt").replace("{revision}", "b" * 32)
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


def test_archive_http_boundaries(client, checked_response, monkeypatch, tmp_path, expected_error):
    """編集者の固定公開履歴と拒否時の確定行・版資材を照合し、派生証跡を再取得時にも確認する。"""
    import hashlib
    import sqlite3
    from copy import deepcopy

    from packages.backend.src import spreadsheet
    from packages.backend.src.responses.documents import ArchivedVersion
    from packages.database.src import store
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import ARCHIVE_CONTRACT, CASE_OPERATIONS
    from packages.tools.testing.request_contract import archive_response_contract, validation_body
    from tests.test_native_spreadsheets import approve, create, login, managed_workbook, payload, submit, view

    for name in ("BODY_BUCKET", "QUEUE_URL", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    with sqlite3.connect(tmp_path / "wiki.db") as db:
        db.execute("PRAGMA journal_mode=WAL")
    login("owner")
    doc = create(client, restricted=True)
    first = submit(client, doc, payload(doc, managed_workbook(doc["id"])))
    assert first.status_code == 201
    published = approve(client, first.json())
    version = published["published"]
    old = view(client, published).json()
    second = submit(client, published, payload(published, managed_workbook(doc["id"], 2500)))
    assert second.status_code == 201
    pending = second.json()["draft"]
    other_doc = create(client, approval=False)
    other = submit(client, other_doc, payload(other_doc))
    assert other.status_code == 201
    other_version = other.json()["published"]
    url = f"/api/documents/{doc['id']}/versions/"
    ignored_audit = set()

    def archive_snapshot():
        rows = [row for row in db_snapshot() if (row[0], row[1]) not in ignored_audit]
        files = {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").iterdir()
            if file.is_file()
        }
        return rows, files

    before = archive_snapshot()
    with store.transaction() as db:
        existing_audit = {row["id"] for row in db.rows("audit")}
        rev = db.get("rev", version)
    expected = (
        {
            key: old[key]
            for key in ("id", "document", "title", "author", "created", "number", "sections", "spreadsheet")
        },
        [("公開履歴閲覧", doc["id"], version, "owner")],
        True,
    )
    with checked_response("archive-native", url + version) as response:
        body = response.json()
        ArchivedVersion.model_validate(body)
        indexed = False
        with store.transaction() as db:
            added = [row for row in db.rows("audit") if row["id"] not in existing_audit]
            if len(added) == 1:
                item = added[0]
                index = item["trace"].replace("-", "") + "/" + item["id"].removeprefix("y/")
                indexed = db.get("audit-trace", index) == {"id": index, "event": item["id"]}
                ignored_audit = {("audit", item["id"]), ("audit-trace", index)}
        seen = body, [(row["kind"], row["document"], row["revision"], row["actor"]) for row in added], indexed
        assert seen == expected
        assert archive_snapshot() == before

    ignored_audit = set()
    before = archive_snapshot()
    login("reader")
    expected = ("application/json", {"detail": "公開履歴の閲覧権限がありません。"})
    with checked_response("archive-reader", url + version) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert archive_snapshot() == before
    login("owner")
    for key, target, message in (
        ("archive-missing-document", f"/api/documents/{'f' * 32}/versions/{version}", "文書が見つかりません。"),
        ("archive-missing-version", url + "f" * 32, "公開した版が見つかりません。"),
        ("archive-other-document", url + other_version, "公開した版が見つかりません。"),
        ("archive-pending-version", url + pending, "公開した版が見つかりません。"),
    ):
        expected = ("application/json", {"detail": message})
        with checked_response(key, target) as response:
            seen = response.headers["content-type"], response.json()
            assert seen == expected
            assert archive_snapshot() == before

    expected = ("application/json", True, [(["path", "revision"], "string_pattern_mismatch")])
    with checked_response("archive-invalid-revision", url + "short") as response:
        body = response.json()
        seen = (
            response.headers["content-type"],
            validation_body(body),
            [(e["loc"], e["type"]) for e in body["detail"]],
        )
        assert seen == expected
        assert archive_snapshot() == before

    marker = deepcopy(rev["native_derivation"])
    with store.transaction(write=True) as db:
        saved = db.get("rev", version)
        db.put("rev", saved | {"native_derivation": marker | {"digest": "0" * 64}})
    before = archive_snapshot()
    expected = ("application/json", {"detail": "派生結果の版証跡が一致しません。"})
    with checked_response("archive-corrupt-derivation", url + version) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert archive_snapshot() == before
    with store.transaction(write=True) as db:
        saved = db.get("rev", version)
        db.put("rev", saved | {"native_derivation": marker})

    original = spreadsheet.load_body

    def changed_digest(objects, requested):
        nonlocal before
        body = original(objects, requested)
        if requested == version:
            with store.transaction(write=True) as db:
                saved = db.get("rev", version)
                db.put("rev", saved | {"native_derivation": marker | {"digest": "0" * 64}})
            before = archive_snapshot()
        return body

    monkeypatch.setattr(spreadsheet, "load_body", changed_digest)
    expected = ("application/json", {"detail": "公開履歴の版を再取得してください。"})
    with checked_response("archive-digest-changed", url + version) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert archive_snapshot() == before
    with store.transaction(write=True) as db:
        saved = db.get("rev", version)
        db.put("rev", saved | {"native_derivation": marker})

    def revoked_editor(objects, requested):
        nonlocal before
        body = original(objects, requested)
        if requested == version:
            with store.transaction(write=True) as db:
                group = db.get("group", doc["project"])
                db.put("group", group | {"members": []})
            before = archive_snapshot()
        return body

    login("editor")
    monkeypatch.setattr(spreadsheet, "load_body", revoked_editor)
    expected = ("application/json", {"detail": "公開履歴の閲覧権限がありません。"})
    with checked_response("archive-access-lost", url + version) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert archive_snapshot() == before

    # 応答を本文の指紋と混同せず、必要な旧版の形状・差分項目の変更を拒否する。
    spec = app.openapi()
    archive_response_contract(spec)
    for shape, field in (("ArchivedVersion", "sections"), ("PublicationComparison", "spreadsheet_changes")):
        changed = deepcopy(spec)
        changed["components"]["schemas"][shape]["required"].remove(field)
        with expected_error(ValueError, match="公開履歴・審査差分の応答形状"):
            archive_response_contract(changed)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            ARCHIVE_CONTRACT,
            {key: op for key, op in CASE_OPERATIONS[ARCHIVE_CONTRACT].items() if key != "archive-digest-changed"},
        )
        with expected_error(ValueError, match="公開履歴の権限・版・派生証跡のHTTP検査が未登録"):
            negative_operations(spec)


def test_native_citation_response_contract(client, checked_response, tmp_path, monkeypatch, expected_error):
    """旧本文のキー集合を変えず、表の固定版の引用位置・監査・失効時の不変性を確認する。"""
    import hashlib
    import json
    from copy import deepcopy

    from packages.backend.src import worker
    from packages.database.src import store
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, CITATION_CONTRACT
    from packages.tools.testing.request_contract import citation_response_contract
    from tests.test_native_evidence import submit_native
    from tests.test_native_spreadsheets import create, login, payload, submit

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setattr(worker, "vectors", lambda texts, prefix: [])
    login("owner")
    legacy = create(client, approval=False)
    result = submit(client, legacy, payload(legacy) | {"title": "旧引用資料"})
    assert result.status_code == 201
    legacy = result.json()
    native = submit_native(client, create(client, approval=False), 3500, "北支店の旅費")
    worker.process(legacy["published"])
    worker.process(native["published"])
    login("reader")
    with store.transaction() as db:
        legacy_number = db.get("rev", legacy["published"])["number"]
        native_number = db.get("rev", native["published"])["number"]
    legacy_hit = {
        "document": legacy["id"],
        "revision": legacy["published"],
        "number": legacy_number,
        "title": "旧引用資料",
        "section": 1,
        "heading": "明細",
        "text": "旧版本文",
    }
    native_position = {
        "kind": "cell",
        "table": native["id"] + "/one",
        "sheet": "sheet",
        "range": "B2",
        "row": 1,
        "column": 1,
    }
    native_hit = {
        "document": native["id"],
        "revision": native["published"],
        "number": native_number,
        "title": "北支店の旅費",
        "section": 1,
        "heading": "明細",
        "text": "旅費明細 / 4月 / 3.5 / 支給額 B2: ¥3,500",
        "native": native_position,
    }
    ignored = set()

    def citation_snapshot():
        rows = [row for row in db_snapshot() if (row[0], row[1]) not in ignored]
        files = {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").iterdir()
            if file.is_file()
        }
        return rows, files

    for name, document, query, hit in (
        ("legacy", legacy, "旧版本文", legacy_hit),
        ("native", native, "支給額 B2", native_hit),
    ):
        ignored = set()
        before = citation_snapshot()
        expected = True, True, True
        with checked_response(name + "-search", "/api/search", json={"query": query}) as response:
            hits = response.json()
            seen = (
                hit in hits,
                "_native_stamp" not in json.dumps(hits),
                all(row["revision"] == document["published"] for row in hits if row["document"] == document["id"]),
            )
            assert seen == expected, json.dumps([name, hits, hit], ensure_ascii=False)
            assert citation_snapshot() == before
        before = citation_snapshot()
        with store.transaction() as db:
            prior = {row["id"] for row in db.rows("audit")}
        expected = ("引用", [hit], True, True, True)
        with checked_response(
            name + "-answer", "/api/answers", json={"query": query, "document": document["id"]}
        ) as response:
            answer = response.json()
            with store.transaction() as db:
                events = [row for row in db.rows("audit") if row["id"] not in prior]
                indexed = False
                if len(events) == 1:
                    event = events[0]
                    index = event["trace"].replace("-", "") + "/" + event["id"].removeprefix("y/")
                    indexed = (
                        db.get("audit-trace", index) == {"id": index, "event": event["id"]}
                        and event["kind"] == "回答参照"
                        and event["document"] == document["id"]
                        and event["revision"] == document["published"]
                        and event["section"] == 1
                        and event["actor"] == "reader"
                        and {k: v for k, v in event.get("native", {}).items() if v is not None}
                        == hit.get("native", {})
                    )
                    ignored = {("audit", event["id"]), ("audit-trace", index)}
            seen = (
                answer["status"],
                answer["citations"],
                "_native_stamp" not in json.dumps(answer),
                set(answer) == {"request_id", "inquiry_proof", "answer", "citations", "status"},
                indexed,
            )
            assert seen == expected
            assert citation_snapshot() == before

    login("owner")
    viewer = client.post("/api/groups", json={"kind": "部署", "name": "限定", "leaders": ["owner"]}).json()
    changed = client.put(
        "/api/documents/" + native["id"] + "/settings",
        json={
            "project": native["project"],
            "steps": native["steps"],
            "viewers": [viewer["id"]],
            "expected": native["sequence"],
        },
    )
    assert changed.status_code == 200
    login("reader")
    ignored = set()
    before = citation_snapshot()
    expected = True, True
    with checked_response("revoked-search", "/api/search", json={"query": "支給額 B2"}) as response:
        seen = all(row["document"] != native["id"] for row in response.json()), "3,500" not in response.text
        assert seen == expected
        assert citation_snapshot() == before
    expected = "根拠不足", [], True
    with checked_response(
        "revoked-answer", "/api/answers", json={"query": "支給額 B2", "document": native["id"]}
    ) as response:
        answer = response.json()
        seen = answer["status"], answer["citations"], "3,500" not in response.text
        assert seen == expected
        assert citation_snapshot() == before

    spec = app.openapi()
    citation_response_contract(spec)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["Citation"]["required"].append("native")
    with expected_error(ValueError, match="本文・表計算の引用応答形状"):
        citation_response_contract(changed)
    changed = deepcopy(spec)
    changed["components"]["schemas"]["NativeCitation"]["properties"]["row"]["type"] = "string"
    with expected_error(ValueError, match="本文・表計算の引用応答形状"):
        citation_response_contract(changed)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            CITATION_CONTRACT,
            {key: value for key, value in CASE_OPERATIONS[CITATION_CONTRACT].items() if key != "revoked-answer"},
        )
        with expected_error(ValueError, match="本文・表計算の引用互換・権限境界のHTTP検査が未登録"):
            negative_operations(spec)


def test_native_rule_http_boundaries(client, checked_response, monkeypatch, tmp_path, expected_error):
    """公開・個人下書きの入力規則・条件書式・保護範囲の偏りのない負例と最大値を実測する。"""
    import hashlib
    from copy import deepcopy

    from packages.backend.src.spreadsheet import Workbook
    from packages.tools.testing.body_contract import RULE_INVALID_CASES, RULE_POSITIVE_CASES, body_inventory
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, RULE_BODY_CONTRACT
    from packages.tools.testing.request_contract import validation_body

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    _, url, published = contract_fixture(client)
    identifier = published["id"]

    def area(r1=1, r2=1, c1=1, c2=1):
        return {
            "first_row": f"r{r1}",
            "last_row": f"r{r2}",
            "first_column": f"c{c1}",
            "last_column": f"c{c2}",
        }

    def blank_book(document):
        table = document + "/rules"
        return {
            "format_version": 1,
            "document": document,
            "tables": [
                {
                    "id": table,
                    "name": "規則境界",
                    "sheets": [
                        {
                            "id": "sheet",
                            "name": "明細",
                            "rows": [{"id": f"r{i}"} for i in range(1, 83)],
                            "columns": [{"id": f"c{i}"} for i in range(1, 101)],
                            "cells": [],
                        }
                    ],
                }
            ],
            "placements": [{"section": 1, "table": table}],
        }

    def value(kind, raw):
        return {"kind": kind, "value": raw}

    def listing(**changes):
        return {"id": "v", "range": area(), "kind": "list", "choices": [value("text", "選択")], **changes}

    def between(**changes):
        return {
            "id": "v",
            "range": area(),
            "kind": "integer",
            "minimum": value("number", 0),
            "maximum": value("number", 99),
            **changes,
        }

    def style(**changes):
        return {"id": "f", "range": area(), "kind": "blank", "foreground": "#112233", **changes}

    def lock(i, rect=None):
        return {"id": f"p{i}", "range": rect or area()}

    invalid_sheets = {
        "validation-empty-list": {"validation_rules": [listing(choices=[])]},
        "validation-list-over": {
            "validation_rules": [listing(choices=[value("text", str(i)) for i in range(101)])]
        },
        "validation-list-duplicate": {
            "validation_rules": [listing(choices=[value("number", 1), value("number", 1)])]
        },
        "validation-list-blank": {"validation_rules": [listing(choices=[value("blank", None)])]},
        "validation-list-error": {"validation_rules": [listing(choices=[value("error", "#REF!")])]},
        "validation-extra-minimum": {"validation_rules": [listing(minimum=value("number", 0))]},
        "validation-extra-formula": {"validation_rules": [listing(formula="=1=1")]},
        "validation-mode": {"validation_rules": [listing(mode="ignore")]},
        "validation-missing-maximum": {"validation_rules": [between(maximum=None)]},
        "validation-mismatched-type": {"validation_rules": [between(maximum=value("date", "2024-02-29"))]},
        "validation-reversed": {"validation_rules": [between(minimum=value("number", 100))]},
        "validation-integer-fraction": {"validation_rules": [between(minimum=value("number", 0.5))]},
        "validation-length-negative": {"validation_rules": [between(kind="length", minimum=value("number", -1))]},
        "validation-length-upper": {"validation_rules": [between(kind="length", maximum=value("number", 8001))]},
        "validation-formula-missing": {"validation_rules": [{"id": "v", "range": area(), "kind": "formula"}]},
        "validation-formula-clock": {
            "validation_rules": [{"id": "v", "range": area(), "kind": "formula", "formula": "=NOW()"}]
        },
        "validation-formula-over": {
            "validation_rules": [{"id": "v", "range": area(), "kind": "formula", "formula": "=" + "1" * 2000}]
        },
        "format-missing-value": {"format_rules": [style(kind="value")]},
        "format-blank-value": {"format_rules": [style(kind="value", value=value("blank", None))]},
        "format-error-value": {"format_rules": [style(kind="value", value=value("error", "#REF!"))]},
        "format-extra-value": {"format_rules": [style(value=value("number", 1))]},
        "format-extra-formula": {"format_rules": [style(formula="=1=1")]},
        "format-missing-style": {"format_rules": [style(foreground=None)]},
        "format-color": {"format_rules": [style(foreground="#123")]},
        "format-icon": {"format_rules": [style(icon="unsupported")]},
        "format-operator": {"format_rules": [style(kind="value", value=value("number", 1), operator="bad")]},
        "format-bar-type": {"format_rules": [style(bar=1)]},
        "format-formula-clock": {"format_rules": [style(kind="formula", formula="=TODAY()")]},
        "validation-count-over": {"validation_rules": [listing(id=f"v{i}") for i in range(21)]},
        "format-count-over": {"format_rules": [style(id=f"f{i}") for i in range(21)]},
        "protection-count-over": {"protections": [lock(i) for i in range(21)]},
        "removed-count-over": {"removed_rules": [f"old{i}" for i in range(101)]},
        "rule-id-conflict": {"validation_rules": [listing(id="p0")], "protections": [lock(0)]},
        "rule-id-reused": {"protections": [lock(0)], "removed_rules": ["p0"]},
        "scope-over": {"protections": [lock(0, area(1, 61, 1, 82))]},
        "total-scope-over": {"protections": [*[lock(i, area(1, 50, 1, 100)) for i in range(4)], lock(4)]},
        "scope-invalid-axis": {"protections": [lock(0, area(1, 83, 1, 1))]},
        "scope-reversed": {"protections": [lock(0, area(2, 1))]},
        "partial-merge": {"merges": [area(1, 1, 1, 2)], "protections": [lock(0)]},
    }
    assert tuple(invalid_sheets) == RULE_INVALID_CASES

    def snapshot():
        files = {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").iterdir()
            if file.is_file()
        }
        return db_snapshot(), files

    def command(book, sequence, mode):
        marker = "<!--表計算:" + book["tables"][0]["id"] + "-->"
        data = {"title": "規則境界", "expected": sequence, "spreadsheet": book}
        if mode == "publication":
            return data | {"sections": [{"heading": "明細", "text": marker}]}
        return data | {"generation": 0, "text": "## 明細\n" + marker}

    before = snapshot()
    expected = "application/json", True, True
    for mode, target in (("publication", url + "/revisions"), ("personal-draft", url + "/personal-draft")):
        for case, fields in invalid_sheets.items():
            invalid = blank_book(identifier)
            invalid["tables"][0]["sheets"][0].update(deepcopy(fields))
            with checked_response(
                mode + "-" + case, target, json=command(invalid, published["sequence"], mode)
            ) as response:
                body = response.json()
                errors = body.get("detail", [])
                prefix = ["body", "spreadsheet", "tables", 0, "sheets", 0]
                matched = validation_body(body) and any(error["loc"][: len(prefix)] == prefix for error in errors)
                seen = response.headers["content-type"], validation_body(body), matched
                assert seen == expected
                assert snapshot() == before

    positive = {
        "maximum-counts": {
            "validation_rules": [
                listing(
                    id=f"v{i}",
                    choices=[value("text", str(k)) for k in range(100)] if i == 0 else [value("number", i)],
                )
                for i in range(20)
            ],
            "format_rules": [style(id=f"f{i}") for i in range(20)],
            "protections": [lock(i) for i in range(20)],
        },
        "maximum-scope": {"protections": [lock(i, area(1, 50, 1, 100)) for i in range(4)]},
    }
    assert tuple(positive) == RULE_POSITIVE_CASES
    for case, fields in positive.items():
        _, target, current = contract_fixture(client)
        document = current["id"]
        book = blank_book(document)
        book["tables"][0]["sheets"][0].update(deepcopy(fields))
        normalized = Workbook.model_validate(book).model_dump()
        sequence = current["sequence"]
        expected = document, sequence + 1, True
        with checked_response(
            case + "-publication", target + "/revisions", json=command(book, sequence, "publication")
        ) as response:
            record = response.json()
            seen = record["id"], record["sequence"], bool(record["published"])
            assert seen == expected
        expected = normalized
        with checked_response(case + "-publication-read", target) as response:
            seen = response.json()["spreadsheet"]
            assert seen == expected
        expected = "規則境界", 1
        with checked_response(
            case + "-draft", target + "/personal-draft", json=command(book, record["sequence"], "personal-draft")
        ) as response:
            saved = response.json()
            seen = saved["title"], saved["generation"]
            assert seen == expected
        expected = normalized
        with checked_response(case + "-draft-read", target + "/personal-draft") as response:
            seen = response.json()["draft"]["spreadsheet"]
            assert seen == expected
        sheet = normalized["tables"][0]["sheets"][0]
        if case == "maximum-counts":
            assert tuple(len(sheet[x]) for x in ("validation_rules", "format_rules", "protections")) == (
                20,
                20,
                20,
            )
            assert len(sheet["validation_rules"][0]["choices"]) == 100
        else:
            assert len(sheet["protections"]) == 4
            assert all(rule["range"] == area(1, 50, 1, 100) for rule in sheet["protections"])

    specification = app.openapi()
    assert len(body_inventory(specification)) == 572
    altered = deepcopy(specification)
    altered["components"]["schemas"]["ValidationRule"]["allOf"].pop()
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_inventory(altered)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            RULE_BODY_CONTRACT,
            {
                key: value
                for key, value in CASE_OPERATIONS[RULE_BODY_CONTRACT].items()
                if key != "publication-scope-over"
            },
        )
        with expected_error(ValueError, match="表計算規則のHTTP検査が未登録"):
            negative_operations(specification)


def test_native_layout_http_boundaries(client, checked_response, monkeypatch, tmp_path, expected_error):
    """配置の入力境界、旧形式の保護、可視性と権限を公開・本人下書きの実HTTPで照合する。"""
    import hashlib
    from copy import deepcopy

    from packages.backend.src import worker
    from packages.backend.src.spreadsheet import Workbook
    from packages.tools.testing.body_contract import LAYOUT_INVALID_CASES, body_inventory
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, LAYOUT_BODY_CONTRACT
    from packages.tools.testing.request_contract import citation_response_contract, validation_body
    from tests.test_native_spreadsheets import create, login

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setattr(worker, "vectors", lambda texts, prefix: [])

    def sheet(i, name, text="可視資料", **extra):
        return {
            "id": f"s{i}",
            "name": name,
            "rows": [{"id": "r1"}],
            "columns": [{"id": "c1"}],
            "cells": [{"row": "r1", "column": "c1", "input": {"kind": "text", "value": text}}],
            **extra,
        }

    def book(document, **fields):
        table = document + "/layout"
        return {
            "format_version": 1,
            "document": document,
            "tables": [
                {
                    "id": table,
                    "name": "配置境界",
                    "sheets": [
                        sheet(1, "明細"),
                        sheet(2, "別紙", "非表示資料995817", hidden=True),
                    ],
                    "layout_version": 1,
                    "initial_sheet": "s1",
                    **fields,
                }
            ],
            "placements": [{"section": 1, "table": table}],
        }

    def snapshot():
        return db_snapshot(), {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").glob("*")
            if file.is_file()
        }

    def command(data, seq, mode, generation=0):
        marker = "<!--表計算:" + data["tables"][0]["id"] + "-->"
        values = {"title": "配置境界", "expected": seq, "spreadsheet": data}
        if mode == "publication":
            return values | {"sections": [{"heading": "明細", "text": marker}]}
        return values | {"generation": generation, "text": "## 明細\n" + marker}

    login("owner")
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    invalid_tables = {
        "version-bool": {"layout_version": True},
        "version-float": {"layout_version": 1.0},
        "version-zero": {"layout_version": 0},
        "version-two": {"layout_version": 2},
        "version-text": {"layout_version": "1"},
        "legacy-with-layout": {"layout_version": None},
        "initial-null": {"initial_sheet": None},
        "initial-unknown": {"initial_sheet": "missing"},
        "initial-hidden": {"initial_sheet": "s2"},
        "all-hidden": {"sheets": [sheet(1, "明細", hidden=True)]},
        "empty": {"sheets": []},
        "too-many": {"sheets": [sheet(i, f"明細{i}") for i in range(1, 12)]},
        "duplicate-id": {"sheets": [sheet(1, "明細"), sheet(1, "別紙")]},
        "duplicate-name": {"sheets": [sheet(1, "Café"), sheet(2, "  CAFE\u0301 ")]},
        "name-empty": {"sheets": [sheet(1, " ")]},
        "name-over": {"sheets": [sheet(1, "表" * 201)]},
        "invalid-hidden": {"sheets": [sheet(1, "明細", hidden="true")]},
        "removed-duplicate": {"removed_sheets": ["old", "old"]},
        "removed-reused": {"removed_sheets": ["s1"]},
        "removed-over": {"removed_sheets": [f"old{i}" for i in range(101)]},
    }
    assert tuple(invalid_tables) == LAYOUT_INVALID_CASES

    before = snapshot()
    expected = "application/json", True, True
    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        for name, fields in invalid_tables.items():
            invalid = book(doc["id"], **deepcopy(fields))
            with checked_response(
                mode + "-" + name, url + suffix, json=command(invalid, doc["sequence"], mode)
            ) as response:
                data = response.json()
                prefix = ["body", "spreadsheet", "tables", 0]
                matched = validation_body(data) and any(
                    error["loc"][: len(prefix)] == prefix for error in data["detail"]
                )
                seen = response.headers["content-type"], validation_body(data), matched
                assert seen == expected
                assert snapshot() == before

    # 旧形式には配置フィールドを後付けしない。旧読戻し・新版・旧履歴を比較する。
    legacy = book(doc["id"], layout_version=None, initial_sheet=None, sheets=[sheet(1, "明細"), sheet(2, "別紙")])
    for key in ("layout_version", "initial_sheet"):
        legacy["tables"][0].pop(key)
    legacy_normalized = Workbook.model_validate(legacy).model_dump()
    expected = doc["id"], doc["sequence"] + 1, True
    with checked_response(
        "legacy-publication", url + "/revisions", json=command(legacy, doc["sequence"], "publication")
    ) as response:
        record = response.json()
        seen = record["id"], record["sequence"], bool(record["published"])
        assert seen == expected
    old = record["published"]
    expected = legacy_normalized
    with checked_response("legacy-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    assert "layout_version" not in seen["tables"][0]
    assert all("hidden" not in s for s in seen["tables"][0]["sheets"])
    original = (tmp_path / "objects" / old).read_bytes()
    current = book(
        doc["id"],
        sheets=[
            sheet(1, "表" * 200),
            sheet(2, "別紙", "非表示資料995817", hidden=True),
            *[sheet(i, f"追加{i}") for i in range(3, 11)],
        ],
        removed_sheets=[f"old{i}" for i in range(99)],
    )
    current_normalized = Workbook.model_validate(current).model_dump()
    expected = record["sequence"] + 1, True
    with checked_response(
        "configured-publication", url + "/revisions", json=command(current, record["sequence"], "publication")
    ) as response:
        record = response.json()
        seen = record["sequence"], bool(record["published"])
        assert seen == expected
    expected = current_normalized
    with checked_response("configured-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    assert len(seen["tables"][0]["sheets"]) == 10
    assert len(seen["tables"][0]["sheets"][0]["name"]) == 200
    expected = "配置境界", 1
    with checked_response(
        "configured-draft", url + "/personal-draft", json=command(current, record["sequence"], "personal-draft")
    ) as response:
        saved = response.json()
        seen = saved["title"], saved["generation"]
        assert seen == expected
    expected = current_normalized
    with checked_response("configured-draft-read", url + "/personal-draft") as response:
        seen = response.json()["draft"]["spreadsheet"]
        assert seen == expected
    expected = legacy_normalized
    with checked_response("legacy-archive", url + "/versions/" + old) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    assert (tmp_path / "objects" / old).read_bytes() == original

    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        downgrade = deepcopy(current)
        tab = downgrade["tables"][0]
        for key in ("layout_version", "initial_sheet", "removed_sheets"):
            tab.pop(key)
        tab["sheets"][1].pop("hidden")
        absent = deepcopy(current)
        absent["tables"][0]["sheets"].pop(1)
        forgotten = deepcopy(current)
        forgotten["tables"][0]["removed_sheets"].pop()
        before = snapshot()
        expected = "application/json", True
        for name, proposed in (("downgrade", downgrade), ("omitted-sheet", absent), ("lost-tombstone", forgotten)):
            with checked_response(
                mode + "-" + name, url + suffix, json=command(proposed, record["sequence"], mode, 1)
            ) as response:
                seen = (
                    response.headers["content-type"],
                    set(response.json()) == {"detail"} and bool(response.json()["detail"]),
                )
                assert seen == expected
                assert snapshot() == before

    # 同じ版の原本を見る権限は維持。非表示はアクセス制御でなく、検索と回答候補の対象外。
    worker.process(record["published"])
    login("reader")
    expected = current_normalized
    with checked_response("reader-original", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    before = snapshot()
    expected = True, True
    with checked_response("hidden-search", "/api/search", json={"query": "非表示資料995817"}) as response:
        seen = (
            all(hit.get("native", {}).get("sheet") != "s2" for hit in response.json()),
            "非表示資料995817" not in response.text,
        )
        assert seen == expected
        assert snapshot() == before
    expected = "根拠不足", [], True
    with checked_response(
        "hidden-answer", "/api/answers", json={"query": "非表示資料995817", "document": doc["id"]}
    ) as response:
        answer = response.json()
        seen = answer["status"], answer["citations"], "非表示資料995817" not in response.text
        assert seen == expected

    before = snapshot()
    expected = "application/json", True
    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        with checked_response(
            mode + "-reader-write", url + suffix, json=command(current, record["sequence"], mode, 1)
        ) as response:
            seen = (
                response.headers["content-type"],
                set(response.json()) == {"detail"} and bool(response.json()["detail"]),
            )
            assert seen == expected
            assert snapshot() == before

    # 非表示シートを明示削除する場合のみ保存可能。100個目の履歴と旧版原本を保持。
    login("owner")
    deleted = deepcopy(current)
    deleted["tables"][0]["sheets"].pop(1)
    deleted["tables"][0]["removed_sheets"].append("s2")
    deleted_normalized = Workbook.model_validate(deleted).model_dump()
    expected = "配置境界", 2
    with checked_response(
        "explicit-delete-draft",
        url + "/personal-draft",
        json=command(deleted, record["sequence"], "personal-draft", 1),
    ) as response:
        saved = response.json()
        seen = saved["title"], saved["generation"]
        assert seen == expected
    expected = deleted_normalized
    with checked_response("explicit-delete-draft-read", url + "/personal-draft") as response:
        seen = response.json()["draft"]["spreadsheet"]
        assert seen == expected
    expected = current_normalized
    with checked_response("published-after-draft-delete", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    expected = record["sequence"] + 1, True
    with checked_response(
        "explicit-delete-publication", url + "/revisions", json=command(deleted, record["sequence"], "publication")
    ) as response:
        accepted = response.json()
        seen = accepted["sequence"], bool(accepted["published"])
        assert seen == expected
    expected = deleted_normalized
    with checked_response("explicit-delete-publication-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    assert len(seen["tables"][0]["removed_sheets"]) == 100
    assert "s2" not in [s["id"] for s in seen["tables"][0]["sheets"]]
    expected = current_normalized
    with checked_response("configured-archive", url + "/versions/" + record["published"]) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected

    # 参照名の正規化と数式のキャッシュは、実装の再計算から独立に期待値を算出する。
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]

    def formula_book(expression, result, *, marker=True, managed=1):
        resource = book(
            doc["id"],
            sheets=[
                sheet(1, "合計"),
                {
                    **sheet(2, "値 元", hidden=True),
                    "rows": [{"id": "r1"}, {"id": "r2"}, {"id": "r3"}],
                    "cells": [
                        {"row": "r1", "column": "c1", "input": {"kind": "text", "value": "金額"}},
                        *(
                            {"row": f"r{i}", "column": "c1", "input": {"kind": "number", "value": value}}
                            for i, value in enumerate((12, 30), 2)
                        ),
                    ],
                    "data_tables": [
                        {
                            "id": "n",
                            "name": "数値",
                            "range": {
                                "first_row": "r1",
                                "last_row": "r3",
                                "first_column": "c1",
                                "last_column": "c1",
                            },
                        }
                    ],
                },
            ],
        )
        target = resource["tables"][0]["sheets"][0]
        target["cells"][0] = {
            "row": "r1",
            "column": "c1",
            "input": {"kind": "blank", "value": None},
            "formula": expression,
            "result": result,
        }
        if marker:
            target["table_formula"] = True
        if managed is not None:
            target["calculation_version"] = managed
        return resource

    correct = formula_book("=SUM('値 元'!A2:A3)", {"kind": "number", "value": 42})
    wrong_cache = formula_book("=SUM('値 元'!A2:A3)", {"kind": "number", "value": 43})
    no_marker = formula_book("=SUM('値 元'!A2:A3)", {"kind": "number", "value": 42}, marker=False)
    no_management = formula_book("=SUM('値 元'!A2:A3)", {"kind": "number", "value": 43}, managed=None)
    wrong_reference = formula_book("=SUM('別表'!A2:A3)", {"kind": "number", "value": 42})
    before = snapshot()
    expected = "application/json", True, True
    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        for name, invalid in (
            ("formula-false-cache", wrong_cache),
            ("formula-unmarked", no_marker),
            ("formula-unmanaged-cache", no_management),
            ("formula-outside-table", wrong_reference),
        ):
            with checked_response(
                mode + "-" + name, url + suffix, json=command(invalid, doc["sequence"], mode)
            ) as response:
                body = response.json()
                prefix = ["body", "spreadsheet", "tables", 0]
                matched = validation_body(body) and any(
                    error["loc"][: len(prefix)] == prefix for error in body["detail"]
                )
                seen = response.headers["content-type"], validation_body(body), matched
                assert seen == expected
                assert snapshot() == before
    normalized = Workbook.model_validate(correct).model_dump()
    expected = doc["sequence"] + 1, True
    with checked_response(
        "formula-publication", url + "/revisions", json=command(correct, doc["sequence"], "publication")
    ) as response:
        record = response.json()
        seen = record["sequence"], bool(record["published"])
        assert seen == expected
    expected = normalized
    with checked_response("formula-publication-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    assert seen["tables"][0]["sheets"][0]["cells"][0]["result"] == {"kind": "number", "value": 12 + 30}
    named = formula_book("=SUM('値 元'!'数値')", {"kind": "number", "value": 42})
    named_normalized = Workbook.model_validate(named).model_dump()
    expected = "配置境界", 1
    with checked_response(
        "formula-named-draft", url + "/personal-draft", json=command(named, record["sequence"], "personal-draft")
    ) as response:
        saved = response.json()
        seen = saved["title"], saved["generation"]
        assert seen == expected
    expected = named_normalized
    with checked_response("formula-named-draft-read", url + "/personal-draft") as response:
        seen = response.json()["draft"]["spreadsheet"]
        assert seen == expected
    assert seen["tables"][0]["sheets"][0]["cells"][0]["result"] == {"kind": "number", "value": 42}

    # 参照元の明示削除も、依存式の古いキャッシュを確定させてはならない。
    broken = deepcopy(correct)
    broken["tables"][0]["sheets"].pop(1)
    broken["tables"][0]["removed_sheets"] = ["s2"]
    before = snapshot()
    expected = "application/json", True, True
    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        with checked_response(
            mode + "-deleted-source-cache", url + suffix, json=command(broken, record["sequence"], mode, 1)
        ) as response:
            body = response.json()
            prefix = ["body", "spreadsheet", "tables", 0]
            matched = validation_body(body) and any(
                error["loc"][: len(prefix)] == prefix for error in body["detail"]
            )
            seen = response.headers["content-type"], validation_body(body), matched
            assert seen == expected
            assert snapshot() == before
    broken["tables"][0]["sheets"][0]["cells"][0]["result"] = {"kind": "error", "value": "#REF!"}
    expected = "application/json", True
    with checked_response(
        "publication-deleted-source-error",
        url + "/revisions",
        json=command(broken, record["sequence"], "publication"),
    ) as response:
        seen = response.headers["content-type"], "#REF!" in response.text
        assert seen == expected
        assert snapshot() == before
    expected = "配置境界", 2
    with checked_response(
        "deleted-source-draft",
        url + "/personal-draft",
        json=command(broken, record["sequence"], "personal-draft", 1),
    ) as response:
        saved = response.json()
        seen = saved["title"], saved["generation"]
        assert seen == expected
    expected = Workbook.model_validate(broken).model_dump()
    with checked_response("deleted-source-draft-read", url + "/personal-draft") as response:
        seen = response.json()["draft"]["spreadsheet"]
        assert seen == expected
    expected = normalized
    with checked_response("source-deletion-publication-unchanged", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected

    # 別シートの集計元を安定IDで束縛し、別の表や旧形式から暗黙参照しない。
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    cross = formula_book("=1", {"kind": "number", "value": 1})
    cross["document"] = doc["id"]
    target, source = cross["tables"][0]["sheets"]
    source.pop("hidden")
    target.clear()
    target.update(
        sheet(1, "部署集計"),
        rows=[{"id": f"r{i}"} for i in range(1, 5)],
        columns=[{"id": "c1"}, {"id": "c2"}],
        cells=[],
        pivot_views=[
            {
                "id": "p",
                "source_sheet": "s2",
                "table": "n",
                "destination": {"row": "r1", "column": "c1"},
                "rows": [],
                "columns": [],
                "values": [{"column": "c1", "aggregate": "sum", "ratio": "none"}],
                "filters": [],
                "scope": "all",
                "row_depth": 0,
                "column_depth": 0,
            }
        ],
    )
    wrong_source = deepcopy(cross)
    wrong_source["tables"][0]["sheets"][0]["pivot_views"][0]["source_sheet"] = "unknown"
    legacy_source = deepcopy(cross)
    for field in ("layout_version", "initial_sheet"):
        legacy_source["tables"][0].pop(field)
    before = snapshot()
    expected = "application/json", True, True
    for mode, suffix in (("publication", "/revisions"), ("personal-draft", "/personal-draft")):
        for name, invalid in (("pivot-source-unknown", wrong_source), ("pivot-source-legacy", legacy_source)):
            with checked_response(
                mode + "-" + name, url + suffix, json=command(invalid, doc["sequence"], mode)
            ) as response:
                body = response.json()
                prefix = ["body", "spreadsheet", "tables", 0]
                matched = validation_body(body) and any(
                    error["loc"][: len(prefix)] == prefix for error in body["detail"]
                )
                seen = response.headers["content-type"], validation_body(body), matched
                assert seen == expected
                assert snapshot() == before
    normal_cross = Workbook.model_validate(cross).model_dump()
    expected = doc["sequence"] + 1, True
    with checked_response(
        "pivot-publication", url + "/revisions", json=command(cross, doc["sequence"], "publication")
    ) as response:
        record = response.json()
        seen = record["sequence"], bool(record["published"])
        assert seen == expected
    expected = normal_cross
    with checked_response("pivot-publication-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    worker.process(record["published"])
    login("reader")
    expected = True
    with checked_response("pivot-source-search", "/api/search", json={"query": "ピボット 金額"}) as response:
        seen = any(
            hit["revision"] == record["published"]
            and hit["document"] == doc["id"]
            and hit.get("native", {}).get("kind") == "pivot"
            and hit["native"].get("sheet") == "s1"
            and hit["native"].get("source_sheet") == "s2"
            and hit["native"].get("source_sheet_name") == "値 元"
            and "42" in hit["text"]
            for hit in response.json()
        )
        assert seen == expected
    login("owner")

    # 非表示集計元はAPI原本の権限を変えず、検索・AI引用からのみ保守的に除外。
    hidden_cross = deepcopy(cross)
    hidden_cross["tables"][0]["sheets"][1]["hidden"] = True
    expected = record["sequence"] + 1, True
    with checked_response(
        "pivot-hide-source-publication",
        url + "/revisions",
        json=command(hidden_cross, record["sequence"], "publication"),
    ) as response:
        record = response.json()
        seen = record["sequence"], bool(record["published"])
        assert seen == expected
    worker.process(record["published"])
    login("reader")
    expected = Workbook.model_validate(hidden_cross).model_dump()
    with checked_response("pivot-hide-source-read", url) as response:
        seen = response.json()["spreadsheet"]
        assert seen == expected
    before = snapshot()
    expected = True
    with checked_response("pivot-hide-source-search", "/api/search", json={"query": "ピボット 金額"}) as response:
        seen = not any(
            hit["document"] == doc["id"] and hit.get("native", {}).get("kind") == "pivot"
            for hit in response.json()
        )
        assert seen == expected
        assert snapshot() == before
    expected = True
    with checked_response(
        "pivot-hide-source-answer", "/api/answers", json={"query": "ピボット 金額", "document": doc["id"]}
    ) as response:
        seen = not any(hit.get("native", {}).get("kind") == "pivot" for hit in response.json()["citations"])
        assert seen == expected
    login("owner")

    specification = app.openapi()
    assert len(body_inventory(specification)) == 572
    altered = deepcopy(specification)
    altered["components"]["schemas"]["Table"]["properties"]["removed_sheets"]["maxItems"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["Sheet"]["allOf"].pop()
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["NativeCitation"]["required"].append("source_sheet")
    with expected_error(ValueError, match="本文・表計算の引用応答形状"):
        citation_response_contract(altered)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            LAYOUT_BODY_CONTRACT,
            {
                key: value
                for key, value in CASE_OPERATIONS[LAYOUT_BODY_CONTRACT].items()
                if key != "publication-omitted-sheet"
            },
        )
        with expected_error(ValueError, match="表計算配置のHTTP検査が未登録"):
            negative_operations(specification)


def test_personal_draft_retry_http(client, checked_response, monkeypatch, tmp_path, expected_error):
    """応答消失後の同一再送は一度の確定だけを返し、変更入力・権限・版・競合の副作用を独立に検査する。"""
    import hashlib
    import json
    import re
    from concurrent.futures import ThreadPoolExecutor
    from copy import deepcopy
    from threading import Barrier

    from packages.database.src.store import transaction
    from packages.tools.testing.body_contract import body_inventory
    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, RETRY_CONTRACT
    from tests.test_native_spreadsheets import create, login

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")

    def snapshot():
        return db_snapshot(), {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").glob("*")
            if file.is_file()
        }

    def base(doc, generation=0, **changes):
        return {
            "title": "再試行",
            "text": "## 明細\n本文",
            "expected": doc["sequence"],
            "generation": generation,
            **changes,
        }

    def workbook(doc):
        table = doc["id"] + "/retry"
        return {
            "format_version": 1,
            "document": doc["id"],
            "tables": [
                {
                    "id": table,
                    "name": "再試行表",
                    "sheets": [
                        {
                            "id": "sheet",
                            "name": "明細",
                            "rows": [{"id": "r1"}],
                            "columns": [{"id": "c1"}, {"id": "c2"}],
                            "calculation_version": 1,
                            "cells": [
                                {"row": "r1", "column": "c1", "input": {"kind": "text", "value": "再試行検査値"}},
                                {
                                    "row": "r1",
                                    "column": "c2",
                                    "input": {"kind": "blank", "value": None},
                                    "formula": "=1+2",
                                    "result": {"kind": "number", "value": 3},
                                },
                            ],
                        }
                    ],
                }
            ],
            "placements": [{"table": table, "section": 1}],
        }

    login("owner")
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    target = url + "/personal-draft"
    old_request = base(doc)
    expected = "再試行", 1
    with checked_response("old-save", target, json=old_request) as response:
        record = response.json()
        seen = record["title"], record["generation"]
        assert seen == expected
    before = snapshot()
    expected = {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("old-repeat", target, json=old_request) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    null_request = base(doc, 1, retry_id=None)
    expected = "再試行", 2
    with checked_response("null-save", target, json=null_request) as response:
        record = response.json()
        seen = record["title"], record["generation"]
        assert seen == expected
    before = snapshot()
    expected = {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("null-repeat", target, json=null_request) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    data = workbook(doc)
    marker = "<!--表計算:" + doc["id"] + "/retry-->"
    first = base(
        doc,
        2,
        retry_id="a" * 32,
        text="## 明細\n" + marker,
        spreadsheet=data,
        attachments=[{"name": "source.csv", "data": "YWJj"}],
    )
    expected = "再試行", 3
    with checked_response("first-retry-save", target, json=first) as response:
        saved = response.json()
        seen = saved["title"], saved["generation"]
        assert seen == expected
    before = snapshot()
    expected = saved
    with checked_response("lost-response-replay", target, json=first) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    assert "retry_id" not in saved and "retry_digest" not in saved
    with transaction() as db:
        drafts = [row for row in db.rows("personal-draft") if row.get("retry_id") == first["retry_id"]]
    assert len(drafts) == 1 and drafts[0]["generation"] == 3
    assert re.fullmatch(r"[0-9a-f]{64}", drafts[0]["retry_digest"])
    first_digest = drafts[0]["retry_digest"]
    assert "再試行検査値" not in first_digest and "=1+2" not in first_digest
    changed_data = deepcopy(data)
    changed_data["tables"][0]["sheets"][0]["cells"][0]["input"]["value"] = "異なるセル"
    expected = {"detail": "同じ再試行IDで作業内容または版が変わりました。"}
    for key, fields in (
        ("title", {"title": "違う"}),
        ("text", {"text": first["text"] + "\n変更"}),
        ("reason", {"reason": "変更理由"}),
        ("metadata", {"metadata": ["項目"]}),
        ("spreadsheet", {"spreadsheet": changed_data}),
        ("attachment", {"attachments": [{"name": "source.csv", "data": "ZGVm"}]}),
        ("cover-presence", {"cover_attachment": None}),
        ("generation", {"generation": 3}),
        ("expected", {"expected": doc["sequence"] + 1}),
    ):
        with checked_response("same-id-" + key, target, json=first | fields) as response:
            seen = response.json()
            assert seen == expected
            assert snapshot() == before
    expected = {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("different-id-old-gen", target, json=first | {"retry_id": "b" * 32}) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    expected = saved
    with checked_response("private-draft-read", target) as response:
        seen = response.json()["draft"]
        assert seen == expected
        assert snapshot() == before
    assert "retry_id" not in seen and "retry_digest" not in seen

    second = first | {"retry_id": "b" * 32, "generation": 3, "title": "後続"}
    second.pop("attachments")
    expected = ("後続", 4, first["attachments"])
    with checked_response("next-id-save", target, json=second) as response:
        later = response.json()
        seen = later["title"], later["generation"], later["attachments"]
        assert seen == expected
    before = snapshot()
    expected = {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("first-id-stale", target, json=first) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    expected = later
    with checked_response("second-id-replay", target, json=second) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    # 表計算を含む私的な作業を公開版に混ぜず、文書の版更新後は再送IDも成功させない。
    revision = client.post(
        url + "/revisions",
        json={"title": "公開", "expected": doc["sequence"], "sections": [{"heading": "明細", "text": "公開本文"}]},
    )
    assert revision.status_code == 201
    public = revision.json()
    before = snapshot()
    expected = True
    with checked_response("outdated-version-replay", target, json=second) as response:
        seen = isinstance(response.json().get("detail"), str) and bool(response.json()["detail"])
        assert seen == expected
        assert snapshot() == before

    # 再試行IDは文書・個人の作業に限定。他人の同じIDを過去の応答として扱わない。
    login("editor")
    editor_request = base(public, retry_id=second["retry_id"])
    expected = "再試行", 1
    with checked_response("other-actor-id-save", target, json=editor_request) as response:
        editor_saved = response.json()
        seen = editor_saved["title"], editor_saved["generation"]
        assert seen == expected
    before = snapshot()
    expected = editor_saved
    with checked_response("other-actor-id-replay", target, json=editor_request) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    login("owner")
    other = create(client, approval=False)
    other_url = "/api/documents/" + other["id"] + "/personal-draft"
    expected = "再試行", 1
    with checked_response(
        "other-document-id-save", other_url, json=base(other, retry_id=second["retry_id"])
    ) as response:
        seen = response.json()["title"], response.json()["generation"]
        assert seen == expected
    # 権限喪失後の同一IDには、保存済みの個人下書きさえ返さない。
    group = client.put(
        "/api/groups/" + doc["project"],
        json={
            "kind": "プロジェクト",
            "name": "編集担当",
            "leaders": ["owner", "lead"],
            "members": [],
            "expected": 1,
        },
    )
    assert group.status_code == 200
    login("editor")
    before = snapshot()
    expected = {"detail": "この操作を行う権限がありません。"}
    with checked_response("revoked-retry", target, json=editor_request) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    # 同じ世代への二つの同時HTTP。片方だけを確定し、勝者の再送は行を再変更しない。
    login("owner")
    concurrent = create(client, approval=False)
    concurrent_url = "/api/documents/" + concurrent["id"] + "/personal-draft"
    attempts = [base(concurrent, retry_id=ch * 32, title=ch) for ch in ("c", "d")]
    barrier = Barrier(2)

    def send(payload):
        barrier.wait(timeout=10)
        return client.put(concurrent_url, json=payload)

    before = snapshot()
    with ThreadPoolExecutor(max_workers=2) as executor:
        responses = list(executor.map(send, attempts))
    assert sorted(r.status_code for r in responses) == [200, 409], [r.text for r in responses]
    winner = next(i for i, response in enumerate(responses) if response.status_code == 200)
    accepted = responses[winner].json()
    assert accepted["generation"] == 1
    after = snapshot()
    old_rows = {(row[0], row[1]): row for row in before[0]}
    new_rows = {(row[0], row[1]): row for row in after[0]}
    changed = {pair for pair in old_rows.keys() | new_rows.keys() if old_rows.get(pair) != new_rows.get(pair)}
    # 成功1回による認可フェンスは許可されるが、文書/グループ/ポリシーの内容は一切変えない。
    assert sorted(kind for kind, _ in changed) == ["doc", "group", "personal-draft", "policy"]
    assert {pair[1] for pair in changed if pair[0] == "doc"} == {concurrent["id"]}
    assert {pair[1] for pair in changed if pair[0] == "group"} == {concurrent["project"]}
    for pair in changed:
        if pair[0] != "personal-draft":
            assert new_rows[pair][2] == old_rows[pair][2] + 1
            assert new_rows[pair][3] == old_rows[pair][3]
    assert after[1] == before[1]
    expected = accepted
    before = after
    with checked_response("concurrent-winner-replay", concurrent_url, json=attempts[winner]) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    expected = {"detail": "作業内容または公開版が変わりました。"}
    with checked_response("concurrent-loser-replay", concurrent_url, json=attempts[1 - winner]) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    # 同一IDの重複送信にも、確定世代は一つ。競合応答なら同入力で回復できる。
    simultaneous = create(client, approval=False)
    duplicate_url = "/api/documents/" + simultaneous["id"] + "/personal-draft"
    request = base(simultaneous, retry_id="e" * 32)
    concurrent_url = duplicate_url
    barrier = Barrier(2)
    with ThreadPoolExecutor(max_workers=2) as executor:
        duplicates = list(executor.map(send, [request, deepcopy(request)]))
    assert any(response.status_code == 200 for response in duplicates)
    assert all(response.status_code in (200, 409) for response in duplicates)
    expected = next(response.json() for response in duplicates if response.status_code == 200)
    assert expected["generation"] == 1
    before = snapshot()
    with checked_response("duplicate-id-converges", duplicate_url, json=request) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    assert all(response.status_code != 200 or response.json() == expected for response in duplicates)

    # 1,000行×20列に各行の式と長文を加え、容量を超えた要求を拒否し、
    # 直前の正常下書き、認可フェンス、物体を一切変えない。
    capacity_doc = create(client, approval=False)
    capacity_url = "/api/documents/" + capacity_doc["id"] + "/personal-draft"
    initial = base(capacity_doc, retry_id="f" * 32)
    expected = ("再試行", 1)
    with checked_response("capacity-initial-save", capacity_url, json=initial) as response:
        seen = response.json()["title"], response.json()["generation"]
        assert seen == expected
    oversized = workbook(capacity_doc)
    sheet = oversized["tables"][0]["sheets"][0]
    sheet["rows"] = [{"id": f"r{n}"} for n in range(1, 1001)]
    sheet["columns"] = [{"id": f"c{n}"} for n in range(1, 21)]
    sheet["cells"] = [
        {
            "row": f"r{n}",
            "column": "c1",
            "input": {"kind": "blank", "value": None},
            "formula": "=1+2",
            "result": {"kind": "number", "value": 3},
        }
        for n in range(1, 1001)
    ]
    assert len(sheet["rows"]) * len(sheet["columns"]) == 20_000
    assert len(sheet["cells"]) == 1000
    sheet["cells"].extend(
        {"row": f"r{n}", "column": "c2", "input": {"kind": "text", "value": "x" * 8000}} for n in range(1, 51)
    )
    assert len(json.dumps(oversized, ensure_ascii=False, separators=(",", ":")).encode()) > 500_000
    before = snapshot()
    expected = (["body", "spreadsheet"], "value_error", True)
    with checked_response(
        "capacity-initial-candidate-rejected",
        capacity_url,
        json=initial | {"generation": 1, "retry_id": "0" * 32, "spreadsheet": oversized},
    ) as response:
        issue = response.json()["detail"][0]
        seen = issue["loc"], issue["type"], "500 KB" in issue["msg"]
        assert seen == expected
        assert snapshot() == before

    specification = app.openapi()
    assert len(body_inventory(specification)) == 572
    altered = deepcopy(specification)
    altered["components"]["schemas"]["PersonalDraft"]["properties"]["retry_id"]["anyOf"][0]["pattern"] = ".*"
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_inventory(altered)
    with monkeypatch.context() as isolated:
        isolated.setitem(
            CASE_OPERATIONS,
            RETRY_CONTRACT,
            {key: op for key, op in CASE_OPERATIONS[RETRY_CONTRACT].items() if key != "revoked-retry"},
        )
        with expected_error(ValueError, match="個人下書きの再試行HTTP検査が未登録"):
            negative_operations(specification)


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
            variant = ENVELOPE_VARIANTS[name]
            if model == "OfficeCommand" and variant == "model_attributes_type":
                variant = "dataclass_type"
            expected = ("application/json", True), {"detail"}, variant, True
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


def test_scope_and_visibility_contract(client, checked_response, monkeypatch, tmp_path, expected_error):
    """実在要求・作業版・承認条件の公開範囲を正負HTTPと確定行で独立に照合する。"""
    import hashlib
    from uuid import UUID, uuid4

    from packages.tools.testing.http_contracts import negative_operations, role_scope_rows
    from packages.tools.testing.http_trace import CASE_OPERATIONS, SCOPE_BOUNDARY_CONTRACT
    from packages.tools.testing.request_contract import NO_DIRECT_FORBIDDEN, ROUTES, SCOPE_BOUNDARIES

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def login(subject, auditor=False, admin=False):
        actor[:] = [subject, auditor, admin]

    def snapshot():
        return db_snapshot(), {
            file.name: hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (tmp_path / "objects").glob("*")
            if file.is_file()
        }

    def success(method, path, body=None, status=200):
        response = client.request(method, path, **({"json": body} if body is not None else {}))
        assert response.status_code == status, response.text
        return response.json()

    project = success(
        "POST",
        "/api/groups",
        {
            "kind": "プロジェクト",
            "name": "合成履歴",
            "leaders": ["owner"],
            "members": ["audit-member"],
        },
        201,
    )
    success(
        "POST",
        "/api/groups",
        {
            "kind": "部署",
            "name": "合成閲覧者",
            "leaders": ["owner"],
            "members": ["reader"],
        },
        201,
    )

    def publish(**settings):
        new = success("POST", "/api/documents", {"project": project["id"], **settings}, 201)
        url = "/api/documents/" + new["id"]
        published = success(
            "POST",
            url + "/revisions",
            {
                "title": "合成表題",
                "expected": new["sequence"],
                "sections": [{"heading": "節", "text": "合成本文"}],
                "attachments": [{"name": "fixture.txt", "data": "YWJj"}],
            },
            201,
        )
        assert published["published"] and not published["draft"]
        return url, published

    url, doc = publish()
    login("reader")
    assert success("GET", url)["id"] == doc["published"]
    history = success("GET", "/api/activity")
    event = next(row for row in history if row["kind"] == "閲覧")
    trace = event["trace"]
    assert str(UUID(trace)) == trace
    current = "/api/activity/" + trace
    absent = "/api/activity/" + str(uuid4())
    before = snapshot()
    expected = [event]
    with checked_response("self-history-normal", current) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    scope = {"params": {"scope": "organization"}}

    def no_headers(r):
        return r.headers["content-type"], not any(
            h in r.headers for h in ("content-disposition", "set-cookie", "location")
        )

    rejects = [
        ("member-org-history-denied", "reader", False, current, "この操作を行う権限がありません。"),
        ("member-org-inquiry-denied", "reader", False, current + "/inquiries", "この操作を行う権限がありません。"),
        ("outsider-org-history-hidden", "outside", True, current, "履歴が見つかりません。"),
        ("outsider-org-inquiry-hidden", "outside", True, current + "/inquiries", "履歴が見つかりません。"),
        ("absent-org-history-hidden", "outside", True, absent, "履歴が見つかりません。"),
        ("absent-org-inquiry-hidden", "outside", True, absent + "/inquiries", "履歴が見つかりません。"),
    ]
    for key, subject, auditor, path, reason in rejects:
        login(subject, auditor)
        expected = ("application/json", True), {"detail": reason}
        with checked_response(key, path, **scope) as response:
            seen = no_headers(response), response.json()
            assert seen == expected
            assert snapshot() == before

    login("audit-member", True)
    expected = [event]
    with checked_response("member-auditor-history", current, **scope) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before
    expected = "audit-member", trace, "受付"
    with checked_response("member-auditor-inquiry", current + "/inquiries", **scope) as response:
        record = response.json()
        seen = record["reporter"], record["trace"], record["status"]
        assert seen == expected
    after = snapshot()
    old = {(row[0], row[1]): row for row in before[0]}
    new = {(row[0], row[1]): row for row in after[0]}
    assert sorted(k[0] for k in old.keys() | new.keys() if old.get(k) != new.get(k)) == [
        "inquiry",
        "inquiry-audit",
    ]
    assert after[1] == before[1]
    expected = record
    before = after
    with checked_response("member-auditor-inquiry-repeat", current + "/inquiries", **scope) as response:
        seen = response.json()
        assert seen == expected
        assert snapshot() == before

    login("owner", admin=True)
    success(
        "PUT",
        "/api/groups/" + project["id"],
        {
            "kind": "プロジェクト",
            "name": "合成履歴",
            "leaders": ["owner"],
            "members": [],
            "expected": project["generation"],
        },
    )
    login("audit-member", True)
    before = snapshot()
    for key, path in (
        ("revoked-auditor-history-hidden", current),
        ("revoked-auditor-inquiry-hidden", current + "/inquiries"),
    ):
        expected = ("application/json", True), {"detail": "履歴が見つかりません。"}
        with checked_response(key, path, **scope) as response:
            seen = no_headers(response), response.json()
            assert seen == expected
            assert snapshot() == before

    login("owner", admin=True)
    private, private_doc = publish(viewers=[project["id"]])
    filename = "/attachments/fixture.txt"
    work = {"params": {"workspace": True, "revision": private_doc["published"]}}
    expected = b"abc", "application/octet-stream", "private, no-store", "attachment; filename*=UTF-8''fixture.txt"
    with checked_response("owner-work-attachment", private + filename, **work) as response:
        seen = (
            response.content,
            response.headers["content-type"],
            response.headers["cache-control"],
            response.headers["content-disposition"],
        )
        assert seen == expected
    login("reader")
    before = snapshot()
    for key, path, options, reason in (
        ("outside-work-attachment-denied", private + filename, work, "この操作を行う権限がありません。"),
        ("outside-public-attachment-hidden", private + filename, {}, "文書が見つかりません。"),
        ("absent-public-attachment-hidden", "/api/documents/" + "e" * 32 + filename, {}, "文書が見つかりません。"),
    ):
        expected = ("application/json", True), {"detail": reason}
        with checked_response(key, path, **options) as response:
            seen = no_headers(response), response.json()
            assert seen == expected
            assert snapshot() == before

    # 並列承認設定の担当者が申請者自身だけである場合、実際に422となる。
    login("owner", admin=True)
    blocked, _ = publish(request_access=True, access_steps=[{"id": "one", "assignee": "person/reader"}])
    login("reader")
    before = snapshot()
    expected = ("application/json", True), {"detail": "承認できる担当者がいない段階を確認してください。"}
    with checked_response("self-blocked-access-stage", blocked + "/access-requests") as response:
        seen = no_headers(response), response.json()
        assert seen == expected
        assert snapshot() == before
    login("another-reader")
    expected = "another-reader", "承認待ち", 1
    with checked_response("different-actor-access-stage", blocked + "/access-requests") as response:
        saved = response.json()
        seen = saved["author"], saved["status"], saved["generation"]
        assert seen == expected
    assert any(row[0] == "access" and row[1] == saved["id"] for row in db_snapshot())
    assert set(SCOPE_BOUNDARIES) == set(CASE_OPERATIONS[SCOPE_BOUNDARY_CONTRACT])
    specification = app.openapi()
    rows = role_scope_rows(specification)
    assert len(rows) == len(ROUTES)
    assert all(row[3] and row[4] and row[5] and row[6] for row in rows)
    assert len(NO_DIRECT_FORBIDDEN) == 17
    with monkeypatch.context() as local:
        base = CASE_OPERATIONS[SCOPE_BOUNDARY_CONTRACT]
        local.setitem(
            CASE_OPERATIONS,
            SCOPE_BOUNDARY_CONTRACT,
            {k: v for k, v in base.items() if k != "member-org-history-denied"},
        )
        with expected_error(ValueError, match="組織スコープ・作業版・承認条件の検査が未登録"):
            negative_operations(specification)
    with monkeypatch.context() as local:
        local.delitem(NO_DIRECT_FORBIDDEN, ("GET", "/api/metadata"))
        with expected_error(ValueError, match="操作別403の実測と不要理由の差分"):
            role_scope_rows(specification)


def test_directory_dependency_boundary(client, checked_response, monkeypatch, tmp_path, expected_error):
    """外部確認の不正形と実障害を503と区別し、本人の確認済み連絡先だけを公開し招待の誤確定を防ぐ。"""
    import io
    import json
    from importlib import import_module
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.tools.testing.storage_trace import object_snapshot, snapshot

    module = import_module("packages.backend.src.apis.profiles")
    app.dependency_overrides[principal] = lambda: ("manager", False, True)
    monkeypatch.setattr(module, "jwt_claims", lambda request: {"username": "synthetic-manager"})
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-only")
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    function = Mock()
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: function)
    invite = {"email": "synthetic@example.invalid", "name": "合成", "display_name": "表示"}
    body = {"name": "管理者", "display_name": "管理", "expected": 0}
    saved = client.put("/api/profile", json=body)
    assert saved.status_code == 200
    initial = snapshot(), object_snapshot()
    unavailable = {
        "invite": "招待の結果を取得できません。同じ内容で再度お試しください。",
        "contact": "確認済みの連絡先を取得できません。",
    }
    address = "manager@example.invalid"
    for role, endpoint, request_body, expected_payload, result in (
        ("invite", "/api/invitations", invite, invite, {"subject": "new-synthetic"}),
        (
            "contact",
            "/api/profile",
            None,
            {"operation": "verified_contact", "username": "synthetic-manager", "subject": "manager"},
            {"subject": "manager", "contact": address},
        ),
    ):
        command = {"json": request_body} if role == "invite" else {"params": {"contact": True}}

        def stream(value):
            return {"Payload": io.BytesIO(json.dumps(value).encode())}

        failures = {
            "invalid-conflict-number": stream(result | {"conflict": 0}),
            "invalid-conflict-null": stream(result | {"conflict": None}),
            "invalid-conflict-string": stream(result | {"conflict": "false"}),
            "malformed-json": {"Payload": io.BytesIO(b'{"private-marker":')},
            "invalid-json-array": stream([result]),
            "function-error": {"FunctionError": "Unhandled", "Payload": io.BytesIO(b"private-marker")},
            "missing-payload": {},
            "invalid-payload": {"Payload": None},
            "cloud-failure": ClientError(
                {"Error": {"Code": "ThrottlingException", "Message": "private-marker"}}, "Invoke"
            ),
        }
        if role == "contact":
            failures |= {
                "invalid-contact": stream(result | {"contact": "invalid"}),
                "wrong-subject": stream(result | {"subject": "different"}),
                "missing-contact": stream({"subject": "manager"}),
            }
        else:
            failures |= {
                "invalid-subject": stream({"subject": "a/b"}),
                "missing-subject": stream({}),
            }
        for key, outcome in failures.items():
            function.invoke.reset_mock()
            function.invoke.side_effect = outcome if isinstance(outcome, Exception) else None
            function.invoke.return_value = None if isinstance(outcome, Exception) else outcome
            expected = ("application/json", {"detail": unavailable[role]}, True, True, expected_payload)
            with checked_response(role + "-" + key, endpoint, **command) as response:
                seen = (
                    response.headers["content-type"],
                    response.json(),
                    not any(
                        name in response.headers for name in ("set-cookie", "location", "content-disposition")
                    ),
                    address not in response.text and "private-marker" not in response.text,
                    json.loads(function.invoke.call_args.kwargs["Payload"]),
                )
                assert seen == expected
                assert (snapshot(), object_snapshot()) == initial
                function.invoke.assert_called_once()
    function.invoke.side_effect = None
    function.invoke.reset_mock()
    profile = saved.json()
    expected = (profile, "private, no-store", 0)
    with checked_response("contact-plain", "/api/profile") as response:
        seen = response.json(), response.headers["cache-control"], function.invoke.call_count
        assert seen == expected
        assert (snapshot(), object_snapshot()) == initial

    address = "a" * 64 + "@" + "b" * 63 + "." + "c" * 63 + "." + "d" * 53 + ".invalid"
    assert len(address) == 254
    for key, external, profile_extra in (
        ("contact-unverified", {"subject": "manager", "contact": None}, {"contact_status": "未確認"}),
        (
            "contact-verified-max",
            {"subject": "manager", "contact": address, "conflict": False},
            {"contact_status": "確認済み", "verified_contact": address},
        ),
    ):
        function.invoke.return_value = stream(external)
        expected = (
            profile | profile_extra,
            "private, no-store",
            {
                "operation": "verified_contact",
                "username": "synthetic-manager",
                "subject": "manager",
            },
        )
        with checked_response(key, "/api/profile", params={"contact": True}) as response:
            seen = (
                response.json(),
                response.headers["cache-control"],
                json.loads(function.invoke.call_args.kwargs["Payload"]),
            )
            assert seen == expected
            assert (snapshot(), object_snapshot()) == initial

    function.invoke.return_value = stream({"conflict": True})
    expected = "application/json", {"detail": "登録済みの利用者情報と一致しません。"}
    with checked_response("invite-conflict", "/api/invitations", json=invite) as response:
        seen = response.headers["content-type"], response.json()
        assert seen == expected
        assert (snapshot(), object_snapshot()) == initial

    profile_row = {"id": "new-synthetic", "name": invite["name"], "display_name": invite["display_name"]}
    expected = profile_row, (1, profile_row)
    function.invoke.return_value = stream({"subject": "new-synthetic", "conflict": False})
    with checked_response("invite-normal", "/api/invitations", json=invite) as response:
        after = snapshot()
        seen = response.json(), after["profile", "new-synthetic"]
        assert seen == expected
        unchanged = (
            {pair: row for pair, row in after.items() if pair != ("profile", "new-synthetic")},
            object_snapshot(),
        )
        assert unchanged == initial
    initial = snapshot(), object_snapshot()
    expected = profile_row
    function.invoke.return_value = stream({"subject": "new-synthetic"})
    with checked_response("invite-repeat", "/api/invitations", json=invite) as response:
        seen = response.json()
        assert seen == expected
        assert (snapshot(), object_snapshot()) == initial

    from copy import deepcopy

    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import CASE_OPERATIONS, DIRECTORY_BOUNDARY_CONTRACT
    from packages.tools.testing.request_contract import profile_contact_contract

    spec = app.openapi()
    profile_contact_contract(spec)
    negative_operations(spec)
    for key in ("oneOf", "additionalProperties"):
        altered = deepcopy(spec)
        altered["components"]["schemas"]["OwnProfileContact"].pop(key)
        with expected_error(ValueError, match="本人連絡先"):
            profile_contact_contract(altered)
    with monkeypatch.context() as local:
        local.setitem(
            CASE_OPERATIONS,
            DIRECTORY_BOUNDARY_CONTRACT,
            {
                key: item
                for key, item in CASE_OPERATIONS[DIRECTORY_BOUNDARY_CONTRACT].items()
                if key != "invite-invalid-conflict-number"
            },
        )
        with expected_error(ValueError, match="依存先の異常返答"):
            negative_operations(spec)


@pytest.mark.parametrize("operation", ["publication", "access"])
@pytest.mark.parametrize("accept", [True, False], ids=["approve", "return"])
def test_decision_boolean_input_contract(client, monkeypatch, tmp_path, request, operation, accept):
    """公開・閲覧の確定判断にはJSON真偽値だけを許し、型外の値で旧公開版・申請・監査を変更しない。"""
    import json
    from pathlib import Path

    from packages.tools.testing.request_contract import validation_body

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, False)

    def call(method, path, status, body=None):
        response = client.request(method, path, json=body)
        assert response.status_code == status, (method, path, response.status_code, response.text)
        return response.json()

    def snapshot():
        return {(row[0], row[1]): (row[2], row[3]) for row in db_snapshot()}, {
            file.name: file.read_bytes() for file in Path(tmp_path, "objects").glob("*") if file.is_file()
        }

    login("owner")
    project = call(
        "POST",
        "/api/groups",
        201,
        {"name": "真偽型検証", "kind": "プロジェクト", "leaders": ["owner", "approver"]},
    )["id"]
    settings = {"project": project}
    if operation == "access":
        settings["access_steps"] = ["project_leader"]
    document = call("POST", "/api/documents", 201, settings)
    path = "/api/documents/" + document["id"]
    old = call(
        "POST",
        path + "/revisions",
        201,
        {
            "title": "旧公開版",
            "expected": document["sequence"],
            "sections": [{"heading": "手順", "text": "確定した旧本文"}],
            "attachments": [{"name": "manual.txt", "data": "YWJj"}],
        },
    )
    assert old["published"] and old["draft"] is None
    if operation == "publication":
        configured = call(
            "PUT",
            path + "/settings",
            200,
            {"project": project, "steps": ["project_leader"], "expected": old["sequence"]},
        )
        pending = call(
            "POST",
            path + "/revisions",
            201,
            {
                "title": "審査版",
                "expected": configured["sequence"],
                "sections": [{"heading": "手順", "text": "未承認本文"}],
            },
        )
        assert pending["draft"] and pending["published"] == old["published"]
        route = path + "/votes"
        body = {"revision": pending["draft"], "expected": pending["sequence"]}
        model = "Vote"
        schema_path = "/api/documents/{key}/votes"
    else:
        login("reader")
        assert client.get(path).status_code == 404
        pending = call("POST", path + "/access-requests", 201)
        assert pending["status"] == "承認待ち" and pending["votes"] == []
        route = "/api/access-requests/" + pending["id"] + "/votes"
        body = {"expected": pending["generation"]}
        model = "AccessVote"
        schema_path = "/api/access-requests/{key}/votes"

    spec = app.openapi()
    contract = spec["components"]["schemas"][model]
    assert contract["properties"]["accept"]["type"] == "boolean" and "accept" in contract["required"]
    assert spec["paths"][schema_path]["post"]["requestBody"]["required"] is True
    login("approver")
    before = snapshot()
    records = []
    for value in (("yes" if accept else "false"), 1, 0, "true", "no", 1.0, None, [], {}):
        response = client.post(route, json=body | {"accept": value})
        result = response.json()
        after = snapshot()
        changed = sorted(
            key for key in before[0].keys() | after[0].keys() if before[0].get(key) != after[0].get(key)
        )
        record = {
            "operation": operation,
            "submitted": value,
            "status": response.status_code,
            "changed": changed,
            "objects_unchanged": before[1] == after[1],
        }
        request.node.user_properties.append(("decision_boolean320", json.dumps(record, ensure_ascii=False)))
        records.append(record)
        assert response.status_code == 422, record
        assert response.headers["content-type"] == "application/json"
        assert validation_body(result)
        assert [(item["loc"], item["type"]) for item in result["detail"]] == [(["body", "accept"], "bool_type")]
        assert not {"location", "set-cookie", "content-disposition"} & set(response.headers)
        assert after == before and not changed
    assert len(records) == 9

    decided = call("POST", route, 200, body | {"accept": accept})
    after = snapshot()
    assert after[1] == before[1]
    login("reader")
    if operation == "publication":
        assert decided["published"] == (pending["draft"] if accept else old["published"])
        assert decided["draft"] is None and decided["sequence"] == pending["sequence"] + 1
        current = call("GET", path, 200)
        assert current["id"] == decided["published"]
        assert current["title"] == ("審査版" if accept else "旧公開版")
        expected_kind = "承認" if accept else "差戻し"
    else:
        assert decided["status"] == ("承認済み" if accept else "差戻し")
        assert decided["generation"] == pending["generation"] + 1
        assert client.get(path).status_code == (200 if accept else 404)
        expected_kind = "閲覧承認" if accept else "閲覧差戻し"
    audits = [
        json.loads(value[1]) for key, value in after[0].items() if key[0] == "audit" and key not in before[0]
    ]
    matching = [row for row in audits if row["kind"] == expected_kind]
    assert len(matching) == 1 and matching[0]["actor"] == "approver" and matching[0]["document"] == document["id"]


@pytest.mark.parametrize("operation", ["create", "settings", "preview", "review"])
def test_reading_policy_and_fact_boolean_contract(client, monkeypatch, tmp_path, request, operation):
    """閲覧方式と規程への適合判定をJSON真偽値に限定し、誤入力で公開範囲や検査結果を変更しない。"""
    import json

    from packages.tools.testing.request_contract import validation_body

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)

    def login(subject):
        app.dependency_overrides[principal] = lambda: (subject, False, subject == "owner")

    def call(method, path, status, body=None):
        response = client.request(method, path, json=body)
        assert response.status_code == status, (method, path, response.status_code, response.text)
        return response.json()

    def snapshot():
        return {(row[0], row[1]): (row[2], row[3]) for row in db_snapshot()}, {
            file.name: file.read_bytes() for file in (tmp_path / "objects").glob("*") if file.is_file()
        }

    login("owner")
    project = call(
        "POST",
        "/api/groups",
        201,
        {"name": "閲覧と適合", "kind": "プロジェクト", "leaders": ["owner", "approver"]},
    )["id"]
    call(
        "POST",
        "/api/groups",
        201,
        {"name": "閲覧候補", "kind": "部署", "leaders": ["owner"], "members": ["reader"]},
    )
    doc = call("POST", "/api/documents", 201, {"project": project, "request_access": True})
    path = "/api/documents/" + doc["id"]
    published = call(
        "POST",
        path + "/revisions",
        201,
        {
            "title": "申請制の原本",
            "expected": doc["sequence"],
            "sections": [{"heading": "節", "text": "証拠になる確定本文"}],
            "attachments": [{"name": "manual.txt", "data": "YWJj"}],
        },
    )
    assert published["published"] and published["draft"] is None
    login("reader")
    assert client.get(path).status_code == 404
    login("owner")
    settings = {"project": project, "expected": published["sequence"]}
    if operation == "create":
        method, route = "POST", "/api/documents"
        field = ["body", "request_access"]
    elif operation == "settings":
        method, route = "PUT", path + "/settings"
        field = ["body", "request_access"]
    elif operation == "preview":
        method, route = "POST", path + "/approval-preview"
        field = ["body", "settings", "request_access"]
    else:
        rule = call("POST", "/api/rules", 201, {"project": project, "title": "規程", "checks": ["観点"]})
        login("approver")
        call("POST", "/api/rules/" + rule["id"] + "/approve", 200)
        method, route = "POST", "/api/rules/" + rule["id"] + "/reviews"
        field = ["body", "facts", 0, "holds"]
        fact = {
            "check": "観点",
            "document": doc["id"],
            "revision": published["published"],
            "section": 1,
            "quote": "証拠になる確定本文",
        }

    def body(value):
        if operation == "create":
            return {"project": project, "request_access": value}
        if operation == "settings":
            return settings | {"request_access": value}
        if operation == "preview":
            return {"applicant": "reader", "settings": settings | {"request_access": value}}
        return {"facts": [fact | {"holds": value}]}

    schema = app.openapi()["components"]["schemas"]
    assert schema["Document"]["properties"]["request_access"]["type"] == "boolean"
    assert schema["Document"]["properties"]["request_access"]["default"] is False
    assert schema["Fact"]["properties"]["holds"]["type"] == "boolean" and "holds" in schema["Fact"]["required"]
    before = snapshot()
    values = (
        ("yes", "false", 0, 1, 1.0, None, [], {})
        if operation == "review"
        else ("false", "yes", 0, 1, 1.0, None, [], {})
    )
    for value in values:
        response = client.request(method, route, json=body(value))
        result = response.json()
        after = snapshot()
        changed = sorted(
            key for key in before[0].keys() | after[0].keys() if before[0].get(key) != after[0].get(key)
        )
        record = {
            "operation": operation,
            "submitted": value,
            "status": response.status_code,
            "changed": changed,
            "objects_unchanged": after[1] == before[1],
        }
        if operation == "settings":
            login("reader")
            record["reader_status"] = client.get(path).status_code
            login("owner")
        if operation == "preview" and response.status_code == 200:
            record["preview_requires_access"] = result["candidate"]["requires_access"]
        if operation == "review" and response.status_code == 201:
            record["verdict"] = result["verdict"]
        request.node.user_properties.append(("boolean_policy322", json.dumps(record, ensure_ascii=False)))
        assert response.status_code == 422, record
        assert response.headers["content-type"] == "application/json" and validation_body(result)
        assert [(item["loc"], item["type"]) for item in result["detail"]] == [(field, "bool_type")]
        assert not {"location", "set-cookie", "content-disposition"} & set(response.headers)
        assert snapshot() == after == before
        if operation == "settings":
            assert record["reader_status"] == 404

    if operation == "create":
        for flag in (None, False, True):
            candidate = {"project": project} if flag is None else body(flag)
            created = call(method, route, 201, candidate)
            target = "/api/documents/" + created["id"]
            saved = call(
                "POST",
                target + "/revisions",
                201,
                {
                    "title": "正常文書",
                    "expected": created["sequence"],
                    "sections": [{"heading": "節", "text": "正常入力"}],
                },
            )
            login("reader")
            result = client.get(target)
            assert result.status_code == (404 if flag is True else 200)
            if result.status_code == 200:
                assert result.json()["id"] == saved["published"]
            login("owner")
    elif operation == "settings":
        # 旧版で省略した場合は現在の設定を維持し、実明示の真偽値だけを変更とする。
        for flag in (None, False, True):
            candidate = settings if flag is None else body(flag)
            saved = call(method, route, 200, candidate)
            settings["expected"] = saved["sequence"]
            assert saved["published"] == published["published"]
            login("reader")
            result = client.get(path)
            assert result.status_code == (200 if flag is False else 404)
            if flag is False:
                assert result.json()["id"] == published["published"]
            login("owner")
    elif operation == "preview":
        for flag in (None, False, True):
            candidate = {"applicant": "reader", "settings": settings} if flag is None else body(flag)
            trial = call(method, route, 200, candidate)
            assert trial["saved"]["requires_access"] is True
            assert trial["candidate"]["requires_access"] is (flag is not False)
            assert snapshot() == before
    else:
        for flag in (False, True):
            normal = call(method, route, 201, body(flag))
            assert normal["verdict"] == ("OK" if flag else "NG")
            assert normal["trace"][0]["evidence"]["holds"] is flag
            assert normal["trace"][0]["evidence"]["revision"] == published["published"]
            assert call("GET", "/api/reviews/" + normal["id"], 200) == normal

    final = snapshot()
    assert final[0][("rev", published["published"])] == before[0][("rev", published["published"])]
    assert all(final[1][key] == value for key, value in before[1].items())


def test_integer_body_contract(client, monkeypatch, tmp_path, request):
    """JSON数値の整数だけで世代・版・引用節を指定でき、型違いの指定で確定行と原本を変えない。"""
    import json

    from packages.tools.testing.request_contract import validation_body

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)
    app.dependency_overrides[principal] = lambda: ("owner", False, True)

    def snapshot():
        return db_snapshot(), {
            file.name: file.read_bytes() for file in (tmp_path / "objects").glob("*") if file.is_file()
        }

    def call(method, path, status, body=None):
        response = client.request(method, path, json=body)
        assert response.status_code == status, (method, path, response.status_code, response.text)
        return response.json()

    def invalid(method, path, body, field):
        before = snapshot()
        response = client.request(method, path, json=body)
        current = snapshot()
        receipt = {
            "method": method,
            "field": field,
            "status": response.status_code,
            "unchanged": current == before,
        }
        request.node.user_properties.append(("json_integer366", json.dumps(receipt, ensure_ascii=False)))
        assert response.status_code == 422, receipt
        data = response.json()
        assert validation_body(data) and response.headers["content-type"] == "application/json"
        assert len(data["detail"]) == 1 and data["detail"][0]["loc"] == ["body", *field]
        assert not {"location", "set-cookie", "content-disposition"} & set(response.headers)
        assert current == before

    schema = app.openapi()["components"]["schemas"]
    assert schema["ProfileUpdate"]["properties"]["expected"]["type"] == "integer"
    assert schema["PersonalDraft"]["properties"]["generation"]["type"] == "integer"
    assert schema["Fact"]["properties"]["section"]["type"] == "integer"
    assert schema["Fact"]["properties"]["section"]["minimum"] == 1
    profile = "/api/profile"
    body = {"name": "本人", "display_name": "本人表示"}
    assert call("GET", profile, 200)["generation"] == 0
    for raw in (False, "0", "-0", 0.5, None, {}, []):
        invalid("PUT", profile, body | {"expected": raw}, ["expected"])
    assert call("PUT", profile, 200, body | {"expected": 0})["generation"] == 1
    # 積分値の小数表現・指数表現もOpenAPI integerとして受け付ける。
    assert call("PUT", profile, 200, body | {"expected": 1.0})["generation"] == 2
    encoded = json.dumps(body, ensure_ascii=False)[:-1] + ', "expected": 2e0}'
    response = client.put(profile, content=encoded.encode(), headers={"content-type": "application/json"})
    assert response.status_code == 200 and response.json()["generation"] == 3
    before = snapshot()
    for stale in (-1, 0, 2**53 - 1, 2**63 - 1):
        response = client.put(profile, json=body | {"expected": stale})
        assert response.status_code == 409 and set(response.json()) == {"detail"}
        assert snapshot() == before

    project = call("POST", "/api/groups", 201, {"name": "整数検証", "kind": "プロジェクト", "leaders": ["owner"]})[
        "id"
    ]
    doc = call("POST", "/api/documents", 201, {"project": project})
    path = "/api/documents/" + doc["id"]
    published = call(
        "POST",
        path + "/revisions",
        201,
        {
            "title": "公開版",
            "expected": doc["sequence"],
            "sections": [{"heading": "節", "text": "確定本文"}],
            "attachments": [{"name": "manual.txt", "data": "YWJj"}],
        },
    )
    draft = {"title": "個人作業", "text": "個人下書き", "expected": published["sequence"], "generation": 0}
    draft_path = path + "/personal-draft"
    for field in ("expected", "generation"):
        for raw in (False, True, str(draft[field]), draft[field] + 0.5):
            invalid("PUT", draft_path, draft | {field: raw}, [field])
    assert call("PUT", draft_path, 200, draft)["generation"] == 1
    invalid("PUT", draft_path, draft | {"generation": True}, ["generation"])
    assert call("PUT", draft_path, 200, draft | {"generation": 1.0})["generation"] == 2
    assert call("GET", path, 200)["id"] == published["published"]
    rule = call("POST", "/api/rules", 201, {"project": project, "title": "規程", "checks": ["項目"]})
    # 自己承認は禁止されるため別の適格リーダーへ切替えて承認する。
    group = next(item for item in call("GET", "/api/groups", 200) if item["id"] == project)
    call(
        "PUT",
        "/api/groups/" + project,
        200,
        {
            "name": group["name"],
            "kind": group["kind"],
            "leaders": ["owner", "reviewer"],
            "expected": group["generation"],
        },
    )
    app.dependency_overrides[principal] = lambda: ("reviewer", False, False)
    rule_path = "/api/rules/" + rule["id"]
    call("POST", rule_path + "/approve", 200)
    fact = {
        "check": "項目",
        "document": doc["id"],
        "revision": published["published"],
        "quote": "確定本文",
        "holds": True,
    }
    for section in (True, "1", 1.5, 0, -1, None, {}):
        invalid("POST", rule_path + "/reviews", {"facts": [fact | {"section": section}]}, ["facts", 0, "section"])
    result = call("POST", rule_path + "/reviews", 201, {"facts": [fact | {"section": 1.0}]})
    assert result["verdict"] == "OK" and result["trace"][0]["evidence"]["section"] == 1


def test_openapi_attachment_header_contract(client, checked_response, monkeypatch, tmp_path, expected_error):
    """旧添付とUnicode名の実取得・必須ヘッダー、版指定・閲覧失効時の原本不変を照合する。"""
    import json
    import re
    from copy import deepcopy
    from urllib.parse import quote

    from packages.tools.testing.http_contracts import negative_operations
    from packages.tools.testing.http_trace import ATTACHMENT_HEADER_CONTRACT, CASE_OPERATIONS
    from packages.tools.testing.request_contract import ATTACHMENT_PATH, attachment_response_contract

    for env in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(env, raising=False)
    specification = app.openapi()
    attachment_response_contract(specification)
    headers = specification["paths"][ATTACHMENT_PATH]["get"]["responses"]["200"]["headers"]
    pattern = headers["Content-Disposition"]["schema"]["pattern"]
    encoded_header = "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86%20%27100%25%22.txt"
    assert re.search(pattern, "attachment; filename*=UTF-8''file.txt")
    assert re.search(pattern, encoded_header)
    for invalid in (
        "attachment;",
        "inline; filename=manual.txt",
        "attachment; filename=manual.txt",
        "attachment; filename*=UTF-8''",
        "attachment; filename*=UTF-8''%g1",
        "attachment; filename*=UTF-8''file name",
        encoded_header + "; filename=other.txt",
        encoded_header + "\r\n",
        encoded_header + "\n",
    ):
        assert re.search(pattern, invalid) is None

    # OpenAPIの任意化・媒体やパターンの誤設定を見逃さない。実APIの契約は変更しない。
    for mode in ("prefix", "required", "cache", "binary", "leaked-error"):
        broken = deepcopy(specification)
        responses = broken["paths"][ATTACHMENT_PATH]["get"]["responses"]
        success = responses["200"]
        if mode == "prefix":
            success["headers"]["Content-Disposition"]["schema"]["pattern"] = "^attachment;"
        elif mode == "required":
            success["headers"]["Content-Disposition"]["required"] = False
        elif mode == "cache":
            success["headers"].pop("Cache-Control")
        elif mode == "binary":
            success["content"] = {"application/json": {"schema": {"type": "string"}}}
        else:
            responses["404"]["headers"] = deepcopy(headers)
        with expected_error(ValueError, match="添付応答の"):
            attachment_response_contract(broken)

    def snapshot():
        return db_snapshot(), {
            item.name: item.read_bytes() for item in (tmp_path / "objects").glob("*") if item.is_file()
        }

    project, url, original = contract_fixture(client)
    name = "手順 '100%\".txt"
    publish = client.post(
        url + "/revisions",
        json={
            "title": "Unicode添付の確定版",
            "expected": original["sequence"],
            "sections": [{"heading": "節", "text": "本文"}],
            "attachments": [{"name": name, "data": "YWJj"}],
        },
    )
    assert publish.status_code == 201, publish.text
    revised = publish.json()
    revision_id = revised["published"]
    assert original["published"] != revision_id
    app.dependency_overrides[principal] = lambda: ("reader", False, False)

    def adds_one_download(before, current, revision_id):
        old, new = ({(row[0], row[1]): row for row in state[0]} for state in (before, current))
        added = new.keys() - old.keys()
        if (
            before[1] != current[1]
            or any(new.get(key) != previous for key, previous in old.items())
            or sorted(kind for kind, _ in added) != ["audit", "audit-trace"]
        ):
            return False
        event_key = next(key for key in added if key[0] == "audit")
        event = json.loads(new[event_key][3])
        index = json.loads(new[next(key for key in added if key[0] == "audit-trace")][3])
        return (
            event["id"] == event_key[1]
            and event["document"] == revised["id"]
            and event["revision"] == revision_id
            and event["actor"] == "reader"
            and event["kind"] == "添付取得"
            and index["event"] == event["id"]
        )

    path = url + "/attachments/" + quote(name, safe="")
    before = snapshot()
    expected = b"abc", "application/octet-stream", "private, no-store", encoded_header
    with checked_response("unicode-download", path, params={"revision": revision_id}) as response:
        seen = (
            response.content,
            response.headers["content-type"],
            response.headers["cache-control"],
            response.headers["content-disposition"],
        )
        assert seen == expected
        assert adds_one_download(before, snapshot(), revision_id)

    def denied(key, target, options, reason):
        before = snapshot()
        expected = "application/json", True, {"detail": reason}
        with checked_response(key, target, **options) as response:
            seen = (
                response.headers["content-type"],
                not {"content-disposition", "location", "set-cookie"} & set(response.headers),
                response.json(),
            )
            assert seen == expected
            assert snapshot() == before

    denied(
        "unicode-name-missing",
        url + "/attachments/" + quote(name + "なし", safe=""),
        {"params": {"revision": revision_id}},
        "添付が見つかりません。",
    )
    denied(
        "unicode-stale-revision",
        path,
        {"params": {"revision": original["published"]}},
        "この版を参照できません。",
    )
    app.dependency_overrides[principal] = lambda: ("manager", False, True)
    changed = client.put(
        url + "/settings",
        json={"project": project, "viewers": [project], "expected": revised["sequence"]},
    )
    assert changed.status_code == 200 and changed.json()["published"] == revision_id
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    denied("unicode-access-revoked", path, {"params": {"revision": revision_id}}, "文書が見つかりません。")

    # 同じ経路の既存ASCII成功や一般拒否があっても、個別の実測を省略できない。
    with monkeypatch.context() as local:
        registered = CASE_OPERATIONS[ATTACHMENT_HEADER_CONTRACT]
        local.setitem(
            CASE_OPERATIONS,
            ATTACHMENT_HEADER_CONTRACT,
            {key: value for key, value in registered.items() if key != "unicode-download"},
        )
        with expected_error(ValueError, match="添付応答ヘッダーと秘匿"):
            negative_operations(specification)
