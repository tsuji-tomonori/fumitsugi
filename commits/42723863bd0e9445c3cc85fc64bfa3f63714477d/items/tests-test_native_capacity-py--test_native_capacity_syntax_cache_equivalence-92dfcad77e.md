# 構文と限定四則式の再利用は変更入力・依存・上限を隠さず、各編集の完全再計算に一致する。

検査項目 `tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L426 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L427 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L428 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 200 == (100 * 2)
L426 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L427 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L428 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 400 == (200 * 2)
L426 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L427 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L428 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 0 == (0 * 2)
L426 grid.sheet == expected → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
L427 grid.render_diagnostics[1:] == ((problems, links), {}) → (({}, {(1, 2)...)}, ...}), {}) == (({}, {(1, 2)...)}, ...}), {})
L428 grid.cell(1, 2)["result"]["value"] == int(text) * 2 → 1974 == (987 * 2)
L429 original == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L430 0 < len(grid._syntax_cache) <= limits.FORMULAS → 999 <= 1000
L431 0 < len(grid._arithmetic_cache) <= limits.FORMULAS → 999 <= 1000
L434 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L436 grid.cell()["result"]["value"] == 1974 → 1974 == 1974
L438 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L439 formulas.equivalent(grid.sheet) → True
期待した例外 FormulaLimit → 数式の構成要素が上限を超えました。
L444 grid.table == before_failure → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L446 grid.cell()["result"]["value"] == 6 → 6 == 6
L447 formulas.equivalent(grid.sheet) → True
L456 grid.table["sheets"][0]["rows"][0].get("size") != 70 → None != 70
L457 grid.table["sheets"][0]["cells"][0]["input"]["value"] != "変更" → '部署' != '変更'
L459 isinstance(grid.snapshot()[0], str) → True
L460 json.loads(grid.snapshot()[0]) == before_resize → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L464 grid.table == before_resize → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L465 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L466 0 < len(grid._pivot_tokens) <= limits.FORMULAS → 1000 <= 1000
L469 pivots.observations(grid.sheet, grid.table, grid._pivot_tokens) == pivots.observations(
            grid.sheet, grid.table
        ) → ({'p205': {'e...超えました。'}}, {}) == ({'p205': {'e...超えました。'}}, {})
L475 cached == pivots.observations(grid.sheet, grid.table) → ({'p205': {'e...てください。'}}, {}) == ({'p205': {'e...てください。'}}, {})
L476 "参照" in cached[0]["p205"]["error"] → '参照' in '集計出力のセルは数式から参照できません。移動先を選択してください。'
L478 grid.pivot_results() == pivots.observations(grid.sheet, grid.table) → ({'p205': {'h..., ...]}, ...}) == ({'p205': {'h..., ...]}, ...})
L497 calls == ["all"] → ['all'] == ['all']
L500 calls == ["all", "visible"] → ['all', 'visible'] == ['all', 'visible']
L501 all_rows != visible → {'items': [{'label': '人事', 'x': None, 'values': [251000]}, {'label': '営業', 'x': None, 'values': [250000]}, {'label': '...]}], 'series': [{'field': 'p:総計 / 合計 C 金額', 'name': '金額', 'color': '#2458b8', 'stroke': 'solid', ...}], 'warnings': []} != {'items': [{'label': '人事', 'x': None, 'values': [251000]}, {'label': '営業', 'x': None, 'values': [249980]}, {'label': '...]}], 'series': [{'field': 'p:総計 / 合
L502 all_rows == charts.compute(book, chart) → {'items': [{'...warnings': []} == {'items': [{'...warnings': []}
L503 visible == charts.compute(book, {**chart, "scope": "visible"}) → {'items': [{'...warnings': []} == {'items': [{'...warnings': []}
期待した例外 ValueError → 集計を更新してください: A2 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 ValueError → 集計を更新してください: A2 の既存セル・範囲と重なります。移動先を選択してください。
L512 fallback["legacy_tuple"][1] == [True, 1.5, None] → [True, 1.5, None] == [True, 1.5, None]
L515 list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2") → [('ref', 'B2', 1, 3)] == [('ref', 'B2', 1, 3)]
L516 list(formulas.cached_tokens("=B3", tokens)) == formulas.tokens("=B3") → [('ref', 'B3', 1, 3)] == [('ref', 'B3', 1, 3)]
L517 len(tokens) == 1 → 1 == 1
L518 list(formulas.cached_tokens("=B2", tokens)) == formulas.tokens("=B2") → [('ref', 'B2', 1, 3)] == [('ref', 'B2', 1, 3)]
L522 len(small.undo_state) == 32 → 32 == 32
L525 small.cell()["input"]["value"] == "入力3😀" → '\u5165\u529b3\U0001f600' == '\u5165\u529b3\U0001f600'
期待した例外 ValueError → 戻せる操作がありません。
L530 small.cell()["input"]["value"] == "入力35😀" → '\u5165\u529b35\U0001f600' == '\u5165\u529b35\U0001f600'
期待した例外 ValueError → やり直せる操作がありません。
L539 len(arithmetic) == 999 → 999 == 999
L541 unchanged.calculate() == full → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L542 unchanged.operations == first.operations and unchanged.depths == first.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L549 formulas.Calculator(copy.deepcopy(sheet), syntax, arithmetic).calculate() == full → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L555 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L556 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L555 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L556 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L555 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L556 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L555 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L556 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
期待した例外 FormulaLimit → 計算量の上限です。変更を確定しません。
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(2, 2): {'k...(4, 1)}, ...}) == ({(2, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(2, 2): 1, (...4, 2): 1, ...} == {(2, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(5, 1)}, ...}) == ({(1, 2): {'k...(5, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3994 == 3994 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3997 == 3997 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3997 == 3997 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3996 == 3996 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3997 == 3997 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L582 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(5, 1)}, ...}) == ({(1, 2): {'k...(5, 1)}, ...})
L583 fast.operations == independent.operations and fast.depths == independent.depths → (3995 == 3995 and {(1, 2): 1, (...4, 2): 1, ...} == {(1, 2): 1, (...4, 2): 1, ...}
L594 fast.calculate() == independent.calculate() → ({(1, 2): {'k...(4, 1)}, ...}) == ({(1, 2): {'k...(4, 1)}, ...})
L595 fast.operations == independent.operations → 3996 == 3996
L608 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L609 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L610 next(iter(limited))[0] == identifier → 'first' == 'first'
L608 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L609 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L610 next(iter(limited))[0] == identifier → 'second' == 'second'
L608 calc.calculate() == fresh.calculate() → ({(0, 1): {'k...1): {(0, 0)}}) == ({(0, 1): {'k...1): {(0, 0)}})
L609 calc.operations == fresh.operations and len(limited) == 1 → (4 == 4 and 1 == 1)
L610 next(iter(limited))[0] == identifier → 'first' == 'first'
```
