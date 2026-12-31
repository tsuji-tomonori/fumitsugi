"""公開契約の全量母集団と共通応答を独立に固定する。"""

# 操作の追加・削除・本文契約の付け替えは明示的なレビュー対象。
ROUTES = (
    ("GET", "/api/me", None),
    ("GET", "/api/profile", None),
    ("PUT", "/api/profile", "ProfileUpdate"),
    ("GET", "/api/metadata", None),
    ("PUT", "/api/metadata/{key}", "MetadataField"),
    ("GET", "/api/approval-policy", None),
    ("PUT", "/api/approval-policy", "RouteSettings"),
    ("GET", "/api/access-requests", None),
    ("POST", "/api/documents/{key}/access-requests", None),
    ("POST", "/api/access-requests/{key}/votes", "AccessVote"),
    ("POST", "/api/access-requests/{key}/withdrawal", "ExpectedGeneration"),
    ("POST", "/api/documents/{key}/withdrawal", "ExpectedGeneration"),
    ("POST", "/api/access-requests/{key}/revocation", "ExpectedGeneration"),
    ("GET", "/api/groups", None),
    ("POST", "/api/groups", "Group"),
    ("POST", "/api/organization-changes/preview", "OrganizationChange"),
    ("POST", "/api/organization-changes", "ConfirmChange"),
    ("POST", "/api/invitations", "Invitation"),
    ("GET", "/api/groups/{key}/members", None),
    ("PUT", "/api/groups/{key}", "Group"),
    ("POST", "/api/documents", "Document"),
    ("GET", "/api/documents", None),
    ("PUT", "/api/documents/{key}/settings", "Document"),
    ("POST", "/api/documents/{key}/approval-preview", "ApprovalPreview-Input"),
    ("GET", "/api/catalog", None),
    ("GET", "/api/shelf", None),
    ("PUT", "/api/shelf/{key}", "ShelfChange"),
    ("GET", "/api/documents/{key}", None),
    ("GET", "/api/documents/{key}/attachments/{name}", None),
    ("POST", "/api/documents/{key}/office", "OfficeCommand"),
    ("POST", "/api/documents/{key}/revisions", "Revision"),
    ("POST", "/api/documents/{key}/votes", "Vote"),
    ("GET", "/api/documents/{key}/metrics", None),
    ("GET", "/api/documents/{key}/audit", None),
    ("GET", "/api/activity", None),
    ("GET", "/api/activity/{trace}", None),
    ("POST", "/api/activity/{trace}/inquiries", None),
    ("GET", "/api/inquiries", None),
    ("GET", "/api/inquiry-threads", None),
    ("POST", "/api/inquiry-threads/{key}", "InquiryAction"),
    ("POST", "/api/search", "Query"),
    ("POST", "/api/answers", "AnswerQuery"),
    ("GET", "/api/usage", None),
    ("GET", "/api/audit-records", None),
    ("POST", "/api/audit-export", None),
    ("GET", "/api/documents/{key}/personal-draft", None),
    ("PUT", "/api/documents/{key}/personal-draft", "PersonalDraft"),
    ("GET", "/api/documents/{key}/versions", None),
    ("GET", "/api/documents/{key}/versions/{revision}", None),
    ("POST", "/api/documents/{key}/publication", "PublicationControl"),
    ("GET", "/api/messages", None),
    ("PUT", "/api/messages/{key}/read", None),
    ("POST", "/api/bulletins", "Bulletin"),
    ("GET", "/api/notices", None),
    ("GET", "/api/rules", None),
    ("POST", "/api/rules", "Rule"),
    ("POST", "/api/rules/{key}/approve", None),
    ("POST", "/api/rules/{key}/reviews", "Evaluation"),
    ("GET", "/api/reviews/{key}", None),
)

COMMON_STATUS = (401, 403, 404, 500, 503)
ERROR_SCHEMA = {"application/json": {"schema": {"$ref": "#/components/schemas/ErrorDetail"}}}


