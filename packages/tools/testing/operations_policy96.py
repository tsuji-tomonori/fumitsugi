"""第2期 #96: 現在の所属・担当を根拠とする独立した業務判定表。

実装の認可関数・OpenAPIの権限ラベルから期待値を生成しない。
表にない操作についてはCedarによる保証を主張しない。
"""

import re

ACTORS = {
    # token_admin, current_admin, auditor, disabled, current_project_leader,
    # current_project_member, current_verified_parent_leader
    "admin": (True, True, False, False, False, False, False),
    "stale-admin": (True, False, False, False, False, False, False),
    "disabled-admin": (True, False, False, True, False, False, False),
    "leader": (False, False, False, False, True, True, False),
    "author": (False, False, False, False, True, True, False),
    "stale-leader": (False, False, False, False, False, False, False),
    "parent-auditor": (False, False, True, False, False, False, True),
    "outside-auditor": (False, False, True, False, False, False, False),
    "member": (False, False, False, False, False, True, False),
    "reporter": (False, False, False, False, False, False, False),
    "assigned": (False, True, False, False, False, False, False),
    "outsider": (False, False, False, False, False, False, False),
}

# 対象画面、保護HTTP操作、根拠AC、独立に列挙した許可主体。
ADMIN = {"admin", "assigned"}
OPERATIONS = {
    "policy_read": ("承認経路", "GET /api/approval-policy", "ACCESS-004", ADMIN),
    "policy_write": ("承認経路", "PUT /api/approval-policy", "ACCESS-004", ADMIN),
    "metadata_write": ("属性定義", "PUT /api/metadata/{key}", "ACCESS-007", ADMIN),
    "group_edit": ("所属設定", "PUT /api/groups/{key}", "ACCESS-006", ADMIN | {"leader", "author"}),
    "roster": (
        "所属一覧",
        "GET /api/groups/{key}/members",
        "ACCESS-024",
        ADMIN | {"leader", "author", "member", "parent-auditor"},
    ),
    "move_preview": ("組織と管理権限の変更", "POST /api/organization-changes/preview", "ACCESS-027", ADMIN),
    # 管理者本人が発行した確認票だけ。別の管理者への転用は不可。
    "move_commit": ("組織と管理権限の変更", "POST /api/organization-changes", "ACCESS-027", {"admin"}),
    "organization_audit": (
        "所属組織の監査",
        "GET /api/activity/{trace}",
        "OPS-030",
        {"parent-auditor"},
    ),
    "audit_export": ("所属組織の監査", "POST /api/audit-export", "OPS-051", {"parent-auditor"}),
    "inbox": ("問い合わせ受付", "GET /api/inquiries", "OPS-030", ADMIN),
    "private_answer": (
        "問い合わせ対応",
        "GET /api/inquiry-threads",
        "OPS-045",
        {"reporter", "assigned"},
    ),
    "answer": ("問い合わせ対応", "POST /api/inquiry-threads/{key}", "OPS-045", {"assigned"}),
    "rule_approve": ("規程レビュー", "POST /api/rules/{key}/approve", "KNOW-005", {"leader"}),
    "unknown": ("対象外", "GET /api/unknown-operation96", "ACCESS-032", set()),
}


ATTRIBUTE_SOURCES = {
    "tokenAdmin": "合成principalが実HTTPに返した管理トークン属性（実Cognito署名ではない）",
    "auditor": "合成principalが実HTTPに返した監査トークン属性",
    "authObserved": "保護APIのprincipal実呼出し。不存在APIは認証自体未到達",
    "currentAdmin": "要求直前のgovernance/administrators.roles、未登録時のみトークン",
    "disabled": "要求直前のgovernance/administrators.disabled",
    "projectLeaders": "要求直前のgroup/team.leaders",
    "projectMembers": "要求直前のgroup/team.leaders と members の和集合",
    "verifiedParentManagers": "要求直前の上位group.leaders と verified の共通集合",
    "organizationScope": "要求直前のdoc.projectから上位group.parentを辿った所属全員",
    "receiptOwner": "組織移管の実previewを実行したprincipal（未発行はnull）",
    "receiptId": "同じ実previewの返却した受付識別子（未発行はnull）",
    "reporter": "要求直前のinquiry/ticket.reporter",
    "assignee": "要求直前のinquiry/ticket.assignee",
    "inProgress": "要求直前のinquiry/ticket.status",
    "ruleAuthor": "要求直前のrule/rule.author",
    "approved": "要求直前のrule/rule.approved_by",
}

