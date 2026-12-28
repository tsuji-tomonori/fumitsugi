# 同じ物理版を読んだ後発の接続は先発の確定行を上書きできない。

検査項目 `tests/test_sql_defects.py::test_sql_stale_version`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L111 (result, after) == ("conflict", committed) → ('conflict', ..., 'floor': 0}) == ('conflict', ..., 'floor': 0})
```
