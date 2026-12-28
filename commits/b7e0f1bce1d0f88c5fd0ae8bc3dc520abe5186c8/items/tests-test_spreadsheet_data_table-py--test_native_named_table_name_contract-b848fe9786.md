# 明細名の実Grid境界とバックエンド保存契約をCPythonで照合する。

検査項目 `tests/test_spreadsheet_data_table.py::test_native_named_table_name_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L301 NAME_MAX_CHARACTERS == 200 → 200 == 200
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
L314 g.table == before → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
L314 g.table == before → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
L314 g.table == before → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
L314 g.table == before → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
L321 table(g.sheet, identifier)["name"] == valid → '\u8868' == '\u8868'
L321 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L321 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L337 table(g.sheet, identifier)["name"] == valid → '\u8868' == '\u8868'
L339 stored.data_tables[0].name == valid → '\u8868' == '\u8868'
期待した例外 ValidationError → 1 validation error for Sheet
L344 table(g.sheet, identifier)["name"] == valid → '\u8868' == '\u8868'
L337 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L339 stored.data_tables[0].name == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValidationError → 1 validation error for Sheet
L344 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L337 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L339 stored.data_tables[0].name == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 ValidationError → 1 validation error for Sheet
L344 table(g.sheet, identifier)["name"] == valid → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
```
