# 独立モデルへの不正構造・型・選択外操作、時刻型と空欄の安定順序を検査する。

検査項目 `tests/test_spreadsheet_data_table.py::test_named_table_model_rejects_invalid_layout_and_types`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 明細テーブルを選択してください。
期待した例外 ValueError → テーブルの列を選択してください。
期待した例外 ValueError → 明細テーブルの範囲が存在しません。
期待した例外 ValueError → 見出し行と一行以上の明細を選んでください。
期待した例外 ValueError → 明細テーブル名は空白でない1〜200文字で指定してください。
期待した例外 ValueError → テーブル名またはIDが重複しています。
期待した例外 ValueError → 明細テーブル数の上限です。
期待した例外 ValueError → A1 の結合を解除してからテーブル化してください。
期待した例外 ValueError → 絞り込む列が範囲外または重複です。
期待した例外 ValueError → 絞り込む列が範囲外または重複です。
期待した例外 ValueError → 並べ替え列を1〜3個、重複せず指定してください。
期待した例外 SortInputError → 並べ替えの列・型・方向を確認してください。
期待した例外 ValueError → 行全体の並べ替えは結合・集計・グラフのある表では未対応です。
L286 comparable(value) is not None → datetime.datetime(2024, 2, 29, 8, 0) is not None
L286 comparable(value) is not None → datetime.time(8, 30) is not None
L286 comparable(value) is not None → 1 is not None
期待した例外 ValueError → 型を比較できません。
L289 not matches({"kind": "text", "value": "a"}, {"mode": "number", "lower": {"kind": "number", "value": 1}}) → not False
L293 g.sheet["rows"][4]["id"] == row_id → 'rea299a97c8a...6fb5665b018c3' == 'rea299a97c8a...6fb5665b018c3'
L294 bounds(g.sheet, table(g.sheet, identifier)) == (0, 4, 0, 4) → (0, 4, 0, 4) == (0, 4, 0, 4)
```
