# 移行は許可した実行ロールだけに再実行可能な権限を付ける。

検査項目 `tests/test_storage.py::test_migration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → IAMロールARNが不正です。
L68 worker.migrate({}, None)["migrated"] → True
L69 worker.migrate({}, None)["migrated"] → True
L71 statements.count("CREATE ROLE fumitsugi_app WITH LOGIN") == 1 → 1 == 1
L72 all("ON SCHEMA public" not in sql for sql in statements) → True
L73 statements.count("GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app") == 2 → 2 == 2
```
