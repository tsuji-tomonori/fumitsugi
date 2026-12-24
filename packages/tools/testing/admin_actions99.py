"""管理・提供者の操作区間を全通信と確定行の検査結果で照合する。"""

import re
from collections import Counter
from datetime import datetime
from urllib.parse import parse_qs

from packages.tools.testing.browser_actions import AUTO, DOC

ORG = AUTO + Counter({("GET", "/api/metadata", 200, ""): 1})
WORK = AUTO + Counter({("GET", "/api/catalog", 200, "view=workspace&number=1"): 1})
AUDIT_SEARCH = "document=<document>&page=1&limit=20"
AUDIT_EXPORT = "document=<document>&as_of=<time>&snapshot=<snapshot>"
ACTIONS = {
    "versions-view": Counter({("GET", DOC + "/versions", 200, ""): 1}),
    "archive-view": Counter({("GET", DOC + "/versions/{revision}", 200, ""): 1}),
    "audit-search": Counter({("GET", "/api/audit-records", 200, AUDIT_SEARCH): 1}),
    "audit-export": Counter({("POST", "/api/audit-export", 200, AUDIT_EXPORT): 1}),
    "audit-invalid": Counter(),
    "bulletin-preview": Counter({("POST", "/api/bulletins", 200, ""): 1}),
    "bulletin-send": Counter({("POST", "/api/bulletins", 200, ""): 1, ("GET", "/api/messages", 200, ""): 1}),
    "bulletin-stale": Counter({("POST", "/api/bulletins", 409, ""): 1}),
    "approval-preview": Counter({("POST", DOC + "/approval-preview", 200, ""): 1}),
    "publication-cancel": Counter(),
    "publication-stop": WORK + Counter({("POST", DOC + "/publication", 200, ""): 1}),
    "document-settings": WORK + Counter({("PUT", DOC + "/settings", 200, ""): 1}),
    "document-settings-stale": Counter({("PUT", DOC + "/settings", 409, ""): 1}),
    "group-settings": ORG + Counter({("PUT", "/api/groups/{key}", 200, ""): 1}),
    "group-settings-stale": Counter({("PUT", "/api/groups/{key}", 409, ""): 1}),
    "invitation": ORG + Counter({("POST", "/api/invitations", 201, ""): 1}),
    "invitation-conflict": Counter({("POST", "/api/invitations", 409, ""): 1}),
    "notice-read": Counter({("PUT", "/api/messages/{key}/read", 200, ""): 1}),
}
SCREENS = {
    **dict.fromkeys(
        (
            "versions-view",
            "archive-view",
            "approval-preview",
            "publication-cancel",
            "publication-stop",
            "document-settings",
            "document-settings-stale",
        ),
        "workspace",
    ),
    **dict.fromkeys(("audit-search", "audit-export", "audit-invalid"), "activity"),
    **dict.fromkeys(("bulletin-preview", "bulletin-send", "bulletin-stale", "notice-read"), "notices"),
    **dict.fromkeys(
        ("group-settings", "group-settings-stale", "invitation", "invitation-conflict"), "organization"
    ),
}
# SQL書込の必要・許容範囲と確定物理行差分（下記のfixtureは単一プロジェクト、旧形式承認経路）。
WRITES = {
    "archive-view": {"INSERT audit", "INSERT audit-trace"},
    "audit-export": {"INSERT audit-export"},
    "bulletin-send": {"INSERT bulletin"},
    "publication-stop": {"UPDATE doc", "INSERT audit", "INSERT audit-trace"},
    "document-settings": {"UPDATE doc"},
    "group-settings": {"UPDATE group"},
    "invitation": {"INSERT profile"},
    "notice-read": {"INSERT read-receipt"},
}
FENCES = {"UPDATE policy", "UPDATE group"}
REQUIRED_READS = {
    "versions-view": {"SELECT doc", "SELECT rev", "SELECT audit"},
    "archive-view": {"SELECT doc", "SELECT rev", "SELECT audit", "SELECT group"},
    "audit-search": {"SELECT doc", "SELECT audit", "SELECT governance"},
    "audit-export": {"SELECT doc", "SELECT audit", "SELECT governance"},
    "bulletin-preview": {"SELECT governance", "SELECT group"},
    "bulletin-send": {"SELECT governance", "SELECT group", "SELECT bulletin"},
    "bulletin-stale": {"SELECT governance", "SELECT group"},
    "approval-preview": {"SELECT governance", "SELECT doc", "SELECT group", "SELECT policy"},
    "publication-stop": {"SELECT governance", "SELECT doc", "SELECT group", "SELECT policy"},
    "document-settings": {"SELECT governance", "SELECT doc", "SELECT group", "SELECT policy"},
    "document-settings-stale": {"SELECT governance", "SELECT doc", "SELECT group"},
    "group-settings": {"SELECT governance", "SELECT group", "SELECT field"},
    "group-settings-stale": {"SELECT governance", "SELECT group", "SELECT field"},
    "invitation": {"SELECT governance", "SELECT profile"},
    "invitation-conflict": {"SELECT governance"},
    "notice-read": {"SELECT governance", "SELECT group", "SELECT bulletin", "SELECT read-receipt"},
}
DELTA = {
    "archive-view": {"C audit", "C audit-trace"},
    "audit-export": {"C audit-export"},
    "bulletin-send": {"C bulletin"},
    "publication-stop": {"U doc", "C audit", "C audit-trace"},
    "document-settings": {"U doc"},
    "group-settings": {"U group"},
    "invitation": {"C profile"},
    "notice-read": {"C read-receipt"},
}
DELTA_FENCE = {"U policy", "U group"}


