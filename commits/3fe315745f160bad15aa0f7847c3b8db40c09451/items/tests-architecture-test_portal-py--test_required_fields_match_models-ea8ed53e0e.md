# 文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 254 == 254
L59 definition["pattern"] == property_schema.get("pattern") → '^[^@\\s]+@[^...+\\.[^@\\s]+$' == '^[^@\\s]+@[^...+\\.[^@\\s]+$'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → None == None
L59 definition["pattern"] == property_schema.get("pattern") → None == None
L60 definition["maximum_items"] == property_schema.get("maxItems") → 50 == 50
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → None == None
L59 definition["pattern"] == property_schema.get("pattern") → None == None
L60 definition["maximum_items"] == property_schema.get("maxItems") → 64 == 64
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {False} == {False}
L58 definition["maximum"] == property_schema.get("maxLength") → None == None
L59 definition["pattern"] == property_schema.get("pattern") → None == None
L60 definition["maximum_items"] == property_schema.get("maxItems") → 1000 == 1000
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L59 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L60 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L56 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L58 definition["maximum"] == property_schema.get("maxLength") → None == None
L59 definition["pattern"] == property_schema.get("pattern") → None == None
L60 definition["maximum_items"] == property_schema.get("maxItems") → 24 == 24
L61 contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254 → 254 == 254
L92 not invalid("title", "運用手順の説明") → not False
L93 invalid("title", "　 ") → True
L94 not invalid("field-key", "example-key") → not False
L95 invalid("field-key", "Aexample-key") and invalid("field-key", "example-key!") → (True and True)
L96 not invalid("invite-email", "[非表示]") → not False
L97 invalid("invite-email", "x@[非表示]") → True
L101 definition["attribute"] == key and not definition["required"] → ('aliases' == 'aliases'
L102 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L101 definition["attribute"] == key and not definition["required"] → ('keywords' == 'keywords'
L102 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L101 definition["attribute"] == key and not definition["required"] → ('exclusions' == 'exclusions'
L102 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L104 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L104 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L104 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L104 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L104 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
```
