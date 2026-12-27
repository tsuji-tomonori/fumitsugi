# 選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。

検査項目 `tests/test_native_grid.py::test_native_grid_selection_and_values`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L26 [column_label(i) for i in (0, 25, 26, 99)] == ["A", "Z", "AA", "CV"] → ['A', 'Z', 'AA', 'CV'] == ['A', 'Z', 'AA', 'CV']
L27 cell_label(9, 26) == "AA10" → 'AA10' == 'AA10'
L30 grid.selection == "A1:B2" → 'A1:B2' == 'A1:B2'
L31 grid.selected(0, 1) and not grid.selected(2, 1) → (True and not False)
L33 grid.selection == "A1:C3" → 'A1:C3' == 'A1:C3'
L35 grid.selection == "B2:C3" → 'B2:C3' == 'B2:C3'
L39 grid.cell()["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L41 grid.cell()["input"] == {"kind": "number", "value": 15} → {'kind': 'num..., 'value': 15} == {'kind': 'num..., 'value': 15}
L43 grid.cell()["input"] == {"kind": "text", "value": "日本語\n=1+2"} → {'kind': 'tex...: '日本語\n=1+2'} == {'kind': 'tex...: '日本語\n=1+2'}
L45 grid.selection == "D4" → 'D4' == 'D4'
L51 grid.cell()["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L54 grid.cell()["input"]["value"] == "😀" * 8000 → '\U0001f600\U...600\U0001f600' == '\U0001f600\U...600\U0001f600'
L56 grid.cell()["input"] == {"kind": "number", "value": 10**15} → {'kind': 'num...0000000000000} == {'kind': 'num...0000000000000}
L67 len(maximum.sheet["cells"]) == 5000 → 5000 == 5000
L70 len(maximum.sheet["cells"]) == 5000 → 5000 == 5000
```
