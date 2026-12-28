# 時間・演算・参照・依存・式数の上限で確定停止し、計算前の結果と入力を保持する。

検査項目 `tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 FormulaLimit → 一つの参照範囲は5,000セル以内です。
L226 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
L230 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaLimit → 式のセル数が上限を超えました。
期待した例外 FormulaLimit → 依存関係の深さが上限を超えました。
L240 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L246 model.MAX_SECONDS == 5 → 5 == 5
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
L277 instance.memo → {(1, 0): {'kind': 'number', 'value': 2}}
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
L287 candidate == source and syntax == {} and values == {} → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L290 model.equivalent(recalculated) and syntax → (True and {(2000, 512, 48, 1000000000000000, '=A1'): ('ref', 'A1')})
L291 source == g.sheet → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L277 instance.memo → {(1, 0): {'kind': 'number', 'value': 2}}
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
L302 (
        g.table == original_table and g._syntax_cache == original_syntax and g._arithmetic_cache == original_values
    ) → ({'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L307 g.cell(2, 0)["result"]["value"] == 3 → 3 == 3
L277 instance.memo → {(0, 0): {'kind': 'number', 'value': 2}}
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
L322 cross.table == full → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L325 book.equivalent(restored) and restored == full → (True and {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
```
