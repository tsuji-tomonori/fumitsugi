# 要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。

検査項目 `tests/test_model_authorization.py::test_authorization_decisions[approver-removed]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L81 observed == case["permit"] → {'read': True...h': True, ...} == {'read': True...h': True, ...}
```
