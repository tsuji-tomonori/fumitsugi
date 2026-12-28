# セル数、Unicode文字、式文字/トークン/参照/計算量の直前・一致・超過を実検査する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_cells_text_and_formula_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L159 len(new_table(DOC, "行", n, 1)["sheets"][0]["rows"]) == n → 999 == 999
L159 len(new_table(DOC, "行", n, 1)["sheets"][0]["rows"]) == n → 1000 == 1000
期待した例外 ValueError → 行数は1〜1000行です。
L163 len(new_table(DOC, "列", 1, n)["sheets"][0]["columns"]) == n → 99 == 99
L163 len(new_table(DOC, "列", 1, n)["sheets"][0]["columns"]) == n → 100 == 100
期待した例外 ValueError → 列数は1〜100列です。
L167 len(formulas.tokens('="' + ("a" * (n - 3)) + '"')) == 1 → 1 == 1
L167 len(formulas.tokens('="' + ("a" * (n - 3)) + '"')) == 1 → 1 == 1
期待した例外 FormulaLimit → 数式の長さは2,000文字以内です。
L171 len(formulas.tokens("=" + "+" * n)) == n → 511 == 511
L171 len(formulas.tokens("=" + "+" * n)) == n → 512 == 512
期待した例外 FormulaLimit → 数式の構成要素が上限を超えました。
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
L191 len(formulas.Calculator(large).formulas) == count → 999 == 999
L191 len(formulas.Calculator(large).formulas) == count → 1000 == 1000
期待した例外 FormulaLimit → 式のセル数が上限を超えました。
```
