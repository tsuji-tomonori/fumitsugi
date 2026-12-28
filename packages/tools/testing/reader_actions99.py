"""閲覧・添付の権限境界を操作区間の実通信と保存状態から検証する。"""

import hashlib
import re
from collections import Counter
from urllib.parse import parse_qs

DOWNLOAD = "/api/documents/{key}/attachments/{name}"
QUERY = "revision=<revision>&workspace=false"
ACTIONS = {
    "attachment-allowed": Counter({("GET", DOWNLOAD, 200, QUERY): 1}),
    "attachment-stale-version": Counter({("GET", DOWNLOAD, 404, QUERY): 1}),
    "attachment-current-version": Counter({("GET", DOWNLOAD, 200, QUERY): 1}),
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
    by_action = {row["action"]: row for row in checks}
    old = by_action["attachment-allowed"].get("revision")
    new = by_action["attachment-current-version"].get("revision")
    if (
        not all(isinstance(value, str) and re.fullmatch(r"[a-f0-9]{32}", value) for value in (old, new))
        or old == new
    ):
        raise ValueError("添付取得の旧版・新版を区別できません。")
    versions = {
        "attachment-allowed": (old, old, b"abc"),
        "attachment-stale-version": (old, new, None),
        "attachment-current-version": (new, new, b"xyz"),
        "attachment-revoked": (new, new, None),
    }
    for row in checks:
        action = row["action"]
        revision, published, payload = versions[action]
        if (
            set(row)
            != {
                "action",
                "requests",
                "storage_checked",
                "download_count",
                "revision_matched",
                "delta",
                "revision",
                "published_revision",
                "attachment_sha256",
            }
            or row["revision"] != revision
            or row["published_revision"] != published
            or row["attachment_sha256"] != (hashlib.sha256(payload).hexdigest() if payload is not None else None)
            or row["storage_checked"] is not True
            or row["revision_matched"] is not True
        ):
            raise ValueError("閲覧操作の保存先または版の検証が不足しています。")
        count = int(action in {"attachment-allowed", "attachment-current-version"})
        if row["delta"] != (["C audit", "C audit-trace"] if count else []):
            raise ValueError("添付取得による確定物理行が不一致です。")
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
            if count:
                required |= {"SELECT rev", "INSERT audit", "INSERT audit-trace"}
            if action == "attachment-stale-version":
                required.add("SELECT rev")
            writes = Counter(query for query in queries if not query.startswith("SELECT "))
            expected_writes = Counter(["INSERT audit", "INSERT audit-trace"] if count else [])
            if screen != "documents" or not required <= set(queries) or writes != expected_writes:
                raise ValueError("閲覧操作に別画面または業務更新が混入しています。")


def report_rows(events, checks):
    checked_reader_actions(events, checks)
    return [
        "",
        "## 添付取得の公開版切替と閲覧承認取消後の画面・通信・確定状態（QA-111）",
        "",
        "同名・異なる内容の添付を持つ2版を用い、承認前の旧版、公開切替直後の旧画面、再読込後の新版、閲覧承認取消後を比較する。合成ブラウザー・実HTTP・全SQLite確定行・本文を照合。",
        "",
        "| 操作 | APIと照会条件 | 応答 | ダウンロード開始 | 確定物理行・本文 |",
        "|---|---|---|---|---|",
        f"|承認された閲覧者の添付取得| GET {DOWNLOAD} {QUERY}|200|1件・内容一致|監査2行のみ・本文不変|",
        f"|新版公開直後の古い画面| GET {DOWNLOAD} {QUERY}|404|0件・本文漏えいなし|不変|",
        f"|再読込した新版の同名添付| GET {DOWNLOAD} {QUERY}|200|1件・新版内容一致|監査2行のみ・本文不変|",
        f"|閲覧承認を取り消した後の同じ取得| GET {DOWNLOAD} {QUERY}|404|0件・本文漏えいなし|不変|",
        "明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。",
    ]
