# 別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。

検査項目 `tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/review_ui.py-from .workspace import content-True]`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L110 bool(errors) == invalid → True == True
L112 errors[0].startswith(f"packages/{file}:") → True
```
