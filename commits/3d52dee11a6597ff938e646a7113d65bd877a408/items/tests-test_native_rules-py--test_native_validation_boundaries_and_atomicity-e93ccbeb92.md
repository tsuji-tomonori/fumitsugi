# 上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。

検査項目 `tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L61 "A1" in rules.warnings(g.sheet) → 'A1' in 'A1 保存不可: 範囲内の整数を入力してください。'
期待した例外 EditViolation → A1 範囲内の整数を入力してください。
L66 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
期待した例外 EditViolation → A1 範囲内の整数を入力してください。
L66 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
期待した例外 EditViolation → A1 範囲内の整数を入力してください。
L66 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
期待した例外 EditViolation → A1 範囲内の整数を入力してください。
L66 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L69 not rules.violations(g.sheet) → not []
L69 not rules.violations(g.sheet) → not []
L73 "警告" in rules.warnings(g.sheet) → '警告' in 'B1 警告: 範囲内の数値を入力してください。'
期待した例外 EditViolation → A2 指定した選択肢から入力してください。
期待した例外 EditViolation → B2 範囲内の日付を入力してください。
期待した例外 EditViolation → A3 指定した文字数の文字列を入力してください。
期待した例外 EditViolation → B3 数式の条件を満たす値へ修正してください。
期待した例外 EditViolation → A1 範囲内の整数を入力してください。
L103 g.sheet == before → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L110 g.sheet["validation_rules"][0]["id"] == identifier → 'rule88f2ddc9...450119ced584f' == 'rule88f2ddc9...450119ced584f'
L112 g.cell()["input"]["value"] == 101 → 101 == 101
期待した例外 ValueError → 規則の種類を確認してください。
期待した例外 ValueError → 解除する規則を選択してください。
L119 g.table == before → {'id': 'aaaaa...'c4'}], ...}]} == {'id': 'aaaaa...'c4'}], ...}]}
期待した例外 ValueError → 規則は種類ごとに20件以内です。
L127 limited.table == before → {'id': 'aaaaa...'c5'}], ...}]} == {'id': 'aaaaa...'c5'}], ...}]}
期待した例外 ValueError → シートの入力規則・保護等を明示解除してから削除してください。
L133 limited.table == before → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
```