def catalog_view_compatibility(spec):
    """従来の一覧・能力通知を壊さず、明示した一覧の入力と対応能力を固定する。"""
    views = [
        parameter
        for parameter in spec["paths"]["/api/catalog"]["get"].get("parameters", ())
        if parameter["in"] == "query" and parameter["name"] == "view"
    ]
    if (
        len(views) != 1
        or views[0].get("required") is not False
        or {key: value for key, value in views[0]["schema"].items() if key != "title"}
        != {"type": "string", "enum": ["public", "workspace", "metrics"], "default": "public"}
    ):
        raise ValueError("一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。")
    page = spec["components"]["schemas"]["CatalogPage"]
    response = spec["paths"]["/api/catalog"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]
    if (
        response != {"$ref": "#/components/schemas/CatalogPage"}
        or "pending_total" in page.get("required", ())
        or {
            key: value
            for key, value in page.get("properties", {}).get("pending_total", {}).items()
            if key != "title"
        }
        != {"anyOf": [{"type": "integer"}, {"type": "null"}]}
    ):
        raise ValueError("一覧の承認待ち件数の任意・整数応答契約が変更されています。")
    identity = spec["components"]["schemas"]["Identity"]
    response = spec["paths"]["/api/me"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]
    if response != {"$ref": "#/components/schemas/Identity"}:
        raise ValueError("一覧能力の本人応答契約が変更されています。")
    for capability in ("catalog_paging", "catalog_views"):
        shape = identity.get("properties", {}).get(capability, {})
        if capability in identity.get("required", ()) or {
            key: value for key, value in shape.items() if key != "title"
        } != {"anyOf": [{"type": "boolean", "const": True}, {"type": "null"}]}:
            raise ValueError(f"一覧能力の任意・真値限定の応答契約が変更されています: {capability}")


def profile_contact_contract(spec):
    """本人連絡先を確認済み状態に限定し、従来の連絡先なし応答も保持する。"""
    operation = spec["paths"]["/api/profile"]["get"]["responses"]["200"]
    schema = spec["components"]["schemas"]["OwnProfileContact"]
    expected = [
        {"not": {"anyOf": [{"required": ["contact_status"]}, {"required": ["verified_contact"]}]}},
        {
            "required": ["contact_status"],
            "properties": {"contact_status": {"const": "未確認"}},
            "not": {"required": ["verified_contact"]},
        },
        {
            "required": ["contact_status", "verified_contact"],
            "properties": {"contact_status": {"const": "確認済み"}, "verified_contact": {"type": "string"}},
        },
    ]
    if (
        operation["content"]
        != {"application/json": {"schema": {"$ref": "#/components/schemas/OwnProfileContact"}}}
        or operation.get("headers") != {"Cache-Control": {"schema": {"const": "private, no-store"}}}
        or schema.get("oneOf") != expected
        or schema.get("additionalProperties") is not False
        or schema.get("type") != "object"
        or set(schema.get("required", ())) != {"id", "name", "display_name", "generation"}
        or set(schema["properties"])
        != {"id", "name", "display_name", "generation", "contact_status", "verified_contact"}
        or {key: value for key, value in schema["properties"]["verified_contact"].items() if key != "title"}
        != {
            "anyOf": [
                {"type": "string", "maxLength": 254, "pattern": r"^[^@\s]+@[^@\s]+\.[^@\s]+$"},
                {"type": "null"},
            ]
        }
        or {key: value for key, value in schema["properties"]["contact_status"].items() if key != "title"}
        != {"anyOf": [{"type": "string", "enum": ["確認済み", "未確認"]}, {"type": "null"}]}
    ):
        raise ValueError("本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。")


ARCHIVE = "/api/documents/{key}/versions/{revision}"
ARCHIVE_RESPONSE_DIGESTS = {
    "ArchivedVersion": "4f96cd8da0ed64496c53fae6873f1f6a5a51519f860269eaefc32ca1114dc51c",
    "DocumentVersion": "1722f08cc397de94b02741dca9b97572efb7790765cda505a7547e93938694b3",
    "JsonValue": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a",
    "NativeChange": "b6691a8ec45f1342775aa3e07785b56c10f4481f37583ae46042f9dcf7b7b32f",
    "PublicationComparison": "049970b3e31c892de3d2d266727f27fcb5e6e335c38bd0b9cd6bdaaae3946271",
    "SectionContent": "34962bf80ac798c7b2dba7ed9cc3287d82a820bf0172b3ebe4f0dd1701f2fed3",
    "TextChange": "d82f8571595188f371272dcc1a3db87399ab726679a3e6ba717af2e23fed9ef5",
}


