# 全方向の辺・色見本・連続描画・承認版の検査を登録し、保存辺の一意性と取消を独立に照合する。

検査項目 `tests/test_native_grid.py::test_native_border190_complete_edge_acceptance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L323 flows.count(f"[border190-{marker}]") == 1 → 1 == 1
L324 "Input.dispatchTouchEvent" in BORDER_SCRIPT.read_text() → 'Input.dispatchTouchEvent' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L334 stroke_side(rect, (3, 1), (0, 20)) == "left" → 'left' == 'left'
L335 stroke_side(rect, (3, 1), (20, 0)) == "top" → 'top' == 'top'
L336 stroke_side(rect, (97, 39), (0, -20)) == "right" → 'right' == 'right'
L337 stroke_side(rect, (97, 39), (-20, 0)) == "bottom" → 'bottom' == 'bottom'
L338 stroke_side(rect, (3, 1), (0, 0)) == "top" → 'top' == 'top'
L339 stroke_side(rect, (3, 1), (4, 4)) == "top" → 'top' == 'top'
L340 stroke_side(rect, (50, 20), (10, 0)) is None → None is None
L341 stroke_side(rect, (50, 1), (1, 10)) is None → None is None
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L351 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L353 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L351 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L353 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L351 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L353 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L351 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L353 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L350 Borders(grid.sheet).line(r, c, edge) == custom → {'line': 'das...r': '#13579b'} == {'line': 'das...r': '#13579b'}
L351 Borders(grid.sheet).line(0, 0, "top") is None → None is None
L353 grid.table == original → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L356 all(Borders(grid.sheet).line(r, c, edge) is None for r, c, edge in selected_edges(grid.bounds, "none")) → True
```
