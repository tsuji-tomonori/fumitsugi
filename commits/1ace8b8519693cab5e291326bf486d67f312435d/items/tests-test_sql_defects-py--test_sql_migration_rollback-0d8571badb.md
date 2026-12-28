# 移行担当者は閲覧世代補填の直後に停止しても旧形式のまま再開できる。

検査項目 `tests/test_sql_defects.py::test_sql_migration_rollback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L167 after == before → {'rows': [['d...], 'floor': 0} == {'rows': [['d...], 'floor': 0}
```