CITATION_RESPONSE_DIGESTS = {
    "Citation": "66b22212bb6be8b76218a40c4b6ddcf63d85633274f60dc15b2c1c785a9e5b1e",
    "NativeCitation": "01355332e09b4881be837cce8b326dae049253a1ed7dab4d869f181635e12672",
    "Answer": "7ad475dc1d4e3e646d0005e985f63b0633824fb89941c923f2fc3ed2ba9cdb90",
}


def citation_response_contract(spec):
    """従来の本文引用を保ち、任意の表・集計・グラフの位置情報だけを追加する応答契約。"""
    from packages.tools.testing.body_contract import fingerprint

    schemas = spec["components"]["schemas"]
    for name, expected in CITATION_RESPONSE_DIGESTS.items():
        if name not in schemas or fingerprint(schemas[name]) != expected:
            raise ValueError(f"本文・表計算の引用応答形状が変更されています: {name}")
    search = spec["paths"]["/api/search"]["post"]["responses"]["200"]["content"]["application/json"]["schema"]
    answer = spec["paths"]["/api/answers"]["post"]["responses"]["200"]["content"]["application/json"]["schema"]
    if {key: value for key, value in search.items() if key != "title"} != {
        "type": "array",
        "items": {"$ref": "#/components/schemas/Citation"},
    } or answer != {"$ref": "#/components/schemas/Answer"}:
        raise ValueError("検索と回答の引用応答契約が変更されています。")


def archive_response_contract(spec):
    """本文入力指紋とは別に、固定履歴・審査差分の応答形を独立に固定する。"""
    from packages.tools.testing.body_contract import fingerprint

    operation = spec["paths"][ARCHIVE]["get"]
    responses = operation["responses"]
    if (
        "requestBody" in operation
        or operation["parameters"]
        != [
            {"name": "key", "in": "path", "required": True, "schema": {"type": "string", "title": "Key"}},
            {
                "name": "revision",
                "in": "path",
                "required": True,
                "schema": {"type": "string", "pattern": "^[0-9a-f]{32}$", "title": "Revision"},
            },
        ]
        or responses["200"]["content"]
        != {"application/json": {"schema": {"$ref": "#/components/schemas/ArchivedVersion"}}}
        or responses.get("409", {}).get("content") != ERROR_SCHEMA
    ):
        raise ValueError("公開履歴の入力・応答契約が変更されています。")
    schemas = spec["components"]["schemas"]
    for name, expected in ARCHIVE_RESPONSE_DIGESTS.items():
        if name not in schemas or fingerprint(schemas[name]) != expected:
            raise ValueError(f"公開履歴・審査差分の応答形状が変更されています: {name}")


ATTACHMENT_PATH = "/api/documents/{key}/attachments/{name}"
ATTACHMENT_HEADER_RECEIPTS = {
    "unicode-download": ("GET", ATTACHMENT_PATH, 200),
    "unicode-name-missing": ("GET", ATTACHMENT_PATH, 404),
    "unicode-stale-revision": ("GET", ATTACHMENT_PATH, 404),
    "unicode-access-revoked": ("GET", ATTACHMENT_PATH, 404),
}


def attachment_response_contract(spec):
    """添付の媒体・UTF-8ファイル名・キャッシュ禁止を実応答と別に固定する。"""
    responses = spec["paths"][ATTACHMENT_PATH]["get"]["responses"]
    success = responses["200"]
    if (
        success.get("content") != {"application/octet-stream": {"schema": {"type": "string", "format": "binary"}}}
        or success.get("headers")
        != {
            "Cache-Control": {"required": True, "schema": {"const": "private, no-store"}},
            "Content-Disposition": {
                "required": True,
                "schema": {
                    "type": "string",
                    "pattern": r"^attachment; filename\*=UTF-8''(?:[A-Za-z0-9_.~-]|%[0-9A-F]{2})+$(?![\s\S])",
                },
            },
        }
        or any(
            any(name.lower() == "content-disposition" for name in responses[str(status)].get("headers", {}))
            for status in (401, 403, 404, 409, 500, 503)
        )
    ):
        raise ValueError("添付応答のバイナリ・キャッシュ禁止・ファイル名ヘッダーの契約が変更されています。")


