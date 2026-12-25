"""受入項目のJUnitにSQLと確定行の照合結果があることを検査する。"""

import ast
import json
from pathlib import Path

NODE = "tests/test_storage.py::"
ROUTE_NODE = NODE + "test_storage_route_journey"
ROUTE_KEY = "storage_route97"
RECEIPTS = {
    NODE + "test_committed_outbox": ("storage_trace97", "receipts", 4),
    NODE + "test_native_storage_replay_boundaries": ("storage_native212", "receipts", 1),
    NODE + "test_migration": ("storage_migration97", "receipt", 1),
    NODE + "test_archived_document_revoked_during_read": ("storage_archive148", "archive_receipt", 1),
}

EXPECTED = {
    "storage_native212": {
        "draft-write": dict(
            status=200,
            commit=True,
            changed=5,
            mutations={
                "INSERT personal-draft": 1,
                "INSERT personal-draft-file": 1,
                "UPDATE doc": 1,
                "UPDATE group": 1,
                "UPDATE policy": 1,
            },
        ),
        "draft-replay": dict(status=200, commit=True, changed=0, mutations={}),
        "draft-changed": dict(status=409, commit=False, changed=0, mutations={}),
        "draft-stale": dict(status=409, commit=False, changed=0, mutations={}),
        "draft-denied": dict(status=403, commit=False, changed=0, mutations={}),
        "native-mismatch": dict(status=500, commit=False, changed=0, mutations={}),
        "native-interrupt": dict(
            status=500,
            commit=False,
            changed=0,
            mutations={"INSERT index": 1, "INSERT notice": 1},
        ),
        "native-retry": dict(
            status=200,
            commit=True,
            changed=3,
            mutations={"DELETE outbox": 1, "INSERT index": 1, "INSERT notice": 1},
        ),
        "native-duplicate": dict(status=200, commit=True, changed=0, mutations={}),
    },
    "storage_archive148": {
        "allowed": {"commit": True, "changed": 2, "mutations": {"INSERT audit": 1, "INSERT audit-trace": 1}},
        "denied": {"commit": False, "changed": 0, "mutations": {}},
        "allowed_status": 200,
        "denied_status": 403,
        "read_renewals": 1,
        "denied_rollbacks": 2,
        "external_group_updates": 1,
        "originals_unchanged": True,
    },
    "storage_trace97": {
        "submit": dict(
            commit=True,
            changed=6,
            mutations={
                "INSERT audit": 1,
                "INSERT audit-trace": 1,
                "INSERT rev": 1,
                "UPDATE doc": 1,
                "UPDATE group": 1,
                "UPDATE policy": 1,
            },
        ),
        "stale": dict(commit=False, changed=0, mutations={}),
        "denied": dict(commit=False, changed=0, mutations={"UPDATE group": 1, "UPDATE policy": 1}),
        "approve": dict(
            commit=True,
            changed=9,
            mutations={
                "INSERT audit": 2,
                "INSERT audit-trace": 2,
                "INSERT outbox": 1,
                "UPDATE doc": 1,
                "UPDATE group": 1,
                "UPDATE policy": 1,
                "UPDATE rev": 1,
            },
        ),
        "worker-interrupt": dict(commit=False, changed=0, mutations={"INSERT index": 1}),
        "worker": dict(
            commit=True, changed=3, mutations={"DELETE outbox": 1, "INSERT index": 1, "INSERT notice": 1}
        ),
        "duplicate": dict(commit=True, changed=0, mutations={}),
    },
    "storage_migration97": {
        "ddl_attempts": 2,
        "failure_seen": True,
        "iam_grants": 2,
        "permission_after_retry": True,
        "preserved_rows": 1,
        "role_creations": 1,
    },
}


def direct_assertions(node):
    path, name = node.split("::")
    key, variable, count = (ROUTE_KEY, "result", 1) if node == ROUTE_NODE else RECEIPTS[node]
    source = ast.parse(Path(path).read_text())
    function = next((n for n in source.body if isinstance(n, ast.FunctionDef) and n.name == name), None)
    if function is None:
        raise ValueError(f"保存先検査が存在しません。{node}")
    result = {
        n.lineno
        for n in function.body
        if isinstance(n, ast.Assert)
        and any(isinstance(child, ast.Name) and child.id == variable for child in ast.walk(n.test))
    }
    if len(result) != count:
        raise ValueError(f"保存先検査式の登録が不一致です。{key}")
    return result


