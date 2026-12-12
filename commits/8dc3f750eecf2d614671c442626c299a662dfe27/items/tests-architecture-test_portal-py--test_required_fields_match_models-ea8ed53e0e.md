# 文書・組織・規程の必須入力は、新規作成と更新の共通部品で必須と表示する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
L44 inputs[key] == model.model_fields[attr].is_required() → True == True
```