def route_inventory(spec):
    actual = {}
    for path, methods in spec["paths"].items():
        for method, operation in methods.items():
            if "operationId" not in operation:
                continue
            body = operation.get("requestBody")
            reference = body["content"]["application/json"]["schema"]["$ref"] if body else ""
            actual[method.upper(), path] = reference.rsplit("/", 1)[-1] or None
            for status in COMMON_STATUS:
                if operation["responses"].get(str(status), {}).get("content") != ERROR_SCHEMA:
                    raise ValueError(f"共通HTTP応答契約の変更: {method} {path} → {status}")
    expected = {(method, path): model for method, path, model in ROUTES}
    if actual != expected:
        raise ValueError(f"公開HTTP操作・入力の母集団差分: {sorted(actual.keys() ^ expected.keys())}")
    if spec.get("security") != [{"accessToken": [], "browserSession": []}]:
        raise ValueError("認証資格情報を同時に必要とするHTTP契約が変更されています。")
    schemas = spec["components"]["schemas"]
    simple, errors, item = (schemas[name] for name in ("ErrorDetail", "HTTPValidationError", "ValidationError"))
    if (
        simple.get("additionalProperties") is not False
        or simple.get("required") != ["detail"]
        or set(simple["properties"]) != {"detail"}
        or simple["properties"]["detail"].get("type") != "string"
        or errors.get("additionalProperties") is not False
        or errors.get("required") != ["detail"]
        or set(errors["properties"]) != {"detail"}
        or errors["properties"]["detail"].get("items") != {"$ref": "#/components/schemas/ValidationError"}
        or item.get("additionalProperties") is not False
        or set(item["required"]) != {"loc", "msg", "type"}
        or set(item["properties"]) != {"loc", "msg", "type", "input", "ctx"}
        or item["properties"]["loc"].get("items") != {"anyOf": [{"type": "string"}, {"type": "integer"}]}
        or any(item["properties"][name].get("type") != "string" for name in ("msg", "type"))
        or item["properties"]["ctx"].get("type") != "object"
    ):
        raise ValueError("HTTPエラー本文の型・必須項目・追加項目禁止の契約が変更されています。")
    operation = spec["paths"]["/api/activity/{trace}/inquiries"]["post"]
    proofs = [parameter for parameter in operation.get("parameters", ()) if parameter["in"] == "header"]
    if (
        len(proofs) != 1
        or proofs[0].get("name") != "X-Fumitsugi-Answer"
        or proofs[0].get("required") is not False
        or proofs[0]["schema"].get("anyOf") != [{"type": "string"}, {"type": "null"}]
        or "requestBody" in operation
        or operation.get("x-answer-proof")
        != {"scope": "self", "bound_to": ["subject", "trace"], "invalid_status": 404, "request_body": False}
    ):
        raise ValueError("回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。")
    catalog_view_compatibility(spec)
    archive_response_contract(spec)
    citation_response_contract(spec)
    profile_contact_contract(spec)
    attachment_response_contract(spec)
    return expected


def operation_key(method, path, response):
    return f"{method} {path} → {response}"


# 既存のURL制約の正常側と連絡先照合は、負例とは別に同一版の実行を要求する。
# 新旧一覧の実HTTP根拠は従来の本人・入力正例とは独立に固定する。
CATALOG_VIEW_RECEIPTS = {
    **{
        actor + "-" + key: route
        for actor in ("reviewer", "owner", "outsider")
        for key, route in (
            ("identity-enabled", ("GET", "/api/me", 200)),
            ("identity-omitted", ("GET", "/api/me", 200)),
            ("identity-disabled", ("GET", "/api/me", 200)),
            ("workspace-first", ("GET", "/api/catalog", 200)),
            ("metrics-first", ("GET", "/api/catalog", 200)),
            ("public-omitted", ("GET", "/api/catalog", 200)),
            ("public-explicit", ("GET", "/api/catalog", 200)),
        )
    },
    **{"revoked-" + view: ("GET", "/api/catalog", 200) for view in ("workspace", "metrics")},
}

