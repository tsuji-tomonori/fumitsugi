# レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。

検査項目 `tests/architecture/test_quality_gates.py::test_gate_results[missing]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G5']
```
