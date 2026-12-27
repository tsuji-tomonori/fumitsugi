"""レビュー規程・判断根拠の画面区間を全通信・実SQL・確定行と照合する。"""

from collections import Counter

RULE = "/api/rules"
APPROVE = RULE + "/{key}/approve"
EVALUATE = RULE + "/{key}/reviews"
REPLAY = "/api/reviews/{key}"
AUTO = Counter(
    {
        ("GET", "/api/me", 200, "catalog=true"): 1,
        ("GET", "/api/groups", 200, ""): 1,
        ("GET", "/api/catalog", 200, ""): 1,
        ("GET", RULE, 200, ""): 1,
    }
)
ACTIONS = {
    "review-list318": AUTO,
    "review-propose318": AUTO + Counter({("POST", RULE, 201, ""): 1}),
    "review-approve318": AUTO + Counter({("POST", APPROVE, 200, ""): 1}),
    "review-source318": Counter({("POST", "/api/search", 200, ""): 1}),
    "review-rejected318": Counter({("POST", EVALUATE, 422, ""): 1}),
    "review-evaluate318": Counter({("POST", EVALUATE, 201, ""): 1}),
    "review-replay-missing318": Counter({("GET", REPLAY, 404, ""): 1}),
    "review-replay318": Counter({("GET", REPLAY, 200, ""): 1}),
    "review-replay-denied318": Counter({("GET", REPLAY, 403, ""): 1}),
}
WRITES = {
    "review-propose318": {"INSERT rule", "UPDATE group"},
    "review-approve318": {"UPDATE rule", "UPDATE group"},
    "review-rejected318": {"UPDATE group"},  # 実SQLは実行したが、拒否時に全更新を巻き戻す。
    "review-evaluate318": {"INSERT review", "UPDATE group", "UPDATE doc", "UPDATE policy"},
}
DELTAS = {
    "review-propose318": ["C rule", "U group"],
    "review-approve318": ["U group", "U rule"],
    "review-evaluate318": ["C review", "U doc", "U group", "U policy"],
}
READS = {
    "review-list318": {"SELECT rule", "SELECT group"},
    "review-propose318": {"SELECT group"},
    "review-approve318": {"SELECT rule", "SELECT group"},
    "review-source318": {"SELECT doc"},
    "review-rejected318": {"SELECT rule", "SELECT group", "SELECT doc"},
    "review-evaluate318": {"SELECT rule", "SELECT group", "SELECT doc", "SELECT policy"},
    "review-replay-missing318": {"SELECT review"},
    "review-replay318": {"SELECT review", "SELECT rule", "SELECT group", "SELECT doc"},
    "review-replay-denied318": {"SELECT review", "SELECT group"},
}
SCREENS = dict.fromkeys(ACTIONS, "reviews")


def query_shape(query):
    if query not in ("", "catalog=true"):
        raise ValueError("レビュー画面の照会条件が未登録です。")
    return query


def delta_for(action):
    return DELTAS.get(action, [])


def checked_review_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("レビュー区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "delta", "readback"}
            or row["storage_checked"] is not True
            or row["readback"] is not True
            or row["delta"] != delta_for(action)
        ):
            raise ValueError("レビュー確定行または読戻しが不一致です。")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError("レビュー区間の全通信が不一致です。")
        measured = set()
        for screen, method, route, _, queries, _, _ in actual:
            if screen != SCREENS[action]:
                raise ValueError("レビュー画面起点が不一致です。")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET":
                if writes:
                    raise ValueError("レビュー読込に更新SQLが混在しています。")
            elif writes != WRITES.get(action, set()):
                raise ValueError("レビュー実行SQL更新が不一致です。")
            measured.update(queries)
        if not READS[action] <= measured:
            raise ValueError("レビュー実SQL読取りが不足しています。")


def report_rows(events, checks):
    checked_review_actions(events, checks)
    rows = [
        "",
        "## レビュー規程・引用・判定再現（QA-318）",
        "",
        "合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。",
        "誤引用のUPDATE groupは実行後に巻き戻り、確定行差分は0件。登録済の旧画面区間とは独立。",
        "",
        "| 操作区間 | 開始画面 | 全通信 | 確定行差分 |",
        "|---|---|---|---|",
    ]
    for row in checks:
        action = row["action"]
        req = "、".join(f"{m} {p} {status} {q} ×{n}" for (m, p, status, q), n in sorted(ACTIONS[action].items()))
        rows.append(f"|{action}|{SCREENS[action]}|{req}|{'、'.join(row['delta']) or '不変'}|")
    return rows
