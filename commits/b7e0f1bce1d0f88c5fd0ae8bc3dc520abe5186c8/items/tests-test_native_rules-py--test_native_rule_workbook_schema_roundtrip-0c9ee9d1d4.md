# 型付き規則・保護・解除のHTTP正本を旧版の空欄省略と同じ版に保存する。

検査項目 `tests/test_native_rules.py::test_native_rule_workbook_schema_roundtrip`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L425 "validation_rules" not in plain["tables"][0]["sheets"][0] → 'validation_rules' not in {'id': 'sheet', 'name': 'シート1', 'rows': [{'id': 'r1', 'size': None, 'frozen': False}, {'id': 'r2', 'size': None, 'froz...None, 'frozen': False}, {'id': 'c2', 'size': None, 'frozen': False}, {'id': 'c3', 'size': None, 'frozen': False}], ...}
L433 (
        sheet["validation_rules"] == g.sheet["validation_rules"]
        and sheet["format_rules"] == g.sheet["format_rules"]
    ) → ([{'id': 'rule...es': [], ...}] == [{'id': 'rule...ue': 1}, ...}]
L437 sheet["removed_rules"] == [lock] → ['rule8903f0f...7eeb379fa1ae'] == ['rule8903f0f...7eeb379fa1ae']
L438 Workbook.model_validate(saved).model_dump() == saved → {'format_vers...a2b00439d9'}]} == {'format_vers...a2b00439d9'}]}
```
