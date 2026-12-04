# 異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。

検査項目 `tests/architecture/test_quality_gates.py::test_evidence_identity[repository]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValueError → 版・実行元・内容の不一致: scale
```
