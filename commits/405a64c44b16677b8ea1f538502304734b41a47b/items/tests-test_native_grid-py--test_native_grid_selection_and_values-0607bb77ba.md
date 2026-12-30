# 選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。

検査項目 `tests/test_native_grid.py::test_native_grid_selection_and_values`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L27 [column_label(i) for i in (0, 25, 26, 99)] == ["A", "Z", "AA", "CV"] → ['A', 'Z', 'AA', 'CV'] == ['A', 'Z', 'AA', 'CV']
L28 cell_label(9, 26) == "AA10" → 'AA10' == 'AA10'
L31 grid.selection == "A1:B2" → 'A1:B2' == 'A1:B2'
L32 grid.selected(0, 1) and not grid.selected(2, 1) → (True and not False)
L34 grid.selection == "A1:C3" → 'A1:C3' == 'A1:C3'
L36 grid.selection == "B2:C3" → 'B2:C3' == 'B2:C3'
L40 grid.cell()["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L42 grid.cell()["input"] == {"kind": "number", "value": 15} → {'kind': 'num..., 'value': 15} == {'kind': 'num..., 'value': 15}
L44 grid.cell()["input"] == {"kind": "text", "value": "日本語\n=1+2"} → {'kind': 'tex...: '日本語\n=1+2'} == {'kind': 'tex...: '日本語\n=1+2'}
L46 grid.selection == "D4" → 'D4' == 'D4'
期待した例外 InputValueError → 数値として入力できません。文字列を選んでください。
期待した例外 InputValueError → セルの入力は8,000文字以内です。
L52 grid.cell()["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
期待した例外 InputValueError → 数値として入力できません。文字列を選んでください。
L55 grid.cell()["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L57 grid.cell()["input"] == {"kind": "number", "value": 10**15} → {'kind': 'num...0000000000000} == {'kind': 'num...0000000000000}
期待した例外 ValueError → 保存できるセルの上限です。
L68 len(maximum.sheet["cells"]) == 5000 → 5000 == 5000
L71 len(maximum.sheet["cells"]) == 5000 → 5000 == 5000
```
