# 要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。

検査項目 `tests/test_model_authorization.py::test_authorization_decisions[approver-revoked]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L79 observed == case["permit"] → {'read': True...h': True, ...} == {'read': True...h': True, ...}
```
