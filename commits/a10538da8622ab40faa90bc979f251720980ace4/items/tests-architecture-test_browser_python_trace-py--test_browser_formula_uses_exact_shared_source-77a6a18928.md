# APIとブラウザーで単一の副作用なし数式正本を使い、偽の同名コピーを拒否する。

検査項目 `tests/architecture/test_browser_python_trace.py::test_browser_formula_uses_exact_shared_source`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
L284 files["/spreadsheet_limits.py"] == "./spreadsheet_limits.py" → './spreadsheet_limits.py' == './spreadsheet_limits.py'
L285 files["/spreadsheet_export.py"] == "./spreadsheet_export.py" → './spreadsheet_export.py' == './spreadsheet_export.py'
L286 files["/spreadsheet_import.py"] == "./spreadsheet_import.py" → './spreadsheet_import.py' == './spreadsheet_import.py'
L287 files["/spreadsheet_layout.py"] == "./spreadsheet_layout.py" → './spreadsheet_layout.py' == './spreadsheet_layout.py'
L288 files["/spreadsheet_workbook.py"] == "./spreadsheet_workbook.py" → './spreadsheet_workbook.py' == './spreadsheet_workbook.py'
L289 files["/spreadsheet_rules.py"] == "./spreadsheet_rules.py" → './spreadsheet_rules.py' == './spreadsheet_rules.py'
L290 files["/spreadsheet_display.py"] == "./spreadsheet_display.py" → './spreadsheet_display.py' == './spreadsheet_display.py'
L291 files["/spreadsheet_chart.py"] == "./spreadsheet_chart.py" → './spreadsheet_chart.py' == './spreadsheet_chart.py'
L292 files["/spreadsheet_pivot.py"] == "./spreadsheet_pivot.py" → './spreadsheet_pivot.py' == './spreadsheet_pivot.py'
L293 files["/spreadsheet_formula.py"] == "./spreadsheet_formula.py" → './spreadsheet_formula.py' == './spreadsheet_formula.py'
L294 files["/spreadsheet_functions.py"] == "./spreadsheet_functions.py" → './spreadsheet_functions.py' == './spreadsheet_functions.py'
L295 files["/spreadsheet_data_table.py"] == "./spreadsheet_data_table.py" → './spreadsheet_data_table.py' == './spreadsheet_data_table.py'
L296 (root / DIST / formula.name).read_bytes() == formula.read_bytes() → b'value = 42\n' == b'value = 42\n'
L297 inventory(root)[formula.name]["sha256"] == sha256(formula.read_bytes()).hexdigest() → '88f92d58d970...716c3e1e84682' == '88f92d58d970...716c3e1e84682'
期待した例外 ValueError → 表計算の共通数式正本を確認してください。
```
