# 追記時の列式・書式、列名/結合/型/範囲の拒否と履歴を検証する。

検査項目 `tests/test_spreadsheet_data_table.py::test_named_table_append_and_atomic_guards`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L121 stats(g.sheet, table(g.sheet, identifier)) == (4, 4) → (4, 4) == (4, 4)
L122 g.cell(4, 4)["formula"] == "=D5*1" → '=D5*1' == '=D5*1'
L123 g.cell(4, 4)["result"]["value"] == 0 → 0 == 0
L124 g.cell(4, 4)["style"]["bold"] → True
L125 g.cell(4, 4)["style"]["number_format"] == "currency:JPY:0" → 'currency:JPY:0' == 'currency:JPY:0'
L126 g.cell(4, 3)["input"]["kind"] == "blank" if g.cell(4, 3) else True → True
L129 g.cell(4, 4)["result"]["value"] == 4000 → 4000 == 4000
L130 g.cell(6, 3)["result"]["value"] == 6500  # 既存A1範囲は自動で拡張しない。 → 6500 == 6500
L133 g.sheet == old → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ColumnHeaderError → B1 の列名が空欄・数式または重複です。
L138 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ColumnHeaderError → B1 の列名が空欄・数式または重複です。
L141 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ValueError → 列名とテーブル列を表示してから操作してください。
L144 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ValueError → 明細テーブル内を結合できません。
L149 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ValueError → 行全体を保持するため、別の明細テーブルと行が重複できません。
L152 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 SortInputError → A2 の型が並べ替え指定と異なります。
L155 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ValueError → 数式とフィルターの循環を防ぐため、値を直接入力した列で絞り込んでください。
L158 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
期待した例外 ValueError → 下限を上限以下にしてください。
L170 g.sheet == stable → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
L172 stats(g.sheet, table(g.sheet, identifier)) == (2, 3) → (2, 3) == (2, 3)
期待した例外 ValueError → 絞り込み・結合・未対応の参照を解除してから追記してください。
期待した例外 ValueError → 数式とフィルターの循環を防ぐため、値を直接入力した列で絞り込んでください。
L179 g.sheet == before → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
L181 stats(g.sheet, table(g.sheet, identifier)) == (0, 3) → (0, 3) == (0, 3)
L182 g.cell(5, 4)["result"]["value"] == 0 → 0 == 0
L184 stats(g.sheet, table(g.sheet, identifier)) == (3, 3) → (3, 3) == (3, 3)
L186 stats(g.sheet, table(g.sheet, identifier)) == (2, 3) → (2, 3) == (2, 3)
期待した例外 ValueError → 並べ替えまたは移動により参照範囲が分割されます。範囲全体を操作してください。
L193 g.sheet == before → {'id': 'sheet...: 'c6'}], ...} == {'id': 'sheet...: 'c6'}], ...}
```
