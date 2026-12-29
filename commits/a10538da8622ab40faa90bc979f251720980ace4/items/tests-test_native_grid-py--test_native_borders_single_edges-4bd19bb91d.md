# 共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。

検査項目 `tests/test_native_grid.py::test_native_borders_single_edges`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L288 navy == {"line": "double", "width": 3, "color": "#223366"} → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
L294 view.line(1, 1, "top") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
L295 view.line(1, 1, "right") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L296 view.line(3, 3, "bottom") == navy → {'line': 'dou...r': '#223366'} == {'line': 'dou...r': '#223366'}
L297 view.line(0, 0, "top") is None → None is None
L298 view.stored(1, 2, "left") is None → None is None
L299 view.stored(1, 1, "right") == gray → {'line': 'dot...r': '#808080'} == {'line': 'dot...r': '#808080'}
L303 Borders(grid.sheet).line(3, 2, "top") == red → {'line': 'das...r': '#d03030'} == {'line': 'das...r': '#d03030'}
L307 erased.line(2, 2, "bottom") is None → None is None
L308 erased.stored(3, 2, "top") is None → None is None
L310 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L312 Borders(grid.sheet).line(2, 2, "bottom") is None → None is None
L314 grid.cell()["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L315 grid.cell()["style"]["background"] == "#eeffee" → '#eeffee' == '#eeffee'
期待した例外 ValueError → 罫線の位置が表の範囲外です。
L318 grid.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
```
