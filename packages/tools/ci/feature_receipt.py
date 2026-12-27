"""新機能の合成HTTP証跡を照合する。実配備・有効化・G6の判定には使用しない。"""

import base64
import binascii
import hashlib
import json
import re
from urllib.parse import urlsplit

FEATURES = ("approval_graph", "native_spreadsheet")
ROLES = ("owner", "approver_a", "approver_b", "reader")
SCOPE = "isolated-synthetic-only"
MAX_BYTES = 128 * 1024


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def identifier(marker_hash, domain, value):
    """利用者・文書・版の生IDを証跡に含めず、別実行との取り違えを防ぐ。"""
    if not hash_value(marker_hash) or domain not in ("actor", "document", "revision", "access"):
        raise ValueError("識別子の境界が不正です。")
    if not isinstance(value, str) or not value:
        raise ValueError("実観測の識別子がありません。")
    return digest(canonical([marker_hash, domain, value]))


def hash_value(value):
    return type(value) is str and re.fullmatch("[0-9a-f]{64}", value) is not None


def positive(value):
    return type(value) is int and value > 0


def keys(value, fields):
    return type(value) is dict and set(value) == set(fields)


def unique(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("証跡の重複キーを拒否します。")
        value[key] = item
    return value


def require(condition):
    if not condition:
        raise ValueError("新機能の合成証跡の版・試行・識別子・実観測が一致しません。")


def validate_context(context):
    require(keys(context, ("source", "run", "attempt", "job", "portal_origin", "marker_hash", "actors", "api")))
    source = context["source"]
    require(type(source) is str and re.fullmatch("[0-9a-f]{40}", source))
    require(all(positive(context[name]) for name in ("run", "attempt", "job")))
    require(hash_value(context["marker_hash"]))
    actors = context["actors"]
    require(keys(actors, ROLES) and all(hash_value(x) for x in actors.values()))
    require(len(set(actors.values())) == len(ROLES))
    origin = context["portal_origin"]
    require(type(origin) is str and re.fullmatch(r"http://127\.0\.0\.1:[1-9][0-9]{0,4}", origin))
    require(0 < urlsplit(origin).port <= 65535)
    api = context["api"]
    require(keys(api, ("source", "version", "code_sha256", "reader_contract", "formats", "enabled")))
    require(api["source"] == source and positive(api["version"]) and hash_value(api["reader_contract"]))
    require(type(api["code_sha256"]) is str)
    try:
        code = base64.b64decode(api["code_sha256"], validate=True)
    except binascii.Error as exc:
        raise ValueError("APIコード識別子が不正です。") from exc
    require(len(code) == 32 and base64.b64encode(code).decode() == api["code_sha256"])
    require(canonical(api["formats"]) == canonical({"approval_graph": 1, "native_spreadsheet": 2}))
    require(keys(api["enabled"], FEATURES) and all(type(x) is bool for x in api["enabled"].values()))


def check_http(value, actors, expected):
    """HTTP実結果を役割・対象・操作・状態に拘束する。"""
    require(hash_value(value["document"]) and hash_value(value["access"]))
    require(value["document"] != value["access"])
    require(keys(value["http"], expected))
    for stage, (role, route, method, status, resource) in expected.items():
        require(
            canonical(value["http"][stage])
            == canonical(
                {
                    "actor": actors[role],
                    "route": route,
                    "method": method,
                    "status": status,
                    "target": value[resource],
                }
            )
        )


def graph(value, actors):
    require(
        keys(
            value,
            ("document", "access", "old", "candidate", "pending", "first", "final", "http", "reader_revision"),
        )
    )
    require(
        all(hash_value(value[field]) for field in ("document", "old", "candidate", "pending", "first", "final"))
    )
    require(len({value["document"], value["old"], value["candidate"]}) == 3)
    require(value["old"] == value["pending"] == value["first"])
    require(value["candidate"] == value["final"] == value["reader_revision"])
    doc = "/api/documents/{document}"
    grant = "/api/access-requests/{access}"
    expected = {
        "publication_submit": ("owner", doc + "/revisions", "POST", 201, "document"),
        "publication_a": ("approver_a", doc + "/votes", "POST", 200, "document"),
        "publication_duplicate": ("approver_a", doc + "/votes", "POST", 409, "document"),
        "publication_b": ("approver_b", doc + "/votes", "POST", 200, "document"),
        "reader_before": ("reader", doc, "GET", 404, "document"),
        "access_submit": ("reader", doc + "/access-requests", "POST", 201, "document"),
        "access_a": ("approver_a", grant + "/votes", "POST", 200, "access"),
        "reader_half": ("reader", doc, "GET", 404, "document"),
        "access_b": ("approver_b", grant + "/votes", "POST", 200, "access"),
        "reader_after": ("reader", doc, "GET", 200, "document"),
        "revocation": ("owner", grant + "/revocation", "POST", 200, "access"),
        "reader_revoked": ("reader", doc, "GET", 404, "document"),
    }
    check_http(value, actors, expected)


def native(value, actors):
    require(
        keys(
            value,
            (
                "document",
                "access",
                "before",
                "pending",
                "after",
                "archive",
                "old_object_before",
                "old_object_after",
                "http",
            ),
        )
    )
    require(hash_value(value["document"]))
    for field in ("before", "pending", "after", "archive"):
        observed = value[field]
        require(keys(observed, ("revision", "amounts", "content_hash")))
        require(hash_value(observed["revision"]) and hash_value(observed["content_hash"]))
        amounts = [7000, 7000] if field == "after" else [6500, 6500]
        require(canonical(observed["amounts"]) == canonical(amounts))
    require(value["before"] == value["pending"] == value["archive"])
    require(value["before"]["revision"] != value["after"]["revision"])
    require(value["before"]["content_hash"] != value["after"]["content_hash"])
    require(value["document"] not in {value["before"]["revision"], value["after"]["revision"]})
    require(hash_value(value["old_object_before"]) and value["old_object_before"] == value["old_object_after"])
    doc = "/api/documents/{document}"
    grant = "/api/access-requests/{access}"
    expected = {
        "initial_submit": ("owner", doc + "/revisions", "POST", 201, "document"),
        "initial_approve": ("approver_a", doc + "/votes", "POST", 200, "document"),
        "reader_before": ("reader", doc, "GET", 404, "document"),
        "access_submit": ("reader", doc + "/access-requests", "POST", 201, "document"),
        "access_approve": ("approver_a", grant + "/votes", "POST", 200, "access"),
        "reader_initial": ("reader", doc, "GET", 200, "document"),
        "legacy_omission": ("owner", doc + "/revisions", "POST", 409, "document"),
        "revision_submit": ("owner", doc + "/revisions", "POST", 201, "document"),
        "reader_pending": ("reader", doc, "GET", 200, "document"),
        "revision_approve": ("approver_a", doc + "/votes", "POST", 200, "document"),
        "reader_current": ("reader", doc, "GET", 200, "document"),
        "archive_read": ("owner", doc + "/versions/{revision}", "GET", 200, "document"),
        "revocation": ("owner", grant + "/revocation", "POST", 200, "access"),
        "reader_revoked": ("reader", doc, "GET", 404, "document"),
    }
    check_http(value, actors, expected)


def inspect_isolated(raw, *, expected_context, archived_digest):
    """独立取得した期待コンテキスト・原本ダイジェストで合成観測を拘束する。

    呼出し元が同じ偽データから両方を生成した場合は真正性を認証できない。
    実mainのG6、GitHubの同一job artifact、実API alias、実ブラウザーTLS/権限、
    片付けの独立証跡をまだ検証しないため、常にproduction_activation=False。
    """
    require(type(raw) is bytes and len(raw) <= MAX_BYTES and hash_value(archived_digest))
    require(digest(raw) == archived_digest)
    validate_context(expected_context)
    try:
        receipt = json.loads(raw, object_pairs_hook=unique)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("合成証跡の原本形式が不正です。") from exc
    require(canonical(receipt) == raw)
    require(keys(receipt, ("scope", "transport", "context", "me", "observations")))
    require(receipt["scope"] == SCOPE and receipt["transport"] == "in-process-asgi")
    require(canonical(receipt["context"]) == canonical(expected_context))
    enabled = expected_context["api"]["enabled"]
    active = {feature for feature in FEATURES if enabled[feature]}
    require(keys(receipt["me"], ROLES))
    for role, observed in receipt["me"].items():
        require(keys(observed, ("actor", "status", "enabled")))
        require(observed["actor"] == expected_context["actors"][role])
        require(type(observed["status"]) is int and observed["status"] == 200)
        require(canonical(observed["enabled"]) == canonical(enabled))
    observations = receipt["observations"]
    require(keys(observations, active))
    if "approval_graph" in active:
        graph(observations["approval_graph"], expected_context["actors"])
    if "native_spreadsheet" in active:
        native(observations["native_spreadsheet"], expected_context["actors"])
    if len(active) == 2:
        require(observations["approval_graph"]["document"] != observations["native_spreadsheet"]["document"])
    return {
        "scope": SCOPE,
        "source": expected_context["source"],
        "run": expected_context["run"],
        "attempt": expected_context["attempt"],
        "checked_features": sorted(active),
        "production_activation": False,
    }
