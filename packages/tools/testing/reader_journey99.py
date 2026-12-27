"""検索・本文閲覧・同一版の質問引用・個人棚の実通信区間。"""

import re
from collections import Counter
from urllib.parse import parse_qs

from packages.tools.testing.browser_actions import AUTO, DOC

REF = "references=<document>"
REV = "revision=<revision>"
SEARCH = "source=検索"
SPACE = "number=1&metadata=&space=<group>"
SHELF = "kind=お気に入り"
SHELF_ROUTE = "/api/shelf"
SHELF_WRITE = "/api/shelf/{key}"
REF_AUTO = AUTO - Counter({("GET", "/api/catalog", 200, ""): 1}) + Counter({("GET", "/api/catalog", 200, REF): 1})
ACTIONS = {
    "reader-search": REF_AUTO + Counter({("POST", "/api/search", 200, ""): 1}),
    "reader-search-open": AUTO + Counter({("GET", DOC, 200, SEARCH): 1}),
    "reader-favorite-add": Counter({("PUT", SHELF_WRITE, 200, ""): 1}),
    "reader-question-old": Counter({("POST", "/api/answers", 200, ""): 1, ("GET", "/api/catalog", 200, REF): 1}),
    "reader-cite-old": REF_AUTO + Counter({("GET", DOC, 200, REV): 1}),
    "reader-cite-stale": REF_AUTO
    + Counter({("GET", DOC, 404, REV): 1, ("GET", "/api/catalog", 200, "number=1"): 1}),
    "reader-open-space": AUTO
    - Counter({("GET", "/api/catalog", 200, ""): 1})
    + Counter({("GET", "/api/catalog", 200, SPACE): 1}),
    "reader-open-new": AUTO + Counter({("GET", DOC, 200, ""): 1}),
    "reader-question-new": Counter({("POST", "/api/answers", 200, ""): 1, ("GET", "/api/catalog", 200, REF): 1}),
    "reader-cite-new": REF_AUTO + Counter({("GET", DOC, 200, REV): 1}),
    "reader-favorite-list": REF_AUTO + Counter({("GET", SHELF_ROUTE, 200, SHELF): 1}),
    "reader-favorite-remove": REF_AUTO
    + Counter({("PUT", SHELF_WRITE, 200, ""): 1, ("GET", SHELF_ROUTE, 200, SHELF): 1}),
}


def query_shape(query):
    if query in ("", "catalog=true", "number=1"):
        return query
    params = parse_qs(query, keep_blank_values=True, strict_parsing=True)
    if (
        params.keys() == {"number", "metadata", "space"}
        and params["number"] == ["1"]
        and params["metadata"] == [""]
        and len(params["space"]) == 1
        and re.fullmatch(r"[a-f0-9]{32}", params["space"][0])
    ):
        return SPACE
    if params.keys() == {"source"} and params["source"] == ["検索"]:
        return SEARCH
    if params.keys() == {"kind"} and params["kind"] == ["お気に入り"]:
        return SHELF
    for name, shape in (("references", REF), ("revision", REV)):
        if params.keys() == {name} and len(params[name]) == 1 and re.fullmatch(r"[a-f0-9]{32}", params[name][0]):
            return shape
    raise ValueError("読者の操作区間に未登録の照会条件があります。")


AUDIT_WRITES = {"INSERT audit", "INSERT audit-trace"}
FENCE = {"UPDATE doc", "UPDATE group", "UPDATE policy"}
CORE_READS = {"SELECT doc", "SELECT governance", "SELECT group", "SELECT policy", "SELECT rev"}


def expected_writes(action, route):
    method, path, status, _ = route
    if path == DOC and method == "GET" and status == 200 or path == "/api/answers":
        return AUDIT_WRITES
    if path == SHELF_WRITE:
        return FENCE | {"INSERT favorite" if action == "reader-favorite-add" else "DELETE favorite"}
    return set()


def required_reads(route):
    _, path, _, query = route
    if path == "/api/catalog" and query in (SPACE, REF):
        return CORE_READS
    if path in ("/api/search", "/api/answers"):
        return CORE_READS | {"SELECT index"}
    if path == DOC:
        return CORE_READS
    if path in (SHELF_WRITE, SHELF_ROUTE):
        return CORE_READS | {"SELECT favorite"}
    return {"SELECT governance"}


def expected_delta(action):
    writes = set().union(*(expected_writes(action, row) for row in ACTIONS[action]))
    operation = {"INSERT": "C", "UPDATE": "U", "DELETE": "D"}
    return sorted(operation[row.split()[0]] + " " + row.split()[1] for row in writes)


def checked_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("読者の操作区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "objects_unchanged", "delta", "revision_matched"}
            or any(row[key] is not True for key in ("storage_checked", "objects_unchanged", "revision_matched"))
            or row["delta"] != expected_delta(action)
        ):
            raise ValueError("読者の確定行・原本・版の検査が不足または不一致です。")
        selected = [event for event in events if len(event) == 7 and event[5] == action]
        if (
            Counter(tuple(request) for request in row["requests"]) != ACTIONS[action]
            or Counter((*event[1:4], event[6]) for event in selected) != ACTIONS[action]
        ):
            raise ValueError(f"読者の操作区間に欠測・余分な通信があります。{action}")
        for screen, method, path, status, statements, _, query in selected:
            route = method, path, status, query
            writes = {statement for statement in statements if not statement.startswith("SELECT ")}
            if (
                screen != "documents"
                or writes != expected_writes(action, route)
                or not required_reads(route) <= set(statements)
            ):
                raise ValueError(f"読者の画面・読取り・更新範囲が不一致です。{action}")


def report_rows(events, checks):
    checked_actions(events, checks)
    labels = {
        "reader-search": "文書検索（権限外・未承認版を除外）",
        "reader-search-open": "検索結果から旧公開版を閲覧",
        "reader-favorite-add": "旧公開版を本人のお気に入りに追加",
        "reader-question-old": "改訂の承認待ちに旧公開版を質問",
        "reader-cite-old": "旧公開版の引用箇所を表示",
        "reader-cite-stale": "最終承認後に旧引用を拒否・一覧のみ復帰",
        "reader-open-space": "一覧から対象スペースを選んで該当新版の行を表示",
        "reader-open-new": "対象スペースの一覧から新版の本文を表示",
        "reader-question-new": "最終承認後の新版を質問",
        "reader-cite-new": "新版の同一節を強調表示",
        "reader-favorite-list": "本人の棚と現在の公開版を表示",
        "reader-favorite-remove": "本人の棚からお気に入りを解除",
    }
    result = [
        "",
        "## 読者の検索・本文・引用・個人棚（QA-125）",
        "",
        "同じ合成文書を承認待ちから最終承認後まで操作し、HTTP全通信区間、同一版・節・本文、SQLiteの物理版・監査索引、棚の本人・対象IDと確定行を照合。原本オブジェクトは不変。実AWS・実モデルでの応答は未検証。",
        "",
        "| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 |",
        "|---|---|---|",
    ]
    for action, requests in ACTIONS.items():
        text = "・".join(
            f"{method} {path}{'?' + query if query else ''} → {status}×{count}"
            for (method, path, status, query), count in requests.items()
        )
        result.append(f"|{labels[action]}|{text}|{'、'.join(expected_delta(action)) or 'なし'}|")
    return result
