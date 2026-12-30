"""#96の残りのHTTP操作について独立した許可集合を定義する。"""

import json
import re
from xml.etree.ElementTree import parse

from packages.tools.testing.lifecycle_policy96 import ACTORS, EDITORS, VISIBLE, inventory96

ACTIVE = set(ACTORS) - {"disabled"}
PROJECT = EDITORS | {"excluded-leader"}
AUDIENCE = ACTIVE - {"excluded-leader", "reader-removed", "outside"}
OPERATIONS = {
    "identity": ("本人確認", "GET /api/me", "ACCESS-005", ACTIVE),
    "profile_read": ("本人プロフィール", "GET /api/profile", "ACCESS-043", ACTIVE),
    "profile_update": ("本人プロフィール", "PUT /api/profile", "ACCESS-043", ACTIVE),
    "metadata": ("属性定義", "GET /api/metadata", "ACCESS-007", ACTIVE),
    "groups_projection": (
        "所属一覧の表示可否",
        "GET /api/groups",
        "ACCESS-024",
        PROJECT | {"admin", "upper-auditor"},
    ),
    "documents_projection": ("公開版一覧の版ID", "GET /api/documents", "ACCESS-003", VISIBLE),
    "shelf_projection": ("お気に入り一覧", "GET /api/shelf", "PUB-039", VISIBLE),
    "access_tasks": (
        "対象申請の表示",
        "GET /api/access-requests",
        "ACCESS-014",
        {"owner", "leader", "admin", "upper-auditor", "reader-granted"},
    ),
    "self_activity": ("本人の業務履歴", "GET /api/activity", "OPS-030", {"reader-granted"}),
    "inquiry": ("本人履歴から問い合わせ", "POST /api/activity/{trace}/inquiries", "OPS-030", {"reader-granted"}),
    "feed": ("通知一覧の公開通知", "GET /api/messages", "PUB-040", VISIBLE),
    "message_read": ("自分の公開通知開封", "PUT /api/messages/{key}/read", "PUB-040", VISIBLE),
    "message_foreign": ("指定受信者の通知開封", "PUT /api/messages/{key}/read", "PUB-040", {"reader-granted"}),
    "bulletin": ("組織周知の送信", "POST /api/bulletins", "ACCESS-029", {"admin"}),
    "group_create": ("上位部署内の組織作成", "POST /api/groups", "ACCESS-006", {"admin", "upper-auditor"}),
    "invite": ("利用者招待（外部呼出し代替）", "POST /api/invitations", "ACCESS-025", {"admin"}),
    "document_create": ("文書作成", "POST /api/documents", "PUB-001", EDITORS),
    "office_sync": ("Office下書きの同期", "POST /api/documents/{key}/office", "PUB-472", EDITORS),
    "revision": ("新版の申請", "POST /api/documents/{key}/revisions", "PUB-001", EDITORS - {"leader"}),
    "withdraw": ("公開申請取下げ", "POST /api/documents/{key}/withdrawal", "PUB-038", {"owner"}),
    "access_request": (
        "閲覧申請",
        "POST /api/documents/{key}/access-requests",
        "ACCESS-008",
        AUDIENCE - {"leader"},
    ),
    "rule_list": ("所属規程一覧", "GET /api/rules", "KNOW-005", PROJECT),
    "rule_create": ("規程作成", "POST /api/rules", "KNOW-005", PROJECT),
    "review_evaluate": ("規程の判断と引用", "POST /api/rules/{key}/reviews", "KNOW-005", {"leader"}),
    "review_read": ("規程レビューの引用再生", "GET /api/reviews/{key}", "KNOW-005", EDITORS),
    "catalog_audience": ("カタログの申請対象", "GET /api/catalog", "PUB-052", AUDIENCE),
    "catalog_reference": ("カタログの引用版ID", "GET /api/catalog", "PUB-052", VISIBLE),
    "catalog_metadata": ("権限付きメタデータ絞込み", "GET /api/catalog", "PUB-052", {"owner", "reader-granted"}),
    "catalog_paused": ("掲載停止後の引用版ID", "GET /api/catalog", "PUB-052", set()),
    "catalog_workspace": ("作業一覧の対象版", "GET /api/catalog", "QA-141", EDITORS),
    "catalog_workspace_paused": ("掲載停止後の編集対象版", "GET /api/catalog", "QA-141", EDITORS),
    "catalog_metrics": ("利用集計の対象文書", "GET /api/catalog", "QA-141", {"owner", "upper-auditor"}),
    "catalog_metrics_paused": ("掲載停止後の利用集計対象", "GET /api/catalog", "QA-141", set()),
    "audit_records": ("監査一覧の対象行", "GET /api/audit-records", "OPS-059", {"upper-auditor"}),
    "audit_snapshot": (
        "監査の同一主体・同一範囲の次ページ",
        "GET /api/audit-records",
        "OPS-059",
        {"upper-auditor"},
    ),
    "audit_snapshot_revoked": ("監査権限失効後の旧検索", "GET /api/audit-records", "OPS-059", set()),
    "audit_export_snapshot_revoked": ("監査権限失効後の旧出力", "POST /api/audit-export", "OPS-059", set()),
}
PROJECTIONS = {
    "groups_projection",
    "documents_projection",
    "shelf_projection",
    "access_tasks",
    "self_activity",
    "feed",
    "rule_list",
    "catalog_audience",
    "catalog_reference",
    "catalog_metadata",
    "catalog_paused",
    "catalog_workspace",
    "catalog_workspace_paused",
    "catalog_metrics",
    "catalog_metrics_paused",
}
CREATES = {
    "group_create",
    "invite",
    "document_create",
    "revision",
    "access_request",
    "rule_create",
    "review_evaluate",
}
READS = (
    PROJECTIONS
    | {"identity", "profile_read", "metadata", "review_read", "office_sync"}
    | {"audit_records", "audit_snapshot", "audit_snapshot_revoked", "audit_export_snapshot_revoked"}
)
EXTRA_SOURCES = {
    "verifiedSupervisors": "上位group.leadersとverifiedの共通部分",
    "activityActor": "対象audit.actor",
    "recipient": "合成した他人の公開通知の受領者",
    "draftAuthor": "doc.draftが参照するrev.author",
    "approvedRule": "rule.approved_by",
    "routeUsable": "現在の停止担当者と応募者本人を除いた、閲覧範囲に残る承認候補（順次経路）",
    "catalogActive": "対象doc.pausedの確定状態",
    "metadataGroup": "対象公開版rev.metadataと所属限定field/groupの確定行",
    "snapshotIssuer": "初回の実HTTP監査要求主体",
    "snapshotCurrent": "前ページの監査主体・現在の組織所属・対象監査行の確定状態",
    "snapshotHash": "初回の実HTTP応答の検索識別子",
    "snapshotAsOf": "初回の実HTTP応答の検索時点",
}


