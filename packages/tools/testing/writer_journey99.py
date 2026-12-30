"""執筆・差戻し・取下げ・受付の画面操作と確定行を照合する。"""

from collections import Counter

from packages.tools.testing.browser_actions import AUTO, DOC

WORK = AUTO + Counter({("GET", "/api/catalog", 200, "view=workspace&number=1"): 1})
ACTIONS = {
    "writer-personal-restore": Counter(),
    "writer-office-inspect": Counter({("POST", DOC + "/office", 200, ""): 1}),
    "writer-metadata-submit": WORK + Counter({("POST", DOC + "/revisions", 201, ""): 1}),
    "writer-publication-reject": WORK + Counter({("POST", DOC + "/votes", 200, ""): 1}),
    "writer-withdraw-stale": WORK + Counter({("POST", DOC + "/withdrawal", 409, ""): 1}),
    "writer-publication-withdraw": WORK + Counter({("POST", DOC + "/withdrawal", 200, ""): 1}),
    "writer-intake-close": WORK + Counter({("POST", DOC + "/publication", 200, ""): 1}),
    "writer-republish": WORK + Counter({("POST", DOC + "/publication", 200, ""): 1}),
    "writer-intake-reopen": WORK + Counter({("POST", DOC + "/publication", 200, ""): 1}),
    "writer-publication-stale-vote": WORK + Counter({("POST", DOC + "/votes", 409, ""): 1}),
    "writer-publication-approve": WORK + Counter({("POST", DOC + "/votes", 200, ""): 1}),
    "writer-publication-revoked": Counter({("POST", DOC + "/revisions", 403, ""): 1}),
}


def query_shape(query, actor=None, action=None):
    if action == "writer-publication-stale-vote" and actor != "reviewer":
        raise ValueError("古い公開承認の審査担当者が不一致です。")
    if query not in ("", "catalog=true", "workspace=true", "view=workspace&number=1"):
        raise ValueError("執筆者の操作区間に未登録の照会条件があります。")
    return query


FENCE = {"UPDATE doc", "UPDATE group", "UPDATE policy"}
AUDIT = {"INSERT audit", "INSERT audit-trace"}
CORE = {"SELECT governance", "SELECT doc", "SELECT group"}


def expected_writes(action, route):
    method, _, status, _ = route
    if method != "POST" or status >= 400 or action == "writer-office-inspect":
        return set()
    extra = {
        "writer-metadata-submit": {"INSERT rev"},
        "writer-publication-reject": {"UPDATE rev", "INSERT decision"},
        "writer-publication-withdraw": {"UPDATE rev"},
        "writer-publication-approve": {"UPDATE rev", "INSERT outbox"},
    }
    return FENCE | AUDIT | extra.get(action, set())


def required_reads(route):
    method, path, status, _ = route
    if method != "POST":
        return {"SELECT governance"}
    reads = CORE.copy()
    if path == DOC + "/office":
        return reads | {"SELECT office-draft"}
    if status < 400:
        reads.add("SELECT policy")
        if path.endswith(("/revisions", "/votes", "/withdrawal")):
            reads.add("SELECT rev")
        if path.endswith("/revisions"):
            reads.add("SELECT field")
    return reads


def expected_delta(action):
    writes = set().union(*(expected_writes(action, row) for row in ACTIONS[action]))
    operation = {"INSERT": "C", "UPDATE": "U", "DELETE": "D"}
    rows = [operation[row.split()[0]] + " " + row.split()[1] for row in writes]
    if writes:
        rows.append("U group")  # 文書の所有組織と閲覧範囲の二つを同じtxで保護する。
    if action == "writer-publication-approve":
        rows.extend(("C audit", "C audit-trace"))  # 承認と公開は別の監査イベント。
    return sorted(rows)


def checked_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("執筆者の操作区間が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "delta", "new_objects", "publication_unchanged"}
            or row["storage_checked"] is not True
            or row["publication_unchanged"] is not (action != "writer-publication-approve")
            or type(row["new_objects"]) is not int
            or row["new_objects"] != int(action == "writer-metadata-submit")
            or row["delta"] != expected_delta(action)
        ):
            raise ValueError(f"執筆者の確定行・公開版・原本の照合が不一致です。{action}")
        selected = [event for event in events if len(event) == 7 and event[5] == action]
        if (
            Counter(tuple(request) for request in row["requests"]) != ACTIONS[action]
            or Counter((*event[1:4], event[6]) for event in selected) != ACTIONS[action]
        ):
            raise ValueError(f"執筆者の操作区間に欠測・余分な通信があります。{action}")
        for screen, method, path, status, statements, _, query in selected:
            route = method, path, status, query
            writes = {statement for statement in statements if not statement.startswith("SELECT ")}
            if (
                screen != "workspace"
                or writes != expected_writes(action, route)
                or not required_reads(route) <= set(statements)
            ):
                raise ValueError(f"執筆者の画面・読取り・更新範囲が不一致です。{action}")


def report_rows(events, checks):
    checked_actions(events, checks)
    labels = {
        "writer-personal-restore": "自分の作業を読み込む（個人下書き・属性・改訂理由）",
        "writer-office-inspect": "旅費台帳の取込前に形式を検査し、確定行・原本・公開版が変わらないことを確認",
        "writer-metadata-submit": "属性付き改訂の公開申請",
        "writer-publication-reject": "審査担当者が理由付き差戻し",
        "writer-withdraw-stale": "差戻し後の古い取下げ操作を拒否",
        "writer-publication-withdraw": "執筆者本人による公開申請の取下げ",
        "writer-intake-close": "受付停止（既存閲覧承認は維持）",
        "writer-republish": "掲載停止後の再公開（旧閲覧承認は復活しない）",
        "writer-intake-reopen": "受付再開（閲覧承認は復活しない）",
        "writer-publication-stale-vote": "取下げ後に別版が申請された古い公開承認を拒否",
        "writer-publication-approve": "最終承認と新版切替（outboxと承認・公開監査を確定）",
        "writer-publication-revoked": "確認中に執筆所属を失った本人の公開申請を拒否",
    }
    result = [
        "",
        "## 執筆者・審査担当者の追加操作区間（QA-129）",
        "",
        "合成ブラウザーで個人下書き復元・属性付き申請・差戻し・取下げ・受付と再公開・最終承認を実行。全通信、確定原本・対象版・監査索引・閲覧承認を独立照合する。旧公開版は最終承認まで不変。取下げ前の審査担当画面を別版再申請後に操作した公開承認409には新旧申請・公開版・全確定行・監査・通知・outbox・原本の変化がないことを独立照合する。著者の自己承認ボタン・審査者の取下げボタンは表示せず、一般読者の直接取下げ拒否後も保存不変。公開確認中の執筆者の所属を剥奪し、その確定後を基準として本人の公開申請403と全行・本文・通知・監査・outbox不変を照合する。旧版の公開履歴を選択復元するUI/APIは未実装であり、個人下書き復元との混同はしない。実AWSへのキュー配送は対象外。",
        "",
        "| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 | 新しい本文 |",
        "|---|---|---|---:|",
    ]
    for action, requests in ACTIONS.items():
        text = "・".join(
            f"{method} {path}{'?' + query if query else ''} → {status}×{count}"
            for (method, path, status, query), count in requests.items()
        )
        result.append(
            f"|{labels[action]}|{text or 'なし'}|{'、'.join(expected_delta(action)) or 'なし'}|{int(action == 'writer-metadata-submit')}|"
        )
    return result
