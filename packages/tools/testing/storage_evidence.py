"""受入項目のJUnitにSQLと確定行の照合結果があることを検査する。"""

import ast
import json
from pathlib import Path

NODE = "tests/test_storage.py::"
RECEIPTS = {
    NODE + "test_committed_outbox": ("storage_trace97", "receipts", 4),
    NODE + "test_migration": ("storage_migration97", "receipt", 1),
}

EXPECTED = {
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
    key, variable, count = RECEIPTS[node]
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
    saved = {key for key in values if key in EXPECTED}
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
