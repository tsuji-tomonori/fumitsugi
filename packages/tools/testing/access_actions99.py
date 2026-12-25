"""閲覧申請の操作区間を、認可・通信・確定行・遷移先と照合する。"""

from collections import Counter

from packages.tools.testing.browser_actions import AUTO, DOC

APPLY = DOC + "/access-requests"
REQUEST = "/api/access-requests/{key}"
RELOAD = AUTO + Counter({("GET", "/api/access-requests", 200, ""): 1})
ACTIONS = {
    "access-apply": RELOAD + Counter({("POST", APPLY, 201, ""): 1}),
    "access-approve": RELOAD + Counter({("POST", REQUEST + "/votes", 200, ""): 1}),
    "access-revoke": RELOAD + Counter({("POST", REQUEST + "/revocation", 200, ""): 1}),
    "access-reapply-revoked": RELOAD + Counter({("POST", APPLY, 201, ""): 1}),
    "access-reject": RELOAD + Counter({("POST", REQUEST + "/votes", 200, ""): 1}),
    "access-reapply-rejected": RELOAD + Counter({("POST", APPLY, 201, ""): 1}),
    "access-withdraw": RELOAD + Counter({("POST", REQUEST + "/withdrawal", 200, ""): 1}),
    "access-stale-vote": RELOAD + Counter({("POST", REQUEST + "/votes", 409, ""): 1}),
}
RESULTS = {
    "access-apply": (1, "承認待ち", "reader", "閲覧申請"),
    "access-approve": (2, "承認済み", "reviewer", "閲覧承認"),
    "access-revoke": (3, "取消済み", "writer", "閲覧承認取消"),
    "access-reapply-revoked": (4, "承認待ち", "reader", "閲覧申請"),
    "access-reject": (5, "差戻し", "reviewer", "閲覧差戻し"),
    "access-reapply-rejected": (6, "承認待ち", "reader", "閲覧申請"),
    "access-withdraw": (7, "取下げ", "reader", "閲覧申請取下げ"),
    "access-stale-vote": (7, "取下げ", "reviewer", ""),
}
FENCES = {"UPDATE doc", "UPDATE group", "UPDATE policy"}


def query_shape(query):
    if query not in ("", "catalog=true"):
        raise ValueError("閲覧申請の操作区間に未登録の照会条件があります。")
    return query


def writes_for(action):
    if action == "access-stale-vote":
        return set()
    result = FENCES | {"INSERT audit", "INSERT audit-trace"}
    result.add("INSERT access" if action == "access-apply" else "UPDATE access")
    if action.startswith("access-reapply"):
        result.add("INSERT access-history")
    if action == "access-reject":
        result.add("INSERT decision")
    return result


def checked_access_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("閲覧申請の操作区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        generation, status, actor, audit = RESULTS[action]
        expected = writes_for(action)
        delta = sorted(("C" if item.startswith("INSERT") else "U") + " " + item.split()[-1] for item in expected)
        if expected:
            delta.append("U group")  # 文書の提供元と閲覧範囲の二つの組織を競合防止のため更新する。
            delta.sort()
        if (
            set(row)
            != {"action", "requests", "storage_checked", "delta", "state", "actor", "audit", "reader_status"}
            or row["storage_checked"] is not True
            or row["delta"] != delta
            or row["state"] != [generation, status]
            or type(row["state"][0]) is not int
            or row["reader_status"] != (200 if status == "承認済み" else 404)
            or row["actor"] != actor
            or row["audit"] != audit
        ):
            raise ValueError(f"閲覧申請の確定行・状態・担当が不一致です。{action}")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError(f"閲覧申請の全通信が不一致です。{action}")
        required = {"SELECT doc", "SELECT access", "SELECT group", "SELECT policy", "SELECT governance"}
        for screen, method, _, _, queries, _, _ in actual:
            if screen != ("documents" if action == "access-apply" else "requests"):
                raise ValueError(f"閲覧申請の画面起点が不一致です。{action}")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET":
                if writes:
                    raise ValueError("閲覧申請の再読込に更新が混在しています。")
            elif writes != expected or not required <= set(queries):
                raise ValueError(f"閲覧申請の実SQLが不一致です。{action}")


def report_rows(events, checks):
    checked_access_actions(events, checks)
    rows = [
        "",
        "## 閲覧申請の作成・承認・失効・再申請・取下げ（QA-124）",
        "",
        "同一文書と申請者を用い、閲覧者・承認担当・提供者の実操作による通信全件とSQLを比較する。"
        "再申請の旧申請履歴、差戻し理由、監査索引、競合防止用行、本文不変を合成SQLiteで独立読出しする。",
        "",
        "| 操作区間 | 担当 | 自動読込・手動送信（件数） | 確定世代 | 状態 | 本人の文書取得 | 確定行の種別 |",
        "|---|---|---|---:|---|---:|---|",
    ]
    for row in checks:
        action = row["action"]
        requests = "、".join(f"{m} {p} {s} {q} ×{n}" for (m, p, s, q), n in sorted(ACTIONS[action].items()))
        rows.append(
            f"|{action}|{row['actor']}|{requests}|{row['state'][0]}|{row['state'][1]}|{row['reader_status']}|{'、'.join(row['delta']) or '不変'}|"
        )
    rows.append(
        "古い画面の承認は409、再取得で取下げ済みを表示し確定行と原本を変更しない。実AWS接続・本番DBへの書込みは行わない。"
    )
    return rows
