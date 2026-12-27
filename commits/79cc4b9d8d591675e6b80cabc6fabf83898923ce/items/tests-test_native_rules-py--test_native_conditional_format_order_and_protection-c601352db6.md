# 値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。

検査項目 `tests/test_native_rules.py::test_native_conditional_format_order_and_protection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L156 observed[(0, 0)] == {"background": "#00ff00", "icon": "warning", "bar": 50.0} → {'background'...n': 'warning'} == {'background'..., 'bar': 50.0}
L157 observed[(2, 0)] == {"background": "#ff0000", "bar": 100.0} → {'background'... 'bar': 100.0} == {'background'... 'bar': 100.0}
L159 rules.appearance(g.sheet)[(0, 0)]["background"] == "#ff0000" → '#ff0000' == '#ff0000'
L162 rules.appearance(g.sheet) == {} → {} == {}
L163 g.cell(0, 0)["style"]["background"] == "#112233" → '#112233' == '#112233'
L166 rules.appearance(g.sheet)[(3, 0)] == {"icon": "dot"} → {'icon': 'dot'} == {'icon': 'dot'}
L170 rules.appearance(g.sheet)[(2, 0)]["foreground"] == "#334455" → '#334455' == '#334455'
L174 rules.protected_cells(g.sheet) == {(0, 1)} → {(0, 1)} == {(0, 1)}
L178 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L183 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L189 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L192 g.cell(0, 1)["result"]["value"] == 100 → 100 == 100
L196 g.cell()["input"]["value"] == 0 and lock in g.sheet["removed_rules"] → (0 == 0 and 'ruleb6f8c04c5de44c0abc75b5efab64d06e' in ['ruled59d49ddc9d54f359124c8c683f630e7', 'rule97a1629ca51b495593a93453961831b6', 'ruleb6f8c04c5de44c0abc75b5efab64d06e'])
```