# 旧群の物理変更契約。許可集合・期待HTTPとは独立に、特定行の版更新を要求する。
FIXED_DELTAS = {
    "policy_write": [("policy", "workflow", None, 1)],
    "metadata_write": [("field", "region", None, 1)],
    "group_edit": [("group", "team", 1, 2)],
    "answer": [
        ("inquiry", "ticket", 1, 2),
        ("inquiry-audit", "ticket/2", None, 1),
        ("inquiry-notice", "ticket", None, 1),
    ],
    "rule_approve": [("group", "team", 1, 2), ("rule", "rule", 1, 2)],
}


def validate_facts(actor, operation, facts):
    if not isinstance(facts, dict) or set(facts) != set(ATTRIBUTE_SOURCES):
        raise ValueError("追加認可の要求直前属性の取得元が欠落しています。")
    if any(
        type(facts[k]) is not bool
        for k in ("tokenAdmin", "auditor", "authObserved", "currentAdmin", "disabled", "inProgress", "approved")
    ):
        raise ValueError("追加認可の属性型が不正です。")
    # この合成fixtureの名簿を明示する。期待される許可操作はOPERATIONSの別正本。
    for key, expected in {
        "projectLeaders": ["author", "leader"],
        "projectMembers": ["author", "leader", "member"],
        "verifiedParentManagers": ["parent-auditor"],
        "organizationScope": ["author", "leader", "member", "parent-auditor"],
    }.items():
        if facts[key] != expected:
            raise ValueError("追加認可の実所属属性がfixtureと一致しません。")
    observed = (
        facts["tokenAdmin"],
        facts["currentAdmin"],
        facts["auditor"],
        facts["disabled"],
        actor in facts["projectLeaders"],
        actor in facts["projectMembers"],
        actor in facts["verifiedParentManagers"],
    )
    if observed != ACTORS[actor] or facts["authObserved"] is not (operation != "unknown"):
        raise ValueError("追加認可の実主体属性がfixtureと一致しません。")
    if (facts["reporter"], facts["assignee"], facts["ruleAuthor"], facts["inProgress"], facts["approved"]) != (
        "reporter",
        "assigned",
        "author",
        True,
        False,
    ):
        raise ValueError("追加認可の実対象属性がfixtureと一致しません。")
    receipt = facts["receiptId"]
    if operation == "move_commit":
        if (
            facts["receiptOwner"] != "admin"
            or not isinstance(receipt, str)
            or not re.fullmatch(r"[a-f0-9]{64}", receipt)
        ):
            raise ValueError("追加認可の実preview受付属性が不正です。")
    elif facts["receiptOwner"] is not None or receipt is not None:
        raise ValueError("追加認可の未発行preview受付を観測済みにできません。")


def expected_delta(actor, operation, facts, changes):
    if operation == "audit_export" and expected_status(actor, operation) == 200:
        if len(changes) != 1 or not re.fullmatch(r"[a-f0-9]{32}", changes[0][1]):
            raise ValueError("追加認可の監査出力確定行が不正です。")
        return [("audit-export", changes[0][1], None, 1)]
    if not expected_cases()[actor, operation]:
        return []
    if operation == "move_commit":
        return [
            ("doc", "doc", 1, 2),
            ("governance", "administrators", 1, 2),
            ("group", "destination", 1, 2),  # 移管先も同じ確定トランザクションで凍結する。
            ("group", "team", 1, 2),
            ("org-audit", facts["receiptId"], None, 1),
        ]
    return FIXED_DELTAS.get(operation, [])


