# 数値の連続変更と取り消しで、式・参照先・集計・グラフが全件計算に一致し、保護と計算上限を守る。

検査項目 `tests/test_native_capacity.py::test_native_capacity_incremental_edits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L656 grid.indexed_cells()[(79, 2)]["result"]["value"] == 160 → 160 == 160
L659 grid._numeric is not None → <packages.frontend.src.web_app.native_formula.NumericDependencies object at 0x7f4deb1289d0> is not None
L660 grid._numeric.cost == 4 * 79 → 316 == (4 * 79)
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
L664 grid.table == untouched → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
L671 grid.table == untouched and grid._numeric.calc.value_cache == cache → ({'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L677 grid.cell(1, 2)["result"]["value"] == 76 → 76 == 76
L678 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L680 grid.table == untouched → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L682 grid.cell(1, 2)["result"]["value"] == 76 → 76 == 76
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L689 grid.sheet == expected and grid.render_diagnostics[1] == (errors, links) → ({'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L690 grid.pivot_results() == pivots.observations(expected, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L693 charts.observation(active, chart, preview=preview) == charts.observation(active, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L694 charts.observation(book, chart, preview=preview) == charts.observation(book, chart) → {'items': [{'...), ...]}, ...} == {'items': [{'...), ...]}, ...}
L695 old != grid.table → {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}, {'id': 'c2'}, {'id': 'c3'}, {'id': 'c4'}, {'id': 'c5'}, {'id': 'c6'}, ...], ...}]} != {'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/performance', 'name': '性能検証表', 'sheets': [{'id': 'sheet', 'name': '性能表', 'row...6'}, ...], 'columns': [{'id': 'c1'}
L703 grid.table == prior → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L706 grid.cell(1, 2)["result"]["value"] == 240 and grid.sheet["rows"][1]["size"] == 71 → (240 == 240 and 71 == 71)
L724 (grid._numeric is None) == (change == "reference") → (<packages.frontend.src.web_app.native_formula.NumericDependencies object at 0x7f4de4c17ce0> is None) == ('axis' == 'reference'
L726 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h...['r2']}, ...}) == ({'p205': {'h...['r2']}, ...})
L727 grid.sheet == formulas.recalculate(grid.sheet)[0] → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L724 (grid._numeric is None) == (change == "reference") → (<packages.frontend.src.web_app.native_formula.NumericDependencies object at 0x7f4de4c17ce0> is None) == ('ratio' == 'reference'
L726 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L727 grid.sheet == formulas.recalculate(grid.sheet)[0] → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L724 (grid._numeric is None) == (change == "reference") → (None is None) == ('reference' == 'reference'
L726 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L727 grid.sheet == formulas.recalculate(grid.sheet)[0] → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L724 (grid._numeric is None) == (change == "reference") → (<packages.frontend.src.web_app.native_formula.NumericDependencies object at 0x7f4de49936b0> is None) == ('division' == 'reference'
L726 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L727 grid.sheet == formulas.recalculate(grid.sheet)[0] → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L729 grid.cell(1, 2)["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L724 (grid._numeric is None) == (change == "reference") → (<packages.frontend.src.web_app.native_formula.NumericDependencies object at 0x7f4de4992990> is None) == ('overflow' == 'reference'
L726 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L727 grid.sheet == formulas.recalculate(grid.sheet)[0] → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L731 grid.pivot_results()[0]["p205"]["matrix"][-1][1]["value"] == "#NUM!" → '#NUM!' == '#NUM!'
L737 grid.cell()["input"]["value"] == 7 and "formula" not in grid.cell() → (7 == 7 and 'formula' not in {'row': 'r2', 'column': 'c3', 'input': {'kind': 'number', 'value': 7}})
期待した例外 ValueError → ピボットの集計結果は編集できません。
```
