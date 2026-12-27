# 実行環境の実import先で値・抽出・計算・集計・表示・拒否を同じ業務入力から独立観測する。

検査項目 `tests/test_native_capacity.py::test_native_data_model_business_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L762 adapter.__package__ == package → 'packages.fro...d.src.web_app' == 'packages.fro...d.src.web_app'
L763 adapter.__name__ == (package + "." if package else "") + "native_data_model" → 'packages.fro...ve_data_model' == 'packages.fro...ve_data_model'
L764 set(adapter.__all__) == set(modules) → {'chart_engin..._engine', ...} == {'chart_engin..._engine', ...}
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_chart' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_chart.py'> is <module 'packages.model.src.spreadsheet_chart' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_chart.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_data_table' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_data_table.py'> is <module 'packages.model.src.spreadsheet_data_table' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_data_table.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_layout' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_layout.py'> is <module 'packages.model.src.spreadsheet_layout' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_layout.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_limits' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_limits.py'> is <module 'packages.model.src.spreadsheet_limits' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_limits.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_pivot' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_pivot.py'> is <module 'packages.model.src.spreadsheet_pivot' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_pivot.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_rules' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_rules.py'> is <module 'packages.model.src.spreadsheet_rules' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_rules.py'>
L766 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_workbook' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_workbook.py'> is <module 'packages.model.src.spreadsheet_workbook' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_workbook.py'>
L794 [data.cells(sheet)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16] → [4, 6, 8, 10, 12, 14, ...] == [4, 6, 8, 10, 12, 14, ...]
L795 data.stats(sheet, data.table(sheet, named)) == (7, 7) → (7, 7) == (7, 7)
L796 adapter.rule_engine.violations(sheet) == [] → [] == []
期待した例外 EditViolation → B2 範囲内の整数を入力してください。
L801 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L803 (capacity["rows"], capacity["columns"], capacity["cells"], capacity["workbook_bytes"]) == (
        1000,
        100,
        5000,
        100000,
    ) → (1000, 100, 5000, 100000) == (1000, 100, 5000, 100000)
期待した例外 ValueError → 行列数を確認してください。
L812 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L814 layout["initial_sheet"] == sheet["id"] → 'sheet' == 'sheet'
L817 [data.cells(current)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16] → [4, 6, 8, 10, 12, 14, ...] == [4, 6, 8, 10, 12, 14, ...]
L818 not problems[sheet["id"]] → not {}
L819 links[(sheet["id"], 1, 2)] == {(sheet["id"], 1, 1)} → {('sheet', 1, 1)} == {('sheet', 1, 1)}
L820 adapter.workbook_engine.equivalent(calculated) → True
L824 {r[0]["value"]: r[1]["value"] for r in results["matrix"][:-1]} == {
        "text:" + k: v for k, v in wanted.items()
    } → {'text:人事': 2...'text:開発': 10} == {'text:営業': 1...'text:開発': 10}
L827 results["matrix"][-1][1]["value"] == 70 → 70 == 70
L831 {r["label"]: r["values"][0] for r in observed["items"]} == {"text:" + k: v for k, v in wanted.items()} → {'text:人事': 2...'text:開発': 10} == {'text:営業': 1...'text:開発': 10}
L836 data.stats(grid.sheet, data.table(grid.sheet, named)) == (2, 7) → (2, 7) == (2, 7)
L837 data.visible_rows(grid.sheet) == [0, 1, 5, 8, 9, 10, 11, 12, 13] → [0, 1, 5, 8, 9, 10, ...] == [0, 1, 5, 8, 9, 10, ...]
L839 visible["matrix"][-1][1]["value"] == 16 → 16 == 16
L841 [(r["label"], r["values"]) for r in shown["items"]] == [("text:営業", [16])] → [('text:営業', [16])] == [('text:営業', [16])]
L842 original == pristine and before["sheets"][0] == sheet → ({'format_vers...mance'}], ...} == {'format_vers...mance'}], ...}
```
