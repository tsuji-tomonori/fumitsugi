# 文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 254 == 254
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → 200 == 200
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L52 definition["maximum"] == model.model_json_schema()["properties"][attr].get("maxLength") → None == None
L53 contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254 → 254 == 254
```
