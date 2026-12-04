# パッケージの行または分岐が基準未満なら、他のパッケージの成績で相殺されない。

検査項目 `tests/architecture/test_http_evidence.py::test_package_coverage_gate[covered_branches]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L56 any("100.00％" in row for row in coverage_report()) → True
期待した例外 ValueError → backend branch: 1/100 が 85％を下回っています。
```
