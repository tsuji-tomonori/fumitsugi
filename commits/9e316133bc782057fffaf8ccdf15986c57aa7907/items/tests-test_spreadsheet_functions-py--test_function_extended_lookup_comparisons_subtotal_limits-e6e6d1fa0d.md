# 照合方式、行列形状、ワイルドカード、型・小計・計算時点を追加検査する。

検査項目 `tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L223 data == expectation(expected) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L223 data == expectation(expected) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L223 data == expectation(expected) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L223 data == expectation(expected) → {'kind': 'num... 'value': 700} == {'kind': 'num... 'value': 700}
L223 data == expectation(expected) → {'kind': 'num... 'value': 700} == {'kind': 'num... 'value': 700}
L223 data == expectation(expected) → {'kind': 'number', 'value': 9} == {'kind': 'number', 'value': 9}
L223 data == expectation(expected) → {'kind': 'err...alue': '#N/A'} == {'kind': 'err...alue': '#N/A'}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'err...alue': '#N/A'} == {'kind': 'err...alue': '#N/A'}
L223 data == expectation(expected) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L223 data == expectation(expected) → {'kind': 'err...alue': '#N/A'} == {'kind': 'err...alue': '#N/A'}
L223 data == expectation(expected) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L223 data == expectation(expected) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L223 data == expectation(expected) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L223 data == expectation(expected) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L223 data == expectation(expected) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L223 data == expectation(expected) → {'kind': 'number', 'value': 6} == {'kind': 'number', 'value': 6}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L223 data == expectation(expected) → {'kind': 'num...6666666666666} == {'kind': 'num...6666666666666}
L223 data == expectation(expected) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L221 abs(data["value"] - expected) < 1e-12 → 0.0 < 1e-12
L223 data == expectation(expected) → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'tex...: '-¥1,234.5'} == {'kind': 'tex...: '-¥1,234.5'}
L223 data == expectation(expected) → {'kind': 'tex...lue': '00:00'} == {'kind': 'tex...lue': '00:00'}
L223 data == expectation(expected) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L223 data == expectation(expected) → {'kind': 'tex...value': 'a b'} == {'kind': 'tex...value': 'a b'}
L231 calculate(sheet, '=TEXT(A1,"yyyy-mm-dd")')[0]["value"] == "2024-02-29" → '2024-02-29' == '2024-02-29'
L232 calculate(sheet, "=MATCH(DATE(2024,2,29),A1,0)")[0]["value"] == 1 → 1 == 1
L237 calculate(sheet, "=COUNTIF(B1:D1,C1)")[0] == {"kind": "number", "value": 2} → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L249 calculate(target, "=SUBTOTAL(9,E2:E5)")[0]["value"] == 4200 → 4200 == 4200
L251 calculate(target, "=TODAY()")[0]["value"] == "2026-12-24" → '2026-12-24' == '2026-12-24'
L253 calculate(target, "=NOW()")[0]["value"] == "#VALUE!" → '#VALUE!' == '#VALUE!'
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
```
