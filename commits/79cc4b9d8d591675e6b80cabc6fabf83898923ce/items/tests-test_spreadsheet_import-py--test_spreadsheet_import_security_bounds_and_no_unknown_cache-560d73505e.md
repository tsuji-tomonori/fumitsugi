# 破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L146 preview["blocked"] and "確定値不明" in str(preview["issues"]) → (True and '確定値不明' in "['明細 1!A1: #NAME? 未対応・計算不能。確定値不明、取込不可']")
L150 over["blocked"] → True
```
