"""#96の文書管理・監査・失効後の独立した期待値と受入証跡。"""

import json
from xml.etree.ElementTree import parse

ACTORS = (
    "owner",
    "leader",
    "writer",
    "excluded-leader",
    "upper-auditor",
    "stale-upper",
    "admin",
    "stale-admin",
    "disabled",
    "reader-granted",
    "reader-revoked",
    "reader-epoch",
    "reader-voter",
    "reader-removed",
    "outside",
)
EDITORS = {"owner", "leader", "writer"}
MANAGERS = {"owner", "leader"}
VISIBLE = EDITORS | {"reader-granted"}
# 業務受入条件から先に固定する。認可実装やHTTPの実測から生成しない。
OPERATIONS = {
    "settings": ("文書設定", "PUT /api/documents/{key}/settings", "ACCESS-003", MANAGERS),
    "preview": ("承認経路試行", "POST /api/documents/{key}/approval-preview", "ACCESS-044", MANAGERS),
    "publication_control": ("掲載停止", "POST /api/documents/{key}/publication", "PUB-042", MANAGERS),
    "versions": ("公開版履歴", "GET /api/documents/{key}/versions", "PUB-003", EDITORS),
    "draft_read": ("個人下書き", "GET /api/documents/{key}/personal-draft", "PUB-046", EDITORS),
    "draft_save": ("個人下書き", "PUT /api/documents/{key}/personal-draft", "PUB-046", EDITORS),
    "grant_revoke": (
        "閲覧権取消",
        "POST /api/access-requests/{key}/revocation",
        "ACCESS-014",
        MANAGERS | {"upper-auditor", "admin"},
    ),
    "grant_withdraw": (
        "閲覧申請取下げ",
        "POST /api/access-requests/{key}/withdrawal",
        "ACCESS-042",
        {"reader-granted"},
    ),
    "metrics": ("文書利用集計", "GET /api/documents/{key}/metrics", "OPS-051", {"owner", "upper-auditor"}),
    "audit": ("文書監査", "GET /api/documents/{key}/audit", "OPS-051", {"upper-auditor"}),
    "usage": ("閲覧状況", "GET /api/usage", "OPS-051", {"owner"}),
    "notice": ("公開通知", "GET /api/notices", "PUB-040", VISIBLE),
    "favorite": ("お気に入り", "PUT /api/shelf/{key}", "PUB-039", VISIBLE),
}

# 後付けされた属性ではなく、同じ実HTTPの直前の永続レコードを取得する。
ATTRIBUTE_SOURCES = {
    "tokenAdmin": "合成Gateway JWT claim（Cognitoの実署名は未評価）",
    "tokenAuditor": "合成Gateway JWT claim",
    "currentAdmin": "governance/administrators.roles（未登録ならJWT）",
    "disabled": "governance/administrators.disabled",
    "scopeGroups": "documents.projectからgroup.parentを辿った確定行",
    "groups": "group.leaders / members / viewers の確定行",
    "owner": "doc.owner",
    "epoch": "doc.access_epoch",
    "accessRoute": "policy.workflow・上位組織・文書のaccess_steps確定行（順次経路）",
    "grant": "access.author / status / generation / epoch / steps / votes の確定行",
}


def expected_cases():
    return {(actor, operation): actor in spec[3] for operation, spec in OPERATIONS.items() for actor in ACTORS}


def expected_status(actor, operation):
    if actor == "disabled":
        return 403
    if expected_cases()[actor, operation] or operation in {"notice", "usage"}:
        return 200
    return 404 if operation == "favorite" else 403


