"""本人の操作履歴から問い合わせ完了に至る実通信・確定物理行を照合する。"""

from collections import Counter

HISTORY = "/api/activity"
DETAIL = HISTORY + "/{trace}"
INQUIRE = DETAIL + "/inquiries"
THREADS = "/api/inquiry-threads"
ACT = THREADS + "/{key}"
AUTO = Counter(
    {
        ("GET", "/api/me", 200, "catalog=true"): 1,
        ("GET", "/api/groups", 200, ""): 1,
        ("GET", "/api/catalog", 200, ""): 1,
        ("GET", HISTORY, 200, "scope=self"): 1,
    }
)
BOARD = AUTO + Counter(
    {
        ("GET", "/api/documents", 200, "workspace=true"): 1,
        ("GET", THREADS, 200, ""): 1,
        ("GET", "/api/access-requests", 200, ""): 1,
    }
)
ACTIONS = {
    "history-list332": AUTO,
    "history-detail332": Counter({("GET", DETAIL, 200, "scope=self"): 1}),
    "inquiry-create332": Counter({("POST", INQUIRE, 200, "scope=self"): 1}),
    "inquiry-repeat332": Counter({("POST", INQUIRE, 200, "scope=self"): 1}),
    "inquiry-board332": BOARD,
    "inquiry-stale332": Counter({("POST", ACT, 409, ""): 1, ("GET", THREADS, 200, ""): 1}),
    "inquiry-handoff332": Counter({("POST", ACT, 200, ""): 1, ("GET", THREADS, 200, ""): 1}),
    "inquiry-answer332": Counter({("POST", ACT, 200, ""): 1, ("GET", THREADS, 200, ""): 1}),
    "inquiry-reader-board332": BOARD,
    "inquiry-confirm332": Counter({("POST", ACT, 200, ""): 1, ("GET", THREADS, 200, ""): 1}),
}
WRITES = {
    "inquiry-create332": {"INSERT inquiry", "INSERT inquiry-audit"},
    "inquiry-handoff332": {"UPDATE inquiry", "INSERT inquiry-audit"},
    "inquiry-answer332": {"UPDATE inquiry", "INSERT inquiry-audit", "INSERT inquiry-notice"},
    "inquiry-confirm332": {"UPDATE inquiry", "INSERT inquiry-audit"},
}
DELTAS = {
    "inquiry-create332": ["C inquiry", "C inquiry-audit"],
    "inquiry-handoff332": ["C inquiry-audit", "U inquiry"],
    "inquiry-answer332": ["C inquiry-audit", "C inquiry-notice", "U inquiry"],
    "inquiry-confirm332": ["C inquiry-audit", "U inquiry"],
}
READS = {
    "history-list332": {"SELECT audit"},
    "history-detail332": {"SELECT audit-trace", "SELECT audit"},
    "inquiry-create332": {"SELECT audit-trace", "SELECT audit", "SELECT inquiry"},
    "inquiry-repeat332": {"SELECT audit-trace", "SELECT audit", "SELECT inquiry"},
    "inquiry-board332": {"SELECT audit", "SELECT inquiry"},
    "inquiry-stale332": {"SELECT inquiry"},
    "inquiry-handoff332": {"SELECT inquiry"},
    "inquiry-answer332": {"SELECT inquiry"},
    "inquiry-reader-board332": {"SELECT audit", "SELECT inquiry"},
    "inquiry-confirm332": {"SELECT inquiry"},
}
SCREENS = dict.fromkeys(ACTIONS, "activity-history") | {"inquiry-reader-board332": "notices"}


def query_shape(query):
    if query not in ("", "catalog=true", "scope=self", "workspace=true"):
        raise ValueError("履歴問い合わせ画面の照会条件が未登録です。")
    return query


def delta_for(action):
    return DELTAS.get(action, [])


def checked_inquiry_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("履歴問い合わせ区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "delta", "readback"}
            or row["storage_checked"] is not True
            or row["readback"] is not True
            or row["delta"] != delta_for(action)
        ):
            raise ValueError("履歴問い合わせ確定行または読戻しが不一致です。")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError("履歴問い合わせ区間の全通信が不一致です。")
        measured = set()
        for screen, method, route, _, queries, _, _ in actual:
            if screen != SCREENS[action]:
                raise ValueError("履歴問い合わせ画面起点が不一致です。")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET":
                if writes:
                    raise ValueError("履歴問い合わせ読込に更新SQLが混在しています。")
            elif writes != WRITES.get(action, set()):
                raise ValueError("履歴問い合わせ実行SQL更新が不一致です。")
            measured.update(queries)
        if not READS[action] <= measured:
            raise ValueError("履歴問い合わせ実SQL読取りが不足しています。")


def report_rows(events, checks):
    checked_inquiry_actions(events, checks)
    rows = [
        "",
        "## 本人履歴・問い合わせ受付・回答完了（QA-332）",
        "",
        "本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。",
        "再送・旧世代の拒否は確定行差分0件。回答時のみ通知行を1件追加する。登録済の旧画面区間とは独立。",
        "",
        "| 操作区間 | 開始画面 | 全通信 | 確定行差分 |",
        "|---|---|---|---|",
    ]
    for row in checks:
        action = row["action"]
        req = "、".join(f"{m} {p} {status} {q} ×{n}" for (m, p, status, q), n in sorted(ACTIONS[action].items()))
        rows.append(f"|{action}|{SCREENS[action]}|{req}|{'、'.join(row['delta']) or '不変'}|")
    return rows