CITATION_RECEIPTS = {
    "legacy-search": ("POST", "/api/search", 200),
    "legacy-answer": ("POST", "/api/answers", 200),
    "native-search": ("POST", "/api/search", 200),
    "native-answer": ("POST", "/api/answers", 200),
    "revoked-search": ("POST", "/api/search", 200),
    "revoked-answer": ("POST", "/api/answers", 200),
}

ARCHIVE_RECEIPTS = {
    "archive-native": ("GET", ARCHIVE, 200),
    "archive-reader": ("GET", ARCHIVE, 403),
    "archive-missing-document": ("GET", ARCHIVE, 404),
    "archive-missing-version": ("GET", ARCHIVE, 404),
    "archive-other-document": ("GET", ARCHIVE, 404),
    "archive-pending-version": ("GET", ARCHIVE, 404),
    "archive-invalid-revision": ("GET", ARCHIVE, 422),
    "archive-corrupt-derivation": ("GET", ARCHIVE, 409),
    "archive-digest-changed": ("GET", ARCHIVE, 409),
    "archive-access-lost": ("GET", ARCHIVE, 403),
}

INCOMPLETE_REVISION_RECEIPTS = {
    "current": ("GET", "/api/documents/{key}", 409),
    "attachment": ("GET", "/api/documents/{key}/attachments/{name}", 409),
    "archive": ("GET", ARCHIVE, 409),
    "workspace": ("GET", "/api/documents/{key}", 409),
}
INCOMPLETE_REVISION_FAULTS = ("missing-sections", "missing-heading")


POSITIVE_RECEIPTS = {
    "profile-padded-max": ("PUT", "/api/profile", 200),
    "contact-false": ("GET", "/api/profile", 200),
    "contact-true": ("GET", "/api/profile", 200),
    "contact-unavailable": ("GET", "/api/profile", 503),
    "identity-catalog-true": ("GET", "/api/me", 200),
    "identity-catalog-false": ("GET", "/api/me", 200),
    "catalog-zero-maxrefs": ("GET", "/api/catalog", 200),
    "catalog-page-max": ("GET", "/api/catalog", 200),
    "document-filter": ("GET", "/api/documents", 200),
    "workspace-true": ("GET", "/api/documents/{key}", 200),
    "favorite-empty": ("GET", "/api/shelf", 200),
    "recent-read": ("GET", "/api/shelf", 200),
    "notice-min": ("GET", "/api/notices", 200),
    "notice-max": ("GET", "/api/notices", 200),
    "search-padded": ("POST", "/api/search", 200),
}

# 実際にキーまたは本文の参照先を検索して404を返す操作の追加境界。
MISSING_TARGETS = (
    ("POST", "/api/documents/{key}/access-requests"),
    ("POST", "/api/access-requests/{key}/withdrawal"),
    ("POST", "/api/documents/{key}/withdrawal"),
    ("POST", "/api/access-requests/{key}/revocation"),
    ("POST", "/api/groups"),
    ("POST", "/api/organization-changes/preview"),
    ("POST", "/api/organization-changes"),
    ("PUT", "/api/groups/{key}"),
    ("POST", "/api/documents"),
    ("PUT", "/api/documents/{key}/settings"),
    ("POST", "/api/documents/{key}/approval-preview"),
    ("POST", "/api/documents/{key}/office"),
    ("POST", "/api/documents/{key}/revisions"),
    ("POST", "/api/documents/{key}/votes"),
    ("GET", "/api/documents/{key}/metrics"),
    ("GET", "/api/documents/{key}/audit"),
    ("GET", "/api/documents/{key}/personal-draft"),
    ("PUT", "/api/documents/{key}/personal-draft"),
    ("GET", "/api/documents/{key}/versions"),
    ("POST", "/api/documents/{key}/publication"),
    ("POST", "/api/bulletins"),
    ("POST", "/api/rules"),
    ("POST", "/api/rules/{key}/approve"),
    ("POST", "/api/rules/{key}/reviews"),
    ("GET", "/api/reviews/{key}"),
)
STALE_PREVIEW = ("POST", "/api/documents/{key}/approval-preview", 409)

