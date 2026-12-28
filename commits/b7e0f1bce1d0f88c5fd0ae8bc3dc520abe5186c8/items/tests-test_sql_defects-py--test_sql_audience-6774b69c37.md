# 一覧を読む人は現在所属しない公開先の文書をページに含めない。

検査項目 `tests/test_sql_defects.py::test_sql_audience`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L140 (keys, after) == ((("b", 8),), before) → ((('b', 8),),..., 'floor': 0}) == ((('b', 8),),..., 'floor': 0})
```
