# 開発規則の検査先と実行を確認し、規則番号や理由のない抑止、合格扱いの未実行を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_rule_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 規則と理由のない抑止: 1
期待した例外 ValueError → 規則と理由のない抑止: 1
期待した例外 ValueError → 規則と理由のない抑止: 1
L2963 len(list(rules(results))) == len(RULES) → 12 == 12
期待した例外 ValueError → 開発規則が未実行または未達: DEV-001
期待した例外 ValueError → 規則の参照不正: DEV-001
```