# 一覧・本人の取得などは共通404定義を持つが、正常な不存在を404とは扱わない。
# 読み取り中に参照整合性障害が生じる等の個別404は、この台帳では未実測のままにする。
DECLARED_ONLY_404 = {
    ("GET", "/api/me"): "本人識別・共通応答",
    ("GET", "/api/profile"): "本人情報が未登録でも既定値を返す",
    ("PUT", "/api/profile"): "本人情報の初回登録を許す",
    ("GET", "/api/metadata"): "設定一覧",
    ("PUT", "/api/metadata/{key}"): "新しい属性キーの登録を許す",
    ("GET", "/api/approval-policy"): "全体設定の初期値",
    ("PUT", "/api/approval-policy"): "全体設定の更新",
    ("GET", "/api/access-requests"): "本人・担当の申請一覧",
    ("GET", "/api/groups"): "表示可能な組織一覧",
    ("POST", "/api/invitations"): "本人照合先の異常は別の503・競合409",
    ("GET", "/api/documents"): "文書の絞込みが空でも空一覧",
    ("GET", "/api/catalog"): "検索・参照先候補が空でも空一覧",
    ("GET", "/api/shelf"): "本人の履歴・お気に入り一覧",
    ("GET", "/api/activity"): "本人・組織の履歴一覧",
    ("GET", "/api/inquiries"): "受付一覧",
    ("GET", "/api/inquiry-threads"): "照会可能な依頼一覧",
    ("POST", "/api/search"): "検索結果が空でも空一覧",
    ("POST", "/api/answers"): "対象がない場合は根拠不足",
    ("GET", "/api/usage"): "期間内の利用集計",
    ("GET", "/api/audit-records"): "監査の抽出一覧",
    ("POST", "/api/audit-export"): "監査の抽出結果の出力",
    ("GET", "/api/messages"): "本人への通知一覧",
    ("GET", "/api/notices"): "表示可能な周知文書一覧",
    ("GET", "/api/rules"): "所属の規程一覧",
}
# FastAPIが文字列keyだけの経路にも422を生成する。keyに型・長さの検証はなく、不存在は404となる。
# 実際の422を観測した経路や入力本文・型付き条件が加わった経路には適用しない。
DECLARED_ONLY_422 = {
    ("GET", "/api/documents/{key}/personal-draft"),
    ("GET", "/api/documents/{key}/versions"),
    ("PUT", "/api/messages/{key}/read"),
    ("POST", "/api/rules/{key}/approve"),
    ("GET", "/api/reviews/{key}"),
}
DEPENDENCY_503 = {("GET", "/api/profile"), ("POST", "/api/invitations")}


def unmeasured_reason(method, path, status):
    reason = DECLARED_ONLY_404.get((method, path)) if status == "404" else None
    if status == "422" and (method, path) in DECLARED_ONLY_422:
        reason = "文字列keyのみの自動生成応答定義。不存在は404、個別422は未実測"
    if status == "503" and (method, path) not in DEPENDENCY_503:
        reason = "全操作への共通障害応答定義。個別依存先503は未登録"
    return "宣言のみ・個別未実測" + ("（" + reason + "）" if reason else "")


def validation_body(body):
    return (
        isinstance(body, dict)
        and set(body) == {"detail"}
        and isinstance(body["detail"], list)
        and bool(body["detail"])
        and all(
            isinstance(error, dict)
            and {"loc", "msg", "type"} <= set(error) <= {"loc", "msg", "type", "input", "ctx"}
            and isinstance(error["loc"], list)
            and all(type(part) in {str, int} for part in error["loc"])
            and isinstance(error["msg"], str)
            and isinstance(error["type"], str)
            and ("ctx" not in error or isinstance(error["ctx"], dict))
            for error in body["detail"]
        )
    )


# 本文オブジェクト内の型境界とは独立に、HTTP本文の外形・媒体・認証を検証する。
ENVELOPE_VARIANTS = {
    "missing": "missing",
    "json-null": "model_attributes_type",
    "json-array": "model_attributes_type",
    "malformed-json": "json_invalid",
    "plain-text": "model_attributes_type",
    "no-content-type": "model_attributes_type",
}


