# 文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 254 == 254
L61 definition["pattern"] == property_schema.get("pattern") → '^[^@\\s]+@[^...+\\.[^@\\s]+$' == '^[^@\\s]+@[^...+\\.[^@\\s]+$'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → None == None
L61 definition["pattern"] == property_schema.get("pattern") → None == None
L62 definition["maximum_items"] == property_schema.get("maxItems") → 50 == 50
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → None == None
L61 definition["pattern"] == property_schema.get("pattern") → None == None
L62 definition["maximum_items"] == property_schema.get("maxItems") → 64 == 64
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {False} == {False}
L60 definition["maximum"] == property_schema.get("maxLength") → None == None
L61 definition["pattern"] == property_schema.get("pattern") → None == None
L62 definition["maximum_items"] == property_schema.get("maxItems") → 1000 == 1000
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L61 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L62 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L58 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L60 definition["maximum"] == property_schema.get("maxLength") → None == None
L61 definition["pattern"] == property_schema.get("pattern") → None == None
L62 definition["maximum_items"] == property_schema.get("maxItems") → 24 == 24
L63 contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254 → 254 == 254
L94 not invalid("title", "運用手順の説明") → not False
L95 invalid("title", "　 ") → True
L96 not invalid("field-key", "example-key") → not False
L97 invalid("field-key", "Aexample-key") and invalid("field-key", "example-key!") → (True and True)
L98 not invalid("invite-email", "[非表示]") → not False
L99 invalid("invite-email", "x@[非表示]") → True
L103 definition["attribute"] == key and not definition["required"] → ('aliases' == 'aliases'
L104 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L103 definition["attribute"] == key and not definition["required"] → ('keywords' == 'keywords'
L104 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L103 definition["attribute"] == key and not definition["required"] → ('exclusions' == 'exclusions'
L104 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L106 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L106 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L106 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L106 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L106 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
```
