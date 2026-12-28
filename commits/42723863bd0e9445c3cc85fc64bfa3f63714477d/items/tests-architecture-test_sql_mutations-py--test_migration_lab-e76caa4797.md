# 検証担当者は補填と版記録の前後を観測し、未知の読取形式には更新をかけない。

検査項目 `tests/architecture/test_sql_mutations.py::test_migration_lab`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L129 tuple(points) == migration_lab.POINTS → ('before-sche...r-floor', ...) == ('before-sche...r-floor', ...)
L130 sql[0] == "BEGIN IMMEDIATE" and sql[-2:] == ["PRAGMA user_version=1", "COMMIT"] → ('BEGIN IMMEDIATE' == 'BEGIN IMMEDIATE'
L131 sql[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries") → True
L132 sql[3].startswith("UPDATE entries SET version=version+1") → True
L135 db.execute("PRAGMA user_version").fetchone() == (1,) → (1,) == (1,)
期待した例外 ValueError → この実験で読めない形式です。
L139 tuple(points) == migration_lab.POINTS * 2 → ('before-sche...r-floor', ...) == ('before-sche...r-floor', ...)
L140 sql[-1] == "ROLLBACK" → 'ROLLBACK' == 'ROLLBACK'
```