def query_shape(query):
    if query in ("", "workspace=true", "catalog=true", "view=workspace&number=1"):
        return query
    params = parse_qs(query, keep_blank_values=True, strict_parsing=True)
    if any(len(values) != 1 for values in params.values()):
        raise ValueError("管理操作の照会条件が未登録です。")
    if not re.fullmatch(r"[0-9a-f]{32}", params.get("document", [""])[0]):
        raise ValueError("管理操作の照会条件が未登録です。")
    if params.keys() == {"document", "page", "limit"} and params["page"] == ["1"] and params["limit"] == ["20"]:
        return AUDIT_SEARCH
    if params.keys() == {"document", "as_of", "snapshot"} and re.fullmatch(r"[0-9a-f]{64}", params["snapshot"][0]):
        try:
            if datetime.fromisoformat(params["as_of"][0]).tzinfo is not None:
                return AUDIT_EXPORT
        except ValueError:
            pass
    raise ValueError("管理操作の照会条件が未登録です。")


def checked_admin_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("管理画面の操作区間の欠落または重複です。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "objects_unchanged", "delta", "invocations"}
            or row["storage_checked"] is not True
            or row["objects_unchanged"] is not True
        ):
            raise ValueError("管理画面の保存先検査が未完了です。")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError(f"操作区間の通信が不一致です。{action}")
        expected = set(WRITES.get(action, set()))
        if action in ("document-settings", "publication-stop"):
            expected |= FENCES
        reads = set()
        allowed = expected
        seen = set()
        for screen, method, path, _, queries, _, _ in actual:
            if screen != SCREENS[action]:
                raise ValueError(f"別画面に付け替えられています。{action}")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if (method == "GET" and writes and action != "archive-view") or not writes <= allowed:
                raise ValueError(f"業務更新先が不一致です。{action}")
            seen |= writes
            if method != "GET" or action in ("versions-view", "archive-view", "audit-search"):
                reads.update(query for query in queries if query.startswith("SELECT "))
        if expected != seen or not REQUIRED_READS.get(action, set()) <= reads:
            raise ValueError(f"必要なSQL更新が不足しています。{action}")
        delta = set(row["delta"])
        required = DELTA.get(action, set())
        allowed_delta = required | (DELTA_FENCE if action in ("document-settings", "publication-stop") else set())
        if len(row["delta"]) != len(delta) or delta != allowed_delta:
            raise ValueError(f"確定行の差分が不一致です。{action}")
        expected_calls = 1 if action in ("invitation", "invitation-conflict") else 0
        if type(row["invocations"]) is not int or row["invocations"] != expected_calls:
            raise ValueError("外部招待境界の呼出し回数が異なります。")


def report_rows(events, checks):
    checked_admin_actions(events, checks)
    labels = {
        "versions-view": "公開履歴の読込",
        "archive-view": "実公開の固定版を選択し、対象版の読取監査を確定",
        "audit-search": "監査記録の検索・検索票取得",
        "audit-export": "同じ監査検索票で記録出力",
        "audit-invalid": "監査要求ID不正・送信拒否",
        "bulletin-preview": "周知先の確認",
        "bulletin-send": "周知の確定",
        "bulletin-stale": "確認後に宛先変更・送信拒否",
        "approval-preview": "承認経路の試行",
        "publication-cancel": "掲載停止の取消",
        "publication-stop": "掲載停止の確定",
        "document-settings": "文書設定の更新",
        "document-settings-stale": "古い文書設定の保存拒否",
        "group-settings": "組織設定の更新",
        "group-settings-stale": "古い組織設定の保存拒否",
        "invitation": "合成利用者の招待",
        "invitation-conflict": "招待済み利用者との競合",
        "notice-read": "本人の通知を既読にする",
    }
    rows = [
        "",
        "## 管理・公開・通知の追加操作区間（QA-112）",
        "",
        "| 操作区間 | 画面 | 全通信（件数） | 確定行の差分 | 本文オブジェクト |",
        "|---|---|---|---|---|",
    ]
    for row in checks:
        action = row["action"]
        reqs = "、".join(
            f"{m} {p} {status} {query} ×{count}"
            for (m, p, status, query), count in sorted(ACTIONS[action].items())
        )
        rows.append(
            f"|{labels[action]}|{SCREENS[action]}|{reqs or '通信なし'}|{'、'.join(row['delta']) or '不変'}|不変|"
        )
    rows.extend(
        [
            "",
            "招待は合成Lambda応答境界だけを置換し、実HTTP、認可、登録済みとの競合、SQLiteのprofile行は実測する。実Cognito作成・メール送信は行わない。",
        ]
    )
    return rows
