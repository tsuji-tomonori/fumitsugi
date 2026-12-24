"""閲覧・添付の権限境界を操作区間の実通信と保存状態から検証する。"""

import re
from collections import Counter
from urllib.parse import parse_qs

DOWNLOAD = "/api/documents/{key}/attachments/{name}"
QUERY = "revision=<revision>&workspace=false"
ACTIONS = {
    "attachment-allowed": Counter({("GET", DOWNLOAD, 200, QUERY): 1}),
    "attachment-revoked": Counter({("GET", DOWNLOAD, 404, QUERY): 1}),
}


def query_shape(query):
    params = parse_qs(query, keep_blank_values=True, strict_parsing=True)
    if (
        params.keys() != {"revision", "workspace"}
        or params["workspace"] != ["false"]
        or len(params["revision"]) != 1
        or not re.fullmatch(r"[a-f0-9]{32}", params["revision"][0])
    ):
        raise ValueError("添付操作の照会条件が不一致です。")
    return QUERY


def checked_reader_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("閲覧操作の検査が欠落または重複しています。")
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "download_count", "revision_matched"}
            or row["storage_checked"] is not True
            or row["revision_matched"] is not True
        ):
            raise ValueError("閲覧操作の保存先または版の検証が不足しています。")
        count = 1 if action == "attachment-allowed" else 0
        if type(row["download_count"]) is not int or row["download_count"] != count:
            raise ValueError("閲覧操作のダウンロード結果が異なります。")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(item) for item in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError("添付取得の通信区間に欠測または余分な通信があります。")
        for screen, _, _, _, queries, _, _ in actual:
            required = {"SELECT access", "SELECT doc", "SELECT governance", "SELECT group", "SELECT policy"}
            if action == "attachment-allowed":
                required |= {"SELECT rev", "INSERT audit", "INSERT audit-trace"}
            writes = {query for query in queries if not query.startswith("SELECT ")}
            expected_writes = {"INSERT audit", "INSERT audit-trace"} if action == "attachment-allowed" else set()
            if screen != "documents" or not required <= set(queries) or writes != expected_writes:
                raise ValueError("閲覧操作に別画面または業務更新が混入しています。")


def report_rows(events, checks):
    checked_reader_actions(events, checks)
    return [
        "",
        "## 添付取得と閲覧承認取消後の画面・通信・確定状態（QA-111）",
        "",
        "同じ画面・同じ文書版の添付取得を、閲覧承認の取消前後で比較する。合成ブラウザーと実HTTP、SQLite確定文書・版・本文の独立読出しを照合。",
        "",
        "| 操作 | APIと照会条件 | 応答 | ダウンロード開始 | 文書・版・本文 |",
        "|---|---|---|---|---|",
        f"|承認された閲覧者の添付取得| GET {DOWNLOAD} {QUERY}|200|1件・内容一致|不変|",
        f"|閲覧承認を取り消した後の同じ取得| GET {DOWNLOAD} {QUERY}|404|0件・本文漏えいなし|不変|",
        "明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。",
    ]
