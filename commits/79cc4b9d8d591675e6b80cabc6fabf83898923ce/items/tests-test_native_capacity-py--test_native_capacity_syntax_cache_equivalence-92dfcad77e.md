# 構文キャッシュは値・依存・エラーを再利用せず、各編集と元表の完全再計算に一致する。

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
L425 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L427 grid.cell()["result"]["value"] == 1974 → 1974 == 1974
L429 grid.cell()["result"]["value"] == "#DIV/0!" → '#DIV/0!' == '#DIV/0!'
L430 formulas.equivalent(grid.sheet) → True
L436 grid.table == before_failure → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L438 grid.cell()["result"]["value"] == 6 → 6 == 6
L439 formulas.equivalent(grid.sheet) → True
```
