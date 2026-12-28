# 日付等の型を比較し、範囲移動・保護変更・旧解除履歴消失の負例と依存式の入力拒否を検証する。

検査項目 `tests/test_native_rules.py::test_native_rule_scope_comparison_and_transition_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L374 rules.comparison(value("date", "20240201"), value("date", "2024-02-01"), "eq") → True
L375 rules.comparison(value("time", "12:01"), value("time", "12:00:59"), "gt") → True
L376 rules.comparison(value("datetime", "2024-02-01T12:01"), value("datetime", "2024-02-01T12:01:00"), "ge") → True
L377 rules.comparison(value("number", 1), value("number", 2), "ne") → True
L378 rules.comparison(value("number", 1), value("number", 2), "lt") → True
L379 rules.comparison(value("number", 1), value("number", 1), "le") → True
L380 not rules.comparison(value("number", 1), value("text", "1"), "eq") → not False
L381 not rules.comparison(value("boolean", False), value("boolean", True), "lt") → not False
L382 rules.comparison(value("boolean", True), value("boolean", True), "eq") → True
L387 rules.appearance(g.sheet)[(0, 0)]["bar"] == 0 → 0 == 0
期待した例外 ValueError → 保護範囲を変更するには先に明示解除してください。
期待した例外 ValueError → 行列操作で規則の対象が変わります。規則を編集してから操作してください。
期待した例外 ValueError → 規則の種類を変更するには解除して作成してください。
期待した例外 ValueError → 規則を解除する操作で明示してから変更してください。
期待した例外 EditViolation → B1 数式の条件を満たす値へ修正してください。
L418 g.cell()["input"]["value"] == 1 → 1 == 1
```
