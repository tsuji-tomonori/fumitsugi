# 構文と限定四則式の再利用は変更入力・依存・上限を隠さず、各編集の完全再計算に一致する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L418 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L419 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L420 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 200 == (100 * 2)
L418 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L419 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L420 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 400 == (200 * 2)
L418 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L419 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L420 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 0 == (0 * 2)
L418 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L419 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L420 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 1974 == (987 * 2)
L421 original == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L422 0 < len(grid._syntax_cache) <= limits.FORMULAS → 239 <= 1000
L423 0 < len(grid._arithmetic_cache) <= limits.FORMULAS → 239 <= 1000
L426 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L428 grid.cell()["result"]["value"] == 1974 → 1974 == 1974
L430 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L431 formulas.equivalent(grid.sheet) → True
期待した例外 FormulaLimit → 数式の構成要素が上限を超えました。
L436 grid.table == before_failure → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L438 grid.cell()["result"]["value"] == 6 → 6 == 6
L439 formulas.equivalent(grid.sheet) → True
L448 grid.table["sheets"][0]["rows"][0].get("size") != 70 → None != 70
L449 grid.table["sheets"][0]["cells"][0]["input"]["value"] != "変更" → '部署' != '変更'
L451 isinstance(grid.snapshot()[0], str) → True
L452 json.loads(grid.snapshot()[0]) == before_resize → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L456 grid.table == before_resize → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L457 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L458 0 < len(grid._pivot_tokens) <= limits.FORMULAS → 240 <= 1000
L461 pivots.observations(grid.sheet, grid.table, grid._pivot_tokens) == pivots.observations(
            grid.sheet, grid.table
        ) → ({'p205': {'e...超えました。'}}, {}) == ({'p205': {'e...超えました。'}}, {})
L467 cached == pivots.observations(grid.sheet, grid.table) → ({'p205': {'e...てください。'}}, {}) == ({'p205': {'e...てください。'}}, {})
L468 "参照" in cached[0]["p205"]["error"] → '参照' in '集計出力のセルは数式から参照できません。移動先を選択してください。'
L470 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L489 calls == ["all"] → ['all'] == ['all']
L492 calls == ["all", "visible"] → ['all', 'visible'] == ['all', 'visible']
L493 all_rows != visible → {'items': [{'label': 'text:人事', 'x': None, 'values': [14640]}, {'label': 'text:営業', 'x': None, 'values': [14400]}, {'l...]}], 'series': [{'field': 'p:総計 / 合計 C 金額', 'name': '金額', 'color': '#2458b8', 'stroke': 'solid', ...}], 'warnings': []} != {'items': [{'label': 'text:人事', 'x': None, 'values': [14640]}, {'label': 'text:営業', 'x': None, 'values': [14380]}, {'l...]}], 'series': [{'field': 'p:総計 / 合
L494 all_rows == charts.compute(book, chart) → {'items': [{'...warnings': []} == {'items': [{'...warnings': []}
L495 visible == charts.compute(book, {**chart, "scope": "visible"}) → {'items': [{'...warnings': []} == {'items': [{'...warnings': []}
期待した例外 ValueError → 集計を更新してください: A2 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 ValueError → 集計を更新してください: A2 の既存セル・範囲と重なります。移動先を選択してください。
L504 fallback["legacy_tuple"][1] == [True, 1.5, None] → [True, 1.5, None] == [True, 1.5, None]
L507 list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2") → [('ref', 'B2', 1, 3)] == [('ref', 'B2', 1, 3)]
L508 list(formulas.cached_tokens("=B3", tokens)) == formulas.tokens("=B3") → [('ref', 'B3', 1, 3)] == [('ref', 'B3', 1, 3)]
L509 len(tokens) == 1 → 1 == 1
L510 list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2") → [('ref', 'B2', 1, 3)] == [('ref', 'B2', 1, 3)]
L514 len(small.undo_state) == 32 → 32 == 32
L517 small.cell()["input"]["value"] == "入力3😀" → '\u5165\u529b3\U0001f600' == '\u5165\u529b3\U0001f600'
期待した例外 ValueError → 戻せる操作がありません。
L522 small.cell()["input"]["value"] == "入力35😀" → '\u5165\u529b35\U0001f600' == '\u5165\u529b35\U0001f600'
期待した例外 ValueError → やり直せる操作がありません。
L531 len(arithmetic) == 239 → 239 == 239
L533 unchanged.calculate() == full → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L534 unchanged.operations == first.operations and unchanged.depths == first.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L541 formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic).calculate() == full → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L547 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L548 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L547 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L548 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L547 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L548 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L547 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L548 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(2, 2): {'k...(4, 1)}, ...}) == ({(2, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(2, 2): 1, (...4, 2): 1, ...} == {(2, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(5, 1)}, ...}) == ({(1, 2): {'k...(5, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (954 == 954 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (957 == 957 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (957 == 957 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (956 == 956 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (957 == 957 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L574 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(5, 1)}, ...}) == ({(1, 2): {'k...(5, 1)}, ...})
L575 fast.operations == independent.operations and fast.depths == independent.depths → (955 == 955 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L586 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L587 fast.operations == independent.operations → 956 == 956
L600 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L601 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L602 next(iter(limited))[0] == identifier → 'first' == 'first'
L600 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L601 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L602 next(iter(limited))[0] == identifier → 'second' == 'second'
L600 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L601 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L602 next(iter(limited))[0] == identifier → 'first' == 'first'
```
