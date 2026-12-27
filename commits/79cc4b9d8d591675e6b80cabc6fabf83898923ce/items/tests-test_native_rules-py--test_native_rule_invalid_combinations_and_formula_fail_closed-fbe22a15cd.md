# 型の排他・境界、無効式と時刻依存、範囲・ID・結合の欠陥を明示拒否する。

検査項目 `tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L297 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
L338 rules.warnings(g.sheet) → 'A1 保存不可: 数式の条件を満たす値へ修正してください。'
```
