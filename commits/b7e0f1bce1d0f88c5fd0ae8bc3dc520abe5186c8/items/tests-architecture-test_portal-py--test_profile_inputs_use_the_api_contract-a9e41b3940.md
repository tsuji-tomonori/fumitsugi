# 氏名と表示名だけを更新入力に結び、必須・文字数はAPI定義に従う。

検査項目 `tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L159 calls.keys() == names.keys() → dict_keys(['m...'my-display']) == dict_keys(['m...'my-display'])
L161 not calls[key].keys() & {"required", "maxlength"} → not (dict_keys(['count_characters']) & {'maxlength', 'required'})
L163 isinstance(flag, ast.Constant) and flag.value is True → (True and True is True)
L164 fields[key]["model"] == "ProfileUpdate" and fields[key]["attribute"] == attribute → ('ProfileUpdate' == 'ProfileUpdate'
L165 fields[key]["required"] == (attribute in schema["required"]) → True == ('name' in ['expected', 'name', 'display_name'])
L166 fields[key]["maximum"] == schema["properties"][attribute]["maxLength"] → 200 == 200
L161 not calls[key].keys() & {"required", "maxlength"} → not (dict_keys(['count_characters']) & {'maxlength', 'required'})
L163 isinstance(flag, ast.Constant) and flag.value is True → (True and True is True)
L164 fields[key]["model"] == "ProfileUpdate" and fields[key]["attribute"] == attribute → ('ProfileUpdate' == 'ProfileUpdate'
L165 fields[key]["required"] == (attribute in schema["required"]) → True == ('display_name' in ['expected', 'name', 'display_name'])
L166 fields[key]["maximum"] == schema["properties"][attribute]["maxLength"] → 200 == 200
L167 {entry["attribute"] for entry in fields.values() if entry["model"] == "ProfileUpdate"} == set(
        names.values()
    ) → {'display_name', 'name'} == {'display_name', 'name'}
```