def extract_lifecycle96(path):
    properties = parse(path).findall(".//property[@name='lifecycle_observations96']")
    if len(properties) != 1:
        raise ValueError("文書管理・失効のHTTP実測が一意ではありません。")
    rows = json.loads(properties[0].attrib["value"])
    expected = expected_cases()
    seen = set()
    observed = {}
    for row in rows:
        identity = row["actor"], row["operation"]
        if identity not in expected or identity in seen:
            raise ValueError("文書管理・失効のケースが不明または重複しています。")
        seen.add(identity)
        if (row["screen"], row["route"], row["condition"]) != OPERATIONS[row["operation"]][:3]:
            raise ValueError("文書管理・失効の画面・操作・受入条件が一致しません。")
        if (
            row["expected"] is not expected[identity]
            or row["allowed"] is not expected[identity]
            or row["status"] != expected_status(*identity)
        ):
            raise ValueError("文書管理・失効の独立期待値とHTTP実測が不一致です。")
        if not expected[identity] and row["changed"]:
            raise ValueError("拒否された操作の確定行が変化しています。")
        facts = row["facts"]
        if (
            set(facts) != set(ATTRIBUTE_SOURCES)
            or any(
                type(facts[flag]) is not bool
                for flag in ("tokenAdmin", "tokenAuditor", "currentAdmin", "disabled")
            )
            or not isinstance(facts["groups"], dict)
            or not isinstance(facts["scopeGroups"], list)
            or not facts["scopeGroups"]
            or len(set(facts["scopeGroups"])) != len(facts["scopeGroups"])
            or not set(facts["scopeGroups"]) <= facts["groups"].keys()
            or not isinstance(facts["owner"], str)
            or type(facts["epoch"]) is not int
            or facts["accessRoute"] != ["project_leader"]
        ):
            raise ValueError("文書管理・失効の属性取得元が欠けています。")
        if any(
            set(group) != {"leaders", "members", "viewers"} or any(not isinstance(v, list) for v in group.values())
            for group in facts["groups"].values()
        ):
            raise ValueError("文書管理・失効の組織属性が不正です。")
        stable = {key: value for key, value in facts.items() if key != "grant"}
        if identity[0] in observed and observed[identity[0]] != stable:
            raise ValueError("同一主体の確定属性が異なる実測を混ぜています。")
        observed[identity[0]] = stable
        if (
            facts["grant"] is not None
            and not {"id", "status", "epoch", "steps", "votes", "author", "generation", "document"}
            <= facts["grant"].keys()
        ):
            raise ValueError("文書管理・失効の閲覧付与属性が不足しています。")
    if seen != set(expected):
        raise ValueError("文書管理・失効のケースが欠落しています。")
    from packages.backend.src.api import app

    inventory = parse(path).findall(".//property[@name='lifecycle_inventory96']")
    if len(inventory) != 1 or json.loads(inventory[0].attrib["value"]) != inventory96(app.openapi()):
        raise ValueError("Cedarの比較・対象外操作の一覧が一致しません。")
    return {
        "rows": rows,
        "attribute_sources": ATTRIBUTE_SOURCES,
        "inventory": json.loads(inventory[0].attrib["value"]),
    }


def inventory96(spec):
    """実APIの全操作を棚卸しし、候補照合の対象外を列挙する。期待値は生成しない。"""
    from packages.tools.testing.operations_policy96 import OPERATIONS as prior

    old = {
        "GET /api/documents/{key}",
        "GET /api/documents/{key}/attachments/{name}",
        "POST /api/search",
        "POST /api/answers",
        "POST /api/documents/{key}/votes",
        "POST /api/access-requests/{key}/votes",
    }
    known = old | {r[1] for name, r in prior.items() if name != "unknown"} | {r[1] for r in OPERATIONS.values()}
    actual = {
        method.upper() + " " + path
        for path, operations in spec["paths"].items()
        for method in operations
        if method in {"get", "post", "put", "patch", "delete"}
    }
    if not known <= actual:
        raise ValueError("Cedarの比較先が現行APIにありません。")
    return {
        "covered": sorted(known),
        "excluded": [
            {"route": route, "reason": "独立期待値・Cedar候補・実HTTP/DBの三者照合は未登録"}
            for route in sorted(actual - known)
        ],
        "total": len(actual),
    }
