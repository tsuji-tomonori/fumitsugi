# 最終判定で同じ版の受入と網羅率を照合し、部分実行・別版・未達を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5206\u5c90\u4e0d\u8db3]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValueError → coverage.json backend branch: 84/100
```
