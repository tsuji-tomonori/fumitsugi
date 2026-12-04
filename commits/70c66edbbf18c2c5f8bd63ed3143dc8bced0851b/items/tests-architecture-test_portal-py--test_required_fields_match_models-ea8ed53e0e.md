# 文書・組織・規程の必須入力は、新規作成と更新の共通部品で必須と表示する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
L35 inputs[key] == model.model_fields[attr].is_required() → True == True
```
