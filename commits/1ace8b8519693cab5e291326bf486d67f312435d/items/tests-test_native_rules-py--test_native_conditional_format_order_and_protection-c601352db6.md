# 値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。

検査項目 `tests/test_native_rules.py::test_native_conditional_format_order_and_protection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L154 observed[(0, 0)] == {"background": "#00ff00", "icon": "warning", "bar": 50.0} → {'background'...n': 'warning'} == {'background'..., 'bar': 50.0}
L155 observed[(2, 0)] == {"background": "#ff0000", "bar": 100.0} → {'background'... 'bar': 100.0} == {'background'... 'bar': 100.0}
L157 rules.appearance(g.sheet)[(0, 0)]["background"] == "#ff0000" → '#ff0000' == '#ff0000'
L160 rules.appearance(g.sheet) == {} → {} == {}
L161 g.cell(0, 0)["style"]["background"] == "#112233" → '#112233' == '#112233'
L164 rules.appearance(g.sheet)[(3, 0)] == {"icon": "dot"} → {'icon': 'dot'} == {'icon': 'dot'}
L168 rules.appearance(g.sheet)[(2, 0)]["foreground"] == "#334455" → '#334455' == '#334455'
L172 rules.protected_cells(g.sheet) == {(0, 1)} → {(0, 1)} == {(0, 1)}
期待した例外 ValueError → 保護セルを含む操作は実行できません。解除してから操作してください。
L176 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
期待した例外 ValueError → 保護セルを含む操作は実行できません。解除してから操作してください。
L181 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
期待した例外 ValueError → 保護セルを含む操作は実行できません。解除してから操作してください。
L187 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L190 g.cell(0, 1)["result"]["value"] == 100 → 100 == 100
L194 g.cell()["input"]["value"] == 0 and lock in g.sheet["removed_rules"] → (0 == 0 and 'rule03094478335e43d3910a92f5cb336f4d' in ['rule3870d0137e6947f98ba4fc3ccaaa7c0e', 'rule3cab785190694ebf813fa77f4cfad8db', 'rule03094478335e43d3910a92f5cb336f4d'])
```
