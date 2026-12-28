"""組織作成・公開通知・閲覧集計/監査の全通信と確定物理行を照合する。"""

from collections import Counter

DOC = "/api/documents/{key}"
METRICS = DOC + "/metrics"
AUDIT = DOC + "/audit"
AUTO = Counter(
    {
        ("GET", "/api/me", 200, "catalog=true"): 1,
        ("GET", "/api/groups", 200, ""): 1,
        ("GET", "/api/catalog", 200, ""): 1,
    }
)
ORG = AUTO + Counter({("GET", "/api/metadata", 200, ""): 1})
ACTIONS = {
    "group-invalid334": Counter(),
    "group-create334": ORG + Counter({("POST", "/api/groups", 201, ""): 1}),
    "metrics-denied334": Counter({("GET", METRICS, 403, "by_group=true"): 1}),
    "metrics-view334": Counter({("GET", METRICS, 200, "by_group=true"): 1}),
    "audit-view334": Counter({("GET", AUDIT, 200, ""): 1}),
    "usage-view334": Counter({("GET", "/api/usage", 200, ""): 1}),
    "notice-list334": AUTO
    + Counter({("GET", "/api/notices", 200, "after=&limit=11"): 1, ("GET", "/api/messages", 200, ""): 1}),
    "notice-refresh334": Counter({("GET", "/api/messages", 200, ""): 1}),
}
WRITES = {"group-create334": {"INSERT group", "UPDATE group"}}
DELTAS = {"group-create334": ["C group", "U group"]}
READS = {
    "group-invalid334": set(),
    "group-create334": {"SELECT group", "SELECT field"},
    "metrics-denied334": {"SELECT doc", "SELECT group"},
    "metrics-view334": {"SELECT audit", "SELECT doc", "SELECT group"},
    "audit-view334": {"SELECT audit", "SELECT doc", "SELECT group"},
    "usage-view334": {"SELECT audit", "SELECT doc", "SELECT group", "SELECT profile", "SELECT rev"},
    "notice-list334": {"SELECT doc", "SELECT group", "SELECT notice", "SELECT rev"},
    "notice-refresh334": {"SELECT notice", "SELECT read-receipt", "SELECT group"},
}
SCREENS = {
    "group-invalid334": "organization",
    "group-create334": "organization",
    "metrics-denied334": "activity",
    "metrics-view334": "activity",
    "audit-view334": "activity",
    "usage-view334": "activity",
    "notice-list334": "notices",
    "notice-refresh334": "notices",
}


def query_shape(query):
    if query not in ("", "catalog=true", "by_group=true", "after=&limit=11"):
        raise ValueError("組織集計通知画面の照会条件が未登録です。")
    return query


def delta_for(action):
    return DELTAS.get(action, [])


def checked_dashboard_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("組織集計通知区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "delta", "readback"}
            or row["storage_checked"] is not True
            or row["readback"] is not True
            or row["delta"] != delta_for(action)
        ):
            raise ValueError("組織集計通知確定行または読戻しが不一致です。")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError("組織集計通知区間の全通信が不一致です。")
        measured = set()
        for screen, method, route, _, queries, _, _ in actual:
            if screen != SCREENS[action]:
                raise ValueError("組織集計通知画面起点が不一致です。")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET":
                if writes:
                    raise ValueError("組織集計通知読込に更新SQLが混在しています。")
            elif writes != WRITES.get(action, set()):
                raise ValueError("組織集計通知実行SQL更新が不一致です。")
            measured.update(queries)
        if not READS[action] <= measured:
            raise ValueError("組織集計通知実SQL読取りが不足しています。")


def report_rows(events, checks):
    checked_dashboard_actions(events, checks)
    rows = [
        "",
        "## 組織作成・公開通知・閲覧状況集計（QA-334）",
        "",
        "上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。",
        "入力拒否・認可拒否・読取りには業務更新を許さず、正常組織作成では上位部署の物理版と新規組織の確定を照合する。通知生成は隔離した実ワーカーを先に実行する。",
        "",
        "| 操作区間 | 開始画面 | 全通信 | 確定行差分 |",
        "|---|---|---|---|",
    ]
    for row in checks:
        action = row["action"]
        req = "、".join(f"{m} {p} {status} {q} ×{n}" for (m, p, status, q), n in sorted(ACTIONS[action].items()))
        rows.append(f"|{action}|{SCREENS[action]}|{req}|{'、'.join(row['delta']) or '不変'}|")
    return rows
