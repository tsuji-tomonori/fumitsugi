# 移行は許可した実行ロールだけに再実行可能な権限を付ける。

検査項目 `tests/test_storage.py::test_migration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 移行の検査（OPS-006）

合成SQLiteでDDLを適用。DSQLロールと権限付与はスタブ。途中停止後に再適用した。

- DDL：2 回、ロール作成：1 回、権限対象：2 件

- 失敗を検出し再試行で付与成功。既存行・物理版・内容の維持：1 件

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → IAMロールARNが不正です。
L70 worker.migrate({}, None)["migrated"] → True
L71 worker.migrate({}, None)["migrated"] → True
L73 statements.count("CREATE ROLE fumitsugi_app WITH LOGIN") == 1 → 1 == 1
L74 all("ON SCHEMA public" not in sql for sql in statements) → True
L75 statements.count("GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app") == 2 → 2 == 2
期待した例外 TimeoutError → 権限付与が一時停止した
L83 receipt == {
        "ddl_attempts": 2,
        "role_creations": 1,
        "iam_grants": 2,
        "failure_seen": True,
        "permission_after_retry": True,
        "preserved_rows": 1,
    } → {'ddl_attempt...n': True, ...} == {'ddl_attempt...n': True, ...}
```
