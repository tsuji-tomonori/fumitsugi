# 利用者は同じIDの文書と個人情報を取り違えない。

検査項目 `tests/test_sql_defects.py::test_sql_record_kind`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L131 (profile, after) == ({"id": "a", "name": "person"}, before) → ({'id': 'a', ..., 'floor': 0}) == ({'id': 'a', ..., 'floor': 0})
```
