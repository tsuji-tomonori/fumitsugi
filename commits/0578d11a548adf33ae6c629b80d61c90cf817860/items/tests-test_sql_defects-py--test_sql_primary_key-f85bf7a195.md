# 永続化担当者は同じ種別とIDを重複登録できず、別種別の同一IDを維持する。

検査項目 `tests/test_sql_defects.py::test_sql_primary_key`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L83 (result, after) == ("conflict", before) → ('conflict', ..., 'floor': 0}) == ('conflict', ..., 'floor': 0})
```
