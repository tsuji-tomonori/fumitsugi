# 読者操作は公開版・時刻・原本を変更せず、型付き条件と定義異常を拒む。

検査項目 `tests/test_spreadsheet_data_table.py::test_reader_named_view_is_temporary_and_typed`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L209 reader.cell(5, 3)["result"]["value"] == 6500 → 6500 == 6500
L210 reader.cell(5, 4)["result"]["value"] == 3000 → 3000 == 3000
L211 reader.sheet["calculation_at"] == saved["sheets"][0]["calculation_at"] → '2026-12-29T01:08:17Z' == '2026-12-29T01:08:17Z'
L212 saved == g.table → {'id': 'ddddd...'c6'}], ...}]} == {'id': 'ddddd...'c6'}], ...}]}
期待した例外 ValueError → 絞り込み条件の型を確認してください。
期待した例外 ValueError → 選択値が重複しています。
期待した例外 ValueError → 部分一致の文字列を入力してください。
期待した例外 ValueError → 範囲の下限または上限を指定してください。
期待した例外 ValueError → 絞り込み範囲と値の型を一致させてください。
期待した例外 ValueError → 絞り込み条件の型を確認してください。
期待した例外 ColumnHeaderError → A1 の列名が空欄・数式または重複です。
```
