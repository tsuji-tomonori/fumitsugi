# 循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。

検査項目 `tests/test_spreadsheet_formula.py::test_formula_dependencies_and_reference_operations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L144 g.cell()["result"]["value"] == 10 → 10 == 10
L146 g.cell(2, 1)["formula"] == "=A3*$D$1" → '=A3*$D$1' == '=A3*$D$1'
L147 g.cell(2, 1)["result"]["value"] == 14 → 14 == 14
L150 g.cell(1, 1)["result"]["value"] == 15 and g.cell(2, 1)["result"]["value"] == 21 → (15 == 15 and 21 == 21)
L151 copied_formula("=$A1+A$1+$A$1+A1", (0, 0), (1, 2), g.sheet) == "=$A2+C$1+$A$1+C2" → '=$A2+C$1+$A$1+C2' == '=$A2+C$1+$A$1+C2'
L152 copied_formula("=A1:B2", (2, 2), (0, 0), g.sheet) == "=#REF!" → '=#REF!' == '=#REF!'
L157 g.cell()["formula"] == "=A4*$D$1" → '=A4*$D$1' == '=A4*$D$1'
L160 g.cell()["input"]["value"] == 15 and not g.cell().get("formula") → (15 == 15 and not None)
L165 g.cell(1, 1)["formula"] == "=C2*$D$1" and g.cell(1, 1)["result"]["value"] == 15 → ('=C2*$D$1' == '=C2*$D$1'
期待した例外 ValueError → 範囲参照の一部だけを切り取れません。範囲全体を選択してください。
L171 g.cell(2, 1)["formula"] == "=C3*$D$2" → '=C3*$D$2' == '=C3*$D$2'
L172 g.cell(2, 1)["result"]["value"] == 15 → 15 == 15
L173 structural_formula("=X100", old, g.sheet) == "=#REF!" → '=#REF!' == '=#REF!'
L176 "#REF!" in g.cell(2, 1)["formula"] and g.cell(2, 1)["result"]["value"] == "#REF!" → ('#REF!' in '=C3*#REF!' and '#REF!' == '#REF!'
L178 g.cell(2, 1)["result"]["value"] == 15 → 15 == 15
L184 details[(5, 0)] == "A6 → B6 → A6" → 'A6 \u2192 B6 \u2192 A6' == 'A6 \u2192 B6 \u2192 A6'
L185 details[(5, 1)] == "A6 → B6 → A6" → 'A6 \u2192 B6 \u2192 A6' == 'A6 \u2192 B6 \u2192 A6'
L186 dependencies[(5, 0)] == {(5, 1)} → {(5, 1)} == {(5, 1)}
L187 g.cell(5, 0)["result"]["value"] == "#CYCLE!" → '#CYCLE!' == '#CYCLE!'
L188 g.cell(2, 1)["result"]["value"] == 15 → 15 == 15
L190 g.cell(5, 0)["result"]["value"] == 11 → 11 == 11
L193 g.cell(5, 0)["result"]["kind"] == "blank" → 'blank' == 'blank'
L194 g.find_range("C3", "formulas", True) → [(2, 1, '=C3*$D$2')]
L197 g.cell(2, 1)["formula"] == "=C4*$D$2" → '=C4*$D$2' == '=C4*$D$2'
L203 not equivalent(invalid) → not False
期待した例外 ValueError → 旧数式・集計・グラフの参照を保持するため、現在は変更しません。
L211 legacy.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
```