def envelope_receipts():
    return {
        **{operation_key(method, path, 401) + ":anonymous": (method, path, 401) for method, path, _ in ROUTES},
        **{
            operation_key(method, path, 422) + ":" + variant: (method, path, 422)
            for method, path, model in ROUTES
            if model
            for variant in ENVELOPE_VARIANTS
        },
        "legacy-profile-json": ("PUT", "/api/profile", 200),
        "explicit-profile-json": ("PUT", "/api/profile", 200),
    }


ROLE_BOUNDARIES = {
    "nonadmin-policy-read": ("GET", "/api/approval-policy", 403),
    "nonadmin-policy-write": ("PUT", "/api/approval-policy", 403),
    "outside-parent-create": ("POST", "/api/groups", 403),
    "member-group-edit": ("PUT", "/api/groups/{key}", 403),
    "outside-document-create": ("POST", "/api/documents", 403),
    "admin-not-member-create": ("POST", "/api/documents", 403),
    "outside-document-settings": ("PUT", "/api/documents/{key}/settings", 403),
    "member-document-settings": ("PUT", "/api/documents/{key}/settings", 403),
    "member-approval-preview": ("POST", "/api/documents/{key}/approval-preview", 403),
    "owner-other-applicant-preview": ("POST", "/api/documents/{key}/approval-preview", 403),
    "outside-publication-control": ("POST", "/api/documents/{key}/publication", 403),
    "member-publication-control": ("POST", "/api/documents/{key}/publication", 403),
    "outside-rule-create": ("POST", "/api/rules", 403),
    "leader-self-approve": ("POST", "/api/rules/{key}/approve", 403),
    "member-rule-approve": ("POST", "/api/rules/{key}/approve", 403),
    "member-rule-evaluate": ("POST", "/api/rules/{key}/reviews", 403),
    "leader-unapproved-evaluate": ("POST", "/api/rules/{key}/reviews", 403),
    "outside-review-replay": ("GET", "/api/reviews/{key}", 403),
    "outside-roster-hidden": ("GET", "/api/groups/{key}/members", 404),
    "absent-roster-hidden": ("GET", "/api/groups/{key}/members", 404),
}


# 共通の停止403と別に、主体別の403が必要でない操作には実装上の理由を固定する。
# scope/作業版などの条件で403を返す経路は、ここへ入れず個別実測を要求する。
NO_DIRECT_FORBIDDEN = {
    ("GET", "/api/metadata"): "api.metadata：利用中の認証済み本人への定義一覧。",
    ("GET", "/api/access-requests"): "governance.access_requests：本人または現在の担当だけの一覧。",
    (
        "POST",
        "/api/documents/{key}/access-requests",
    ): "governance.request_access：公開対象・申請可否の秘匿404。設定不成立422・停止/競合409は別。",
    ("GET", "/api/groups"): "governance.groups：現在の表示可能組織だけの一覧。",
    ("GET", "/api/groups/{key}/members"): "directory.roster：権限不足と不存在は同じ404。",
    ("GET", "/api/documents"): "wiki.page：閲覧または作業対象だけの一覧。",
    ("GET", "/api/catalog"): "catalog.page：表示対象・引用可能範囲を絞った一覧。",
    ("GET", "/api/shelf"): "activity.shelf：本人の履歴・お気に入りから閲覧可の対象だけ。",
    ("PUT", "/api/shelf/{key}"): "activity.bookmark→wiki.readable_revision：公開版に限り対象を秘匿404。",
    ("GET", "/api/inquiry-threads"): "activity.threads：本人または運営に絞った一覧と個別項目の投影。",
    ("POST", "/api/search"): "api.search/current_hits：現在の閲覧資格を満たす結果だけを返す。",
    ("POST", "/api/answers"): "api.answer/current_hits：閲覧可能な引用だけ、対象なしは根拠不足。",
    ("GET", "/api/usage"): "insights.report：可視かつ所有者または現在の組織監査権限を満たす行だけ。",
    ("GET", "/api/messages"): "messages.feed：本人に表示可能な通知だけ。",
    ("PUT", "/api/messages/{key}/read"): "messages.feed：本人に表示されない通知を404。",
    ("GET", "/api/notices"): "wiki.page：閲覧可能な周知文書だけの一覧。",
    ("GET", "/api/rules"): "Reviews.rules：本人が所属するプロジェクトだけの規程一覧。",
}

