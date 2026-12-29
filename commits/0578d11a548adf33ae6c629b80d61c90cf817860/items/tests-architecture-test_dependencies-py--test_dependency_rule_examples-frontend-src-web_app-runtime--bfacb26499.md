# 別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。

検査項目 `tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/runtime/organization_inputs.py-from pages.workspace import save_group-True]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L317 bool(errors) == invalid → True == True
L319 errors[0].startswith(f"packages/{file}:") → True
```