def expected_cases():
    return {(actor, op): actor in rule[3] for op, rule in OPERATIONS.items() for actor in ACTORS}


def expected_status(actor, op):
    if actor == "disabled":
        return 403
    if actor == "leader" and op in {"revision", "access_request"}:
        return 409
    if op == "audit_records" and actor in {"admin", "stale-upper"}:
        return 200
    if (
        op in {"audit_snapshot", "audit_snapshot_revoked", "audit_export_snapshot_revoked"}
        and actor in {"admin", "stale-upper", "upper-auditor"}
        and not expected_cases()[actor, op]
    ):
        return 409
    if expected_cases()[actor, op]:
        return 201 if op in CREATES else 200
    if op in PROJECTIONS:
        return 200
    if op in {"message_read", "message_foreign", "inquiry", "access_request"} or (
        op in {"review_evaluate", "review_read"} and actor == "excluded-leader"
    ):
        return 404
    return 403


def inventory(spec):
    base = inventory96(spec)
    from packages.tools.testing.archive_policy96 import ROUTE as archive_route

    extra = {r[1] for r in OPERATIONS.values()} | {archive_route}
    remainder = {r["route"] for r in base["excluded"]}
    # 既存監査出力に失効後の検索票を追加で試すため、その1ルートの重複は意図したもの。
    if extra - remainder != {"POST /api/audit-export"} or remainder - extra:
        raise ValueError("Cedar比較の全HTTP操作在庫が一致しません。")
    return {
        "covered": sorted(set(base["covered"]) | extra),
        "excluded": [],
        "total": base["total"],
        "scope": "各操作に登録した主体・状態・投影だけ。固定公開履歴はarchive96の独立実測を含む。全入力の保証ではない。",
    }


