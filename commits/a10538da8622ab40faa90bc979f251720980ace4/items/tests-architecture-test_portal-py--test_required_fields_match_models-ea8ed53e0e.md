# 文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

検査項目 `tests/architecture/test_portal.py::test_required_fields_match_models`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 254 == 254
L65 definition["pattern"] == property_schema.get("pattern") → '^[^@\\s]+@[^...+\\.[^@\\s]+$' == '^[^@\\s]+@[^...+\\.[^@\\s]+$'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → None == None
L65 definition["pattern"] == property_schema.get("pattern") → None == None
L66 definition["maximum_items"] == property_schema.get("maxItems") → 50 == 50
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → None == None
L65 definition["pattern"] == property_schema.get("pattern") → None == None
L66 definition["maximum_items"] == property_schema.get("maxItems") → 64 == 64
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {False} == {False}
L64 definition["maximum"] == property_schema.get("maxLength") → None == None
L65 definition["pattern"] == property_schema.get("pattern") → None == None
L66 definition["maximum_items"] == property_schema.get("maxItems") → 1000 == 1000
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → 200 == 200
L65 definition["pattern"] == property_schema.get("pattern") → '\\S' == '\\S'
L66 definition["maximum_items"] == property_schema.get("maxItems") → None == None
L62 inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]} → {True} == {True}
L64 definition["maximum"] == property_schema.get("maxLength") → None == None
L65 definition["pattern"] == property_schema.get("pattern") → None == None
L66 definition["maximum_items"] == property_schema.get("maxItems") → 24 == 24
L67 contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254 → 254 == 254
L15 path.is_relative_to(FRONT.resolve()) and path.is_file() → (True and True)
L100 not invalid("title", "運用手順の説明") → not False
L101 invalid("title", "　 ") → True
L102 not invalid("field-key", "example-key") → not False
L103 invalid("field-key", "Aexample-key") and invalid("field-key", "example-key!") → (True and True)
L104 not invalid("invite-email", "[非表示]") → not False
L105 invalid("invite-email", "x@[非表示]") → True
L109 definition["attribute"] == key and not definition["required"] → ('aliases' == 'aliases'
L110 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L109 definition["attribute"] == key and not definition["required"] → ('keywords' == 'keywords'
L110 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L109 definition["attribute"] == key and not definition["required"] → ('exclusions' == 'exclusions'
L110 definition["maximum_items"] == dictionary[key]["maxItems"] → 32 == 32
L112 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L112 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L112 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L112 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
L112 contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"] → 200 == 200
```
