# 各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。

検査項目 `tests/architecture/test_dependencies.py::test_package_dependencies[frontend]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L89 not errors → not []
```
