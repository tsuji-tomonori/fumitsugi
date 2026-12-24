"""画面操作ごとの通信範囲を実測と照合する。"""

from collections import Counter

DOC = "/api/documents/{key}"
DRAFT = DOC + "/personal-draft"
REV = DOC + "/revisions"
AUTO = Counter(
    {
        ("GET", "/api/me", 200, "catalog=true"): 1,
        ("GET", "/api/groups", 200, ""): 1,
        ("GET", "/api/catalog", 200, ""): 1,
    }
)
SINGLE = Counter({("GET", "/api/documents", 200, "workspace=true&document={key}"): 1})
ACTIONS = {
    "create": AUTO + SINGLE + Counter({("POST", "/api/documents", 201, ""): 1, ("GET", DRAFT, 200, ""): 1}),
    "open": AUTO
    + SINGLE
    + Counter(
        {("GET", "/api/me", 200, ""): 1, ("GET", DOC, 200, "workspace=true"): 1, ("GET", DRAFT, 200, ""): 1}
    ),
    "preview": Counter(),
    "cancel": Counter(),
    "draft": Counter({("PUT", DRAFT, 200, ""): 1}),
    "submit": AUTO
    + Counter({("POST", REV, 201, ""): 1, ("GET", "/api/catalog", 200, "view=workspace&number=1"): 1}),
}
# 文書の論理版、個人下書き世代、保存済みの版数、公開版の有無、申請中の版の有無
STATES = {
    "create": [1, 0, 0, False, False],
    "open": [3, 0, 1, True, False],
    "preview": [3, 0, 1, True, False],
    "cancel": [3, 0, 1, True, False],
    "draft": [3, 1, 1, True, False],
    "submit": [4, 1, 2, True, True],
}
LABELS = {
    "create": ("執筆を始める", "create_doc", "初期文書・設定"),
    "open": ("編集画面を開く", "open_doc / visit", "作業版と個人下書きの読込"),
    "preview": ("プレビュー", "preview", "ブラウザー内表示のみ"),
    "cancel": ("公開確認の取消", "open_submission / close_submission", "未送信"),
    "draft": ("下書きを保存", "keep_personal", "個人下書き・ファイルと競合防止用レコード"),
    "submit": ("公開申請を確定", "save", "文書・承認待ちの版・改訂本文オブジェクト"),
}
# 物理行の更新と業務状態の変更は別。個人下書き保存も文書の競合防止用行を更新する。
WRITES = {
    "create": {"INSERT doc"},
    "draft": {"UPDATE doc", "INSERT personal-draft", "INSERT personal-draft-file"},
    "submit": {"UPDATE doc", "INSERT rev"},
}
ALLOWED = {
    "create": {"doc", "policy", "group"},
    "draft": {"doc", "policy", "group", "personal-draft", "personal-draft-file"},
    "submit": {"doc", "policy", "group", "rev", "audit", "audit-trace", "index", "outbox"},
}


def checked_actions(events, checks):
    """ブラウザーの送受信、サーバーの実行SQL、検査完了の範囲を独立に比較する。"""
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("画面操作の検査が欠落または重複しています。")
    if any(len(r) == 7 and r[5] not in ACTIONS for r in events):
        raise ValueError("未登録の画面操作です。")
    result = {}
    for row in checks:
        if (
            set(row) != {"action", "requests", "storage_checked", "state"}
            or row["storage_checked"] is not True
            or not isinstance(row["state"], list)
            or list(map(type, row["state"])) != [int, int, int, bool, bool]
            or row["state"] != STATES[row["action"]]
        ):
            raise ValueError("画面操作の保存先検査が不正です。")
        action = row["action"]
        expected = ACTIONS[action]
        observed = Counter(tuple(r) for r in row["requests"])
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        server = Counter((*r[1:4], r[6]) for r in actual)
        if observed != expected or server != expected:
            raise ValueError(f"画面操作の通信が不一致です。{action}")
        for screen, method, path, _, queries, _, _ in actual:
            # 遷移を完了するまでは元の画面名が採取される。実通信のラベルを保持する。
            if screen not in {"workspace", "initial"}:
                raise ValueError("画面操作が別画面に付け替えられています。")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET":
                # 詳細の読込は閲覧監査を記録する。その他の通常読込に業務の更新を混ぜない。
                allowed = {"INSERT audit", "INSERT audit-trace"} if path == DOC else set()
                if writes != allowed:
                    raise ValueError(f"画面読込の更新先が不一致です。{action}")
                continue
            if (
                not WRITES[action] <= writes
                or any(q.split()[-1] not in ALLOWED[action] for q in writes)
                or (("INSERT audit" in writes) != ("INSERT audit-trace" in writes))
            ):
                raise ValueError(f"画面操作の更新先が不一致です。{action}")
        result[action] = expected
    return result


def describe_actions(spec, events, checks):
    checked_actions(events, checks)
    rows = [
        "",
        "## 執筆操作の受入条件 QA-046",
        "",
        "合成ブラウザーの操作区間ごとに通信の件数を照合し、SQLiteの確定状態と本文オブジェクトも検査する。",
        "プレビューと公開確認の取消はそれ以前の文書作成を取り消す操作ではない。",
        "",
        "| 操作 | 実装 | 送信／読込・HTTP応答 | 権限 | 更新先・結果 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for key, (label, implementation, effect) in LABELS.items():
        requests, permissions = [], []
        for (method, path, status, query), count in sorted(ACTIONS[key].items()):
            op = spec["paths"][path][method.lower()]
            action_type = "自動読込" if method == "GET" else "手動送信"
            display = path + ("?" + query if query else "")
            requests.append(f"{action_type} [{method} {display}](apis/{op['operationId']}.md) {status} × {count}")
            permissions.append(op["x-fumitsugi-permission"])
        rows.append(
            f"|{label}|{implementation}|{'、'.join(requests) or '通信なし'}|"
            f"{'、'.join(dict.fromkeys(permissions)) or '画面内'}|{effect}|"
        )
    rows.extend(
        [
            "",
            "| 操作 | 文書更新番号 | 個人世代 | 保存済みの版数 | 公開版 | 申請版 |",
            "| --- | ---: | ---: | ---: | --- | --- |",
        ]
    )
    for row in checks:
        values = [str(v) if type(v) is int else ("あり" if v else "なし") for v in row["state"]]
        rows.append("|" + "|".join([LABELS[row["action"]][0], *values]) + "|")
    rows.extend(
        [
            "",
            "SQLiteのレコード種別は単一の entries 表上の論理区分。S3利用時の本文保存先は revisions/{revision} で、"
            "この試験は同じ Objects.save のローカル保存分岐を検査する。実AWSへの書込実績ではない。",
            "",
            "未照合：他の編集操作や通信失敗時の分岐はこの区間検査に含まない。添付取得の閲覧権限境界は別節で検査する。",
        ]
    )
    return rows