def validate_delta(row):
    changes = row["delta"]
    if not isinstance(changes, list) or any(
        not isinstance(item, list)
        or len(item) != 4
        or not all(isinstance(key, str) and key for key in item[:2])
        or (item[2] is not None and (type(item[2]) is not int or item[2] < 1))
        or type(item[3]) is not int
        or item[3] < 1
        for item in changes
    ):
        raise ValueError("追加認可の確定物理行版の記録が不正です。")
    expected = expected_delta(row["actor"], row["operation"], row["facts"], changes)
    if changes != [list(item) for item in expected] or row["changed"] != [item[:2] for item in changes]:
        raise ValueError("追加認可の許可/拒否に対応する確定行または物理版が不一致です。")


def expected_cases():
    return {(actor, operation): actor in spec[3] for operation, spec in OPERATIONS.items() for actor in ACTORS}


def expected_status(actor, operation):
    # 空の投影と操作拒否は区別し、無関係な入力検査失敗を成功にしない。
    if operation == "unknown":
        return 404
    if actor == "disabled-admin":
        return 403
    if expected_cases()[actor, operation]:
        return 200
    if operation == "private_answer":
        return 200
    if operation == "audit_export" and actor in ADMIN | {"outside-auditor"}:
        return 200
    if operation == "organization_audit" and actor in ADMIN | {"outside-auditor"}:
        return 404
    if operation == "roster":
        return 404
    if operation == "move_commit" and actor == "assigned":
        return 409
    if operation == "answer" and actor not in ADMIN | {"reporter"}:
        return 404
    return 403


def extract_operations96(path):
    """JUnitの不足・重複・条件付け替え・期待値改変を拒否する。"""
    import json
    from xml.etree.ElementTree import parse

    properties = parse(path).findall(".//property[@name='operation_observations96']")
    if len(properties) != 1:
        raise ValueError("追加認可のHTTP実測が一意ではありません。")
    rows = json.loads(properties[0].attrib["value"])
    if not isinstance(rows, list):
        raise ValueError("追加認可の証跡一覧が不正です。")
    expected = expected_cases()
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {
            "actor",
            "operation",
            "screen",
            "route",
            "condition",
            "expected",
            "allowed",
            "status",
            "changed",
            "delta",
            "facts",
        }:
            raise ValueError("追加認可の証跡項目が欠落または余剰です。")
        key = (row["actor"], row["operation"])
        if not all(isinstance(item, str) for item in key) or key not in expected or key in seen:
            raise ValueError("追加認可のケースが不明または重複しています。")
        seen.add(key)
        if (row["screen"], row["route"], row["condition"]) != OPERATIONS[row["operation"]][:3]:
            raise ValueError("追加認可の対象画面・操作・受入条件が一致しません。")
        if (
            row["expected"] is not expected[key]
            or row["allowed"] is not expected[key]
            or type(row["status"]) is not int
            or row["status"] != expected_status(*key)
        ):
            raise ValueError("追加認可の独立期待値と実測が一致しません。")
        validate_facts(*key, row["facts"])
        validate_delta(row)
    if seen != set(expected):
        raise ValueError("追加認可のケースが欠落しています。")
    return {
        "actors": ACTORS,  # 期待fixture。Cedar評価は各実測row.factsを使う。
        "attribute_sources": ATTRIBUTE_SOURCES,
        "rows": rows,
        "excluded": [
            "元の8操作とは別の既存14判定が対象。その他のHTTP操作はこの候補の保証対象外。",
            "新DAG・本番Cedar切替・外部Cognito・実DSQLの同時実行・操作の全入力状態は対象外。",
            "操作の認可を比較し、フォームの妥当性や画面表示の全状態を証明するものではない。",
        ],
    }
