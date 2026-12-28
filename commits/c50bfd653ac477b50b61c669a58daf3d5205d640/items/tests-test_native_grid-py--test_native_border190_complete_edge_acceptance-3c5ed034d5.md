# 全方向の辺・色見本・連続描画・承認版の検査を登録し、保存辺の一意性と取消を独立に照合する。

検査項目 `tests/test_native_grid.py::test_native_border190_complete_edge_acceptance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L340 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L341 "Input.dispatchTouchEvent" in BORDER_SCRIPT.read_text() → 'Input.dispatchTouchEvent' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L351 stroke_side(rect, (3, 1), (0, 20)) == "left" → 'left' == 'left'
L352 stroke_side(rect, (3, 1), (20, 0)) == "top" → 'top' == 'top'
L353 stroke_side(rect, (97, 39), (0, -20)) == "right" → 'right' == 'right'
L354 stroke_side(rect, (97, 39), (-20, 0)) == "bottom" → 'bottom' == 'bottom'
L355 stroke_side(rect, (3, 1), (0, 0)) == "top" → 'top' == 'top'
L356 stroke_side(rect, (3, 1), (4, 4)) == "top" → 'top' == 'top'
L357 stroke_side(rect, (50, 20), (10, 0)) is None → None is None
L358 stroke_side(rect, (50, 1), (1, 10)) is None → None is None
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L368 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L370 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L368 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L370 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L368 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L370 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L368 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L370 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L367 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L368 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L370 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L373 all(Borders(grid.sheet).line(r, c, edge) is None for r, c, edge in selected_edges(grid.bounds, "none")) → True
```
