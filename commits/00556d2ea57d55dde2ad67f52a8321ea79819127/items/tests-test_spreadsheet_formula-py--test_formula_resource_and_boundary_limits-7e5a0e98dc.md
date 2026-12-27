# 時間を測るのでなく演算・参照・依存・式数を実際の上限で確定停止する。

検査項目 `tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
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
```