def receipt(values, node):
    saved = {key for key in values if key in EXPECTED or key == ROUTE_KEY}
    if node == ROUTE_NODE:
        from packages.tools.testing.storage_routes import read_scope, row_reference_scope, validate_receipt

        if saved != {ROUTE_KEY} or len(values[ROUTE_KEY]) != 1:
            raise ValueError("保存先検査証跡が欠落または重複しています。")
        actual = json.loads(values[ROUTE_KEY][0])
        measured, unreachable = validate_receipt(actual)
        reads = read_scope(actual)
        if not direct_assertions(node) <= {int(line) for line in values.get("assertion_line", [])}:
            raise ValueError("保存先検査式が未実行です。")
        rows = [
            "#### 業務HTTP・非同期処理の実行SQLと確定行（QA-114）",
            "合成SQLiteの実行SQLと独立した対象行・物理版・原本を照合。呼出し先の動的種別を別行に展開。実DSQLの動作保証ではない。",
            f"- 静的登録：{actual['static']['kinds']}種別、{actual['static']['write_rows']}更新行のうち実測{measured}行。読取り静的{actual['static']['read_rows']}行：実SQL {reads['sql']}行、呼出しのみ（キャッシュ等）{reads['call_only']}行、Wiki.rowの実参照種別なし{reads['not_called_kind']}行、その他未実測{reads['unmeasured']}行。",
            "- Wiki.row の未参照種別（他の読取り入口とは別）： " + "・".join(row_reference_scope()),
            f"- 静的展開のみで到達しない更新：{unreachable[0][0]}:{unreachable[0][1]} ({unreachable[0][3]})。解除はお気に入りに限定。",
            "",
            "| 工程 | 入口 | HTTP等結果 | 確定差分行数 | SQL書込みの実測 |",
            "|---|---|---:|---:|---|",
        ]
        for label, row in actual["routes"].items():
            method, route, code = row["route"]
            mutations = "・".join(f"{k}: {v}" for k, v in row["mutations"].items()) or "なし"
            rows.append(f"|{label}|`{method} {route}`|{code}|{row['changed']}|{mutations}|")
        return rows
    if node not in RECEIPTS:
        if saved:
            raise ValueError("保存先検査証跡の受入条件が不一致です。")
        return []
    key, _, _ = RECEIPTS[node]
    if saved != {key} or len(values[key]) != 1:
        raise ValueError("保存先検査証跡が欠落または重複しています。")
    actual = json.loads(values[key][0])
    if json.dumps(actual, sort_keys=True) != json.dumps(EXPECTED[key], sort_keys=True):
        raise ValueError("SQLと確定行の照合結果が期待と一致しません。")
    expected_lines = direct_assertions(node)
    observed = {int(line) for line in values.get("assertion_line", [])}
    if not expected_lines <= observed:
        raise ValueError("保存先検査式が未実行です。")
    if key == "storage_native212":
        rows = [
            "#### 表計算再送・非同期索引の実SQLと確定行（QA-212）",
            "下書きHTTPの同一再送・拒否、実ワーカーの破損検出・通知SQL直後の中断・再配送・重複を独立SQLiteで観測。",
            "ワーカーの200/500はHTTPではなく、合成キューイベントの実batchItemFailuresが空/対象1件という区分。",
            "対象キーの物理版差分・確定原本を照合し、破損は読取り境界で注入して原本を書き換えない。実DSQL・SQSは未実行。",
            "",
            "| 工程 | 結果 | 確定 | 確定行差分 | 実行した更新SQL |",
            "|---|---:|---|---:|---|",
        ]
        for name, row in actual.items():
            changes = "・".join(f"{k}: {v}" for k, v in row["mutations"].items()) or "なし"
            rows.append(
                f"|{name}|{row['status']}|{'COMMIT' if row['commit'] else 'ROLLBACK'}|{row['changed']}|{changes}|"
            )
        return rows
    if key == "storage_archive148":
        return [
            "#### 公開履歴の再認可と保存先（QA-148）",
            "実HTTP・別接続の合成SQLite。固定旧版の原本を読み終えた時点で、別の許可されたHTTPが編集資格を更新する。",
            f"- 正常HTTP {actual['allowed_status']}：読取り再開 {actual['read_renewals']} 回、確定監査本体・索引 {actual['allowed']['changed']} 行。",
            f"- 外部の組織変更 {actual['external_group_updates']} 行後に旧版取得 HTTP {actual['denied_status']}：拒否側の確定差分 {actual['denied']['changed']} 行、ROLLBACK {actual['denied_rollbacks']} 回。",
            "- 旧版・現行版の原本を変更せず、拒否側の新規監査なし。実DSQLの並行性や最終認可後の競合を一般証明するものではない。",
        ]
    if key == "storage_migration97":
        return [
            "#### 移行の検査（OPS-006）",
            "合成SQLiteでDDLを適用。DSQLロールと権限付与はスタブ。途中停止後に再適用した。",
            f"- DDL：{actual['ddl_attempts']} 回、ロール作成：{actual['role_creations']} 回、権限対象：{actual['iam_grants']} 件",
            f"- 失敗を検出し再試行で付与成功。既存行・物理版・内容の維持：{actual['preserved_rows']} 件",
        ]
    labels = {
        "submit": "申請",
        "stale": "古い更新番号の拒否",
        "denied": "自己承認の拒否",
        "approve": "承認",
        "worker-interrupt": "索引の途中停止",
        "worker": "索引の再試行",
        "duplicate": "重複配送",
    }
    rows = [
        "#### SQLiteの実行SQLと確定行の照合（PUB-035）",
        "HTTP経路は実装のFastAPI、キューの配送は合成イベント。SQLiteトレースとStore引数を照合し、"
        "別接続で読み取った全行の差分・物理版・版と本文の対応を確認した。",
        "",
        "| 工程 | 確定 | 確定行の差分数 | 実行した更新SQLの件数（ロールバック前を含む） |",
        "| --- | --- | ---: | --- |",
    ]
    for name in labels:
        row = actual[name]
        mutations = "、".join(f"{kind} × {count}" for kind, count in row["mutations"].items()) or "なし"
        rows.append(
            f"| {labels[name]} | {'COMMIT' if row['commit'] else 'ROLLBACK'} | {row['changed']} | {mutations} |"
        )
    rows.extend(["", "実AWS・実DSQLでは未実行。他の業務の実行SQL全量を保証するものではない。"])
    return rows