DIRECTORY_COMMON_FAILURES = (
    "invalid-conflict-number",
    "invalid-conflict-null",
    "invalid-conflict-string",
    "malformed-json",
    "invalid-json-array",
    "function-error",
    "missing-payload",
    "invalid-payload",
    "cloud-failure",
)
DIRECTORY_BOUNDARIES = {
    **{f"invite-{key}": ("POST", "/api/invitations", 503) for key in DIRECTORY_COMMON_FAILURES},
    "invite-invalid-subject": ("POST", "/api/invitations", 503),
    "invite-missing-subject": ("POST", "/api/invitations", 503),
    **{f"contact-{key}": ("GET", "/api/profile", 503) for key in DIRECTORY_COMMON_FAILURES},
    "contact-invalid-contact": ("GET", "/api/profile", 503),
    "contact-wrong-subject": ("GET", "/api/profile", 503),
    "contact-missing-contact": ("GET", "/api/profile", 503),
    "contact-plain": ("GET", "/api/profile", 200),
    "contact-unverified": ("GET", "/api/profile", 200),
    "contact-verified-max": ("GET", "/api/profile", 200),
    "invite-conflict": ("POST", "/api/invitations", 409),
    "invite-normal": ("POST", "/api/invitations", 201),
    "invite-repeat": ("POST", "/api/invitations", 201),
}


PAGE_FRESHNESS_BOUNDARIES = {
    "catalog-recheck": ("GET", "/api/catalog", 409),
    "documents-recheck": ("GET", "/api/documents", 409),
    "notices-recheck": ("GET", "/api/notices", 409),
    "messages-recheck": ("GET", "/api/messages", 409),
    "shelf-recheck": ("GET", "/api/shelf", 409),
    "access-tasks-recheck": ("GET", "/api/access-requests", 409),
    "groups-recheck": ("GET", "/api/groups", 409),
    "roster-recheck": ("GET", "/api/groups/{key}/members", 409),
    "profile-recheck": ("GET", "/api/profile", 409),
}

SCOPE_BOUNDARIES = {
    "self-history-normal": ("GET", "/api/activity/{trace}", 200),
    "member-org-history-denied": ("GET", "/api/activity/{trace}", 403),
    "member-org-inquiry-denied": ("POST", "/api/activity/{trace}/inquiries", 403),
    "outsider-org-history-hidden": ("GET", "/api/activity/{trace}", 404),
    "outsider-org-inquiry-hidden": ("POST", "/api/activity/{trace}/inquiries", 404),
    "absent-org-history-hidden": ("GET", "/api/activity/{trace}", 404),
    "absent-org-inquiry-hidden": ("POST", "/api/activity/{trace}/inquiries", 404),
    "member-auditor-history": ("GET", "/api/activity/{trace}", 200),
    "member-auditor-inquiry": ("POST", "/api/activity/{trace}/inquiries", 200),
    "member-auditor-inquiry-repeat": ("POST", "/api/activity/{trace}/inquiries", 200),
    "revoked-auditor-history-hidden": ("GET", "/api/activity/{trace}", 404),
    "revoked-auditor-inquiry-hidden": ("POST", "/api/activity/{trace}/inquiries", 404),
    "owner-work-attachment": ("GET", "/api/documents/{key}/attachments/{name}", 200),
    "outside-work-attachment-denied": ("GET", "/api/documents/{key}/attachments/{name}", 403),
    "outside-public-attachment-hidden": ("GET", "/api/documents/{key}/attachments/{name}", 404),
    "absent-public-attachment-hidden": ("GET", "/api/documents/{key}/attachments/{name}", 404),
    "self-blocked-access-stage": ("POST", "/api/documents/{key}/access-requests", 422),
    "different-actor-access-stage": ("POST", "/api/documents/{key}/access-requests", 201),
}
