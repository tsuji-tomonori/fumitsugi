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
L53 definition["maximum"] == property_schema.get("maxLength") → 254 == 254
L54 definition["pattern"] == property_schema.get("pattern") → '^[^@\\s]+@[^...+\\.[^@\\s]+$' == '^[^@\\s]+@[^...+\\.[^@\\s]+$'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → None == None
L54 definition["pattern"] == property_schema.get("pattern") → None == None
L55 definition["maximum_items"] == property_schema.get("maxItems") → 50 == 50
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → None == None
L54 definition["pattern"] == property_schema.get("pattern") → None == None
L55 definition["maximum_items"] == property_schema.get("maxItems") → 64 == 64
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → False == False
L53 definition["maximum"] == property_schema.get("maxLength") → None == None
L54 definition["pattern"] == property_schema.get("pattern") → None == None
L55 definition["maximum_items"] == property_schema.get("maxItems") → 1000 == 1000
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L54 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L55 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L51 inputs[key] == model.model_fields[attr].is_required() == definition["required"] → True == True
L53 definition["maximum"] == property_schema.get("maxLength") → None == None
L54 definition["pattern"] == property_schema.get("pattern") → None == None
L55 definition["maximum_items"] == property_schema.get("maxItems") → 24 == 24
L56 contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254 → 254 == 254
L87 not invalid("title", "運用手順の説明") → not False
L88 invalid("title", "　 ") → True
L89 not invalid("field-key", "example-key") → not False
L90 invalid("field-key", "Aexample-key") and invalid("field-key", "example-key!") → (True and True)
L91 not invalid("invite-email", "[非表示]") → not False
L92 invalid("invite-email", "x@[非表示]") → True
L96 definition["attribute"] == key and not definition["required"] → ('aliases' == 'aliases'
L97 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L96 definition["attribute"] == key and not definition["required"] → ('keywords' == 'keywords'
L97 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L96 definition["attribute"] == key and not definition["required"] → ('exclusions' == 'exclusions'
L97 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L99 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L99 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L99 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L99 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L99 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
```
