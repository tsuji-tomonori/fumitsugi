# 出力位置の衝突や直接編集を拒否し、既存値と集計定義を保持する。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_collision_refusal_and_immutable_cells`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → A1 の既存セル・範囲と重なります。移動先を選択してください。
L108 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 ValueError → ピボットの集計結果は編集できません。
L114 g.sheet == old → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L121 result[cfg["id"]]["error"] → 'B13 の既存セル・範囲と重なります。移動先を選択してください。'
L122 g.cell(12, 1)["input"]["value"] == "残す" → '\u6b8b\u3059' == '\u6b8b\u3059'
L126 not p.observations(g.sheet)[0][cfg["id"]]["error"] → not None
期待した例外 ValueError → 参照列が削除または集計元から移動しました。
L137 p.aggregate(values, "count")["value"] == 3 → 3 == 3
L138 p.aggregate(values, "count_numbers")["value"] == 1 → 1 == 1
L139 p.aggregate(values, "sum")["kind"] == "error" → 'error' == 'error'
L140 p.aggregate(values[:3], "min")["value"] == 0 → 0 == 0
L141 p.aggregate(values[:3], "max")["value"] == 0 → 0 == 0
L142 p.aggregate(values[1:3], "average")["kind"] == "blank" → 'blank' == 'blank'
L143 p.ratio({"kind": "number", "value": 0}, {"kind": "number", "value": 0})["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
```
