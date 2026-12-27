# 丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。

検査項目 `tests/test_native_grid.py::test_native_format_preserves_typed_values`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L727 display(grid.cell()) == "12.5%" → '12.5%' == '12.5%'
L728 raw_text(grid.cell()) == "0.125" and grid.cell()["input"]["value"] * 8 == 1 → ('0.125' == '0.125'
L738 display(grid.cell()) == "(¥1,234.5)" → '(\xa51,234.5)' == '(\xa51,234.5)'
L744 display(grid.cell()) == "2024-02-29" → '2024-02-29' == '2024-02-29'
L748 display(grid.cell()) == "—" → '\u2014' == '\u2014'
L750 display(grid.cell()) == "" → '' == ''
期待した例外 InputValueError → day 29 must be in range 1..28 for month 2 in year 2023
期待した例外 InputValueError → 時刻はHH:MM[:SS]で入力してください。
L757 "font" in grid.mixed_format() and "number_format" in grid.mixed_format() → ('font' in ['font', 'font_size', 'bold', 'number_format', 'negative', 'zero'] and 'number_format' in ['font', 'font_size', 'bold', 'number_format', 'negative', 'zero'])
L760 [c["input"] for c in grid.sheet["cells"]] == before → [{'kind': 'nu...'23:59'}, ...] == [{'kind': 'nu...'23:59'}, ...]
L761 display(grid.cell(0, 0)) == "12.5%" and display(grid.cell(0, 1)) == "001" → ('12.5%' == '12.5%'
L762 "writing-mode:vertical-rl" in css_style(grid.cell()["style"]) → 'writing-mode:vertical-rl' in 'background-color:#e6edf6;font-style:italic;white-space:pre-wrap;writing-mode:vertical-rl;text-orientation:upright'
L767 grid.cell()["input"]["value"] == "001" and display(grid.cell()) == "001" → ('001' == '001'
L769 grid.cell()["style"] is None → None is None
L771 grid.cell()["style"]["number_format"] == "percent:1" → 'percent:1' == 'percent:1'
L775 grid.cell(0, 0)["style"]["background"] != grid.cell(1, 0)["style"]["background"] → '#e6edf6' != '#ffffff'
L777 grid.cell(1, 0)["style"]["bold"] → True
期待した例外 ValueError → 書式の値を確認してください。
L781 grid.sheet == snapshot → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L717 "italic" not in Style().model_dump() → 'italic' not in {'number_format': None, 'alignment': None, 'background': None, 'foreground': None, ...}
```