def extract_remaining96(path):
    from packages.backend.src.api import app
    from packages.tools.testing.lifecycle_policy96 import ATTRIBUTE_SOURCES

    properties = parse(path).findall(".//property[@name='remaining_observations96']")
    if len(properties) != 1:
        raise ValueError("残りHTTP実測が一意ではありません。")
    rows = json.loads(properties[0].attrib["value"])
    required = expected_cases()
    seen = set()
    for row in rows:
        key = row["actor"], row["operation"]
        if key not in required or key in seen:
            raise ValueError("残り認可ケースが不明または重複しています。")
        seen.add(key)
        if (
            (row["screen"], row["route"], row["condition"]) != OPERATIONS[key[1]][:3]
            or row["expected"] is not required[key]
            or row["allowed"] is not required[key]
            or row["status"] != expected_status(*key)
        ):
            raise ValueError("残り認可の独立期待値・対象操作とHTTPが不一致です。")
        if not required[key] and (row["changed"] or row["objects"] or row["external_calls"]):
            raise ValueError("拒否時の確定行または外部副作用が変化しています。")
        facts = row["facts"]
        if (
            set(facts) != set(ATTRIBUTE_SOURCES) | {"extra"}
            or set(facts["extra"]) != set(EXTRA_SOURCES)
            or any(
                type(facts[flag]) is not bool
                for flag in ("tokenAdmin", "tokenAuditor", "currentAdmin", "disabled")
            )
            or type(facts["extra"]["approvedRule"]) is not bool
            or any(
                type(facts["extra"][key]) is not bool
                for key in ("routeUsable", "catalogActive", "snapshotCurrent")
            )
            or any(
                not isinstance(facts["extra"][key], str)
                for key in ("metadataGroup", "snapshotIssuer", "snapshotHash", "snapshotAsOf")
            )
            or not isinstance(facts["extra"]["verifiedSupervisors"], list)
            or not isinstance(facts["groups"], dict)
            or not isinstance(facts["scopeGroups"], list)
            or not facts["scopeGroups"]
            or not set(facts["scopeGroups"]) <= facts["groups"].keys()
            or facts["accessRoute"] != ["project_leader"]
            or type(facts["epoch"]) is not int
        ):
            raise ValueError("残り認可の取得元が不足しています。")
        if facts["extra"]["snapshotHash"] and not re.fullmatch(r"[a-f0-9]{64}", facts["extra"]["snapshotHash"]):
            raise ValueError("監査検索票の識別子が不正です。")
        if key[1] in {"audit_snapshot", "audit_snapshot_revoked", "audit_export_snapshot_revoked"} and not (
            facts["extra"]["snapshotHash"]
            and facts["extra"]["snapshotAsOf"]
            and facts["extra"]["snapshotIssuer"] == "upper-auditor"
        ):
            raise ValueError("監査検索票の取得元が不足しています。")
        if type(row["external_calls"]) is not int or row["external_calls"] != int(
            required[key] and key[1] == "invite"
        ):
            raise ValueError("残り認可の合成外部呼出し記録が不一致です。")
        if len(row["objects"]) != int(required[key] and key[1] == "revision"):
            raise ValueError("残り認可の本文記録が不一致です。")
        if bool(row["changed"]) != (required[key] and key[1] not in READS):
            raise ValueError("残り認可の確定行記録が不一致です。")
    if seen != set(required):
        raise ValueError("残り認可ケースが欠落しています。")
    return {
        "rows": rows,
        "inventory": inventory(app.openapi()),
        "attribute_sources": ATTRIBUTE_SOURCES | {"extra": EXTRA_SOURCES},
    }
