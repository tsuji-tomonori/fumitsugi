"""第2期 #96: 現在の所属・担当を根拠とする独立した業務判定表。

実装の認可関数・OpenAPIの権限ラベルから期待値を生成しない。
表にない操作についてはCedarによる保証を主張しない。
"""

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
    expected = expected_cases()
    seen = set()
    for row in rows:
        key = (row["actor"], row["operation"])
        if key not in expected or key in seen:
            raise ValueError("追加認可のケースが不明または重複しています。")
        seen.add(key)
        if (row["screen"], row["route"], row["condition"]) != OPERATIONS[row["operation"]][:3]:
            raise ValueError("追加認可の対象画面・操作・受入条件が一致しません。")
        if (
            row["expected"] is not expected[key]
            or row["allowed"] is not expected[key]
            or row["status"] != expected_status(*key)
        ):
            raise ValueError("追加認可の独立期待値と実測が一致しません。")
    if seen != set(expected):
        raise ValueError("追加認可のケースが欠落しています。")
    return {
        "actors": ACTORS,
        "rows": rows,
        "excluded": [
            "元の8操作とは別の既存14判定が対象。その他のHTTP操作はこの候補の保証対象外。",
            "新DAG・本番Cedar切替・外部Cognito・実DSQLの同時実行・操作の全入力状態は対象外。",
            "操作の認可を比較し、フォームの妥当性や画面表示の全状態を証明するものではない。",
        ],
    }
