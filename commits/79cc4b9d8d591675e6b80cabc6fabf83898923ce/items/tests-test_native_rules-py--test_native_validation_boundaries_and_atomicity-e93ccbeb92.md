# 上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。

検査項目 `tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L63 "A1" in rules.warnings(g.sheet) → 'A1' in 'A1 保存不可: 範囲内の整数を入力してください。'
L68 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L68 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L68 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L68 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L71 not rules.violations(g.sheet) → not []
L71 not rules.violations(g.sheet) → not []
L75 "警告" in rules.warnings(g.sheet) → '警告' in 'B1 警告: 範囲内の数値を入力してください。'
L105 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L112 g.sheet["validation_rules"][0]["id"] == identifier → 'rule29a05e4f...2e81f77212ba8' == 'rule29a05e4f...2e81f77212ba8'
L114 g.cell()["input"]["value"] == 101 → 101 == 101
L121 g.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
L129 limited.table == before → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
L135 limited.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
```
