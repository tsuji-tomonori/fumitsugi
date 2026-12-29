# 実行環境の実import先で値・抽出・計算・集計・表示・拒否を同じ業務入力から独立観測する。

検査項目 `tests/test_native_capacity.py::test_native_data_model_business_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L900 adapter.__package__ == package → 'packages.fro...d.src.web_app' == 'packages.fro...d.src.web_app'
L901 adapter.__name__ == (package + "." if package else "") + "native_data_model" → 'packages.fro...ve_data_model' == 'packages.fro...ve_data_model'
L902 set(adapter.__all__) == set(modules) → {'chart_engin..._engine', ...} == {'chart_engin..._engine', ...}
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_chart' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_chart.py'> is <module 'packages.model.src.spreadsheet_chart' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_chart.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_data_table' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_data_table.py'> is <module 'packages.model.src.spreadsheet_data_table' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_data_table.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_layout' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_layout.py'> is <module 'packages.model.src.spreadsheet_layout' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_layout.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_limits' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_limits.py'> is <module 'packages.model.src.spreadsheet_limits' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_limits.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_pivot' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_pivot.py'> is <module 'packages.model.src.spreadsheet_pivot' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_pivot.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_rules' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_rules.py'> is <module 'packages.model.src.spreadsheet_rules' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_rules.py'>
L904 getattr(adapter, alias) is import_module(prefix + name) → <module 'packages.model.src.spreadsheet_workbook' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_workbook.py'> is <module 'packages.model.src.spreadsheet_workbook' from '/home/runner/work/fumitsugi/fumitsugi/packages/model/src/spreadsheet_workbook.py'>
L932 [data.cells(sheet)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16] → [4, 6, 8, 10, 12, 14, ...] == [4, 6, 8, 10, 12, 14, ...]
L933 data.stats(sheet, data.table(sheet, named)) == (7, 7) → (7, 7) == (7, 7)
L934 adapter.rule_engine.violations(sheet) == [] → [] == []
期待した例外 EditViolation → B2 範囲内の整数を入力してください。
L939 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L941 (capacity["rows"], capacity["columns"], capacity["cells"], capacity["workbook_bytes"]) == (
        1000,
        100,
        5000,
        500000,
    ) → (1000, 100, 5000, 500000) == (1000, 100, 5000, 500000)
期待した例外 ValueError → 行列数を確認してください。
L950 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L952 layout["initial_sheet"] == sheet["id"] → 'sheet' == 'sheet'
L955 [data.cells(current)[i, 2]["result"]["value"] for i in range(1, 8)] == [4, 6, 8, 10, 12, 14, 16] → [4, 6, 8, 10, 12, 14, ...] == [4, 6, 8, 10, 12, 14, ...]
L956 not problems[sheet["id"]] → not {}
L957 links[(sheet["id"], 1, 2)] == {(sheet["id"], 1, 1)} → {('sheet', 1, 1)} == {('sheet', 1, 1)}
L958 adapter.workbook_engine.equivalent(calculated) → True
L962 {r[0]["value"]: r[1]["value"] for r in results["matrix"][:-1]} == wanted → {'人事': 24, '営... 20, '開発': 10} == {'営業': 16, '総... 24, '開発': 10}
L963 results["matrix"][-1][1]["value"] == 70 → 70 == 70
L967 {r["label"]: r["values"][0] for r in observed["items"]} == wanted → {'人事': 24, '営... 20, '開発': 10} == {'営業': 16, '総... 24, '開発': 10}
L972 data.stats(grid.sheet, data.table(grid.sheet, named)) == (2, 7) → (2, 7) == (2, 7)
L973 data.visible_rows(grid.sheet) == [0, 1, 5, 8, 9, 10, 11, 12, 13] → [0, 1, 5, 8, 9, 10, ...] == [0, 1, 5, 8, 9, 10, ...]
L975 visible["matrix"][-1][1]["value"] == 16 → 16 == 16
L977 [(r["label"], r["values"]) for r in shown["items"]] == [("営業", [16])] → [('営業', [16])] == [('営業', [16])]
L978 original == pristine and before["sheets"][0] == sheet → ({'format_vers...mance'}], ...} == {'format_vers...mance'}], ...}
```
