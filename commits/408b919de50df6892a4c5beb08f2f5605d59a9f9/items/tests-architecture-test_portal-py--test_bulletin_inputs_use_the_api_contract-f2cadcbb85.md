# 周知の対象と内容だけを入力欄に結び付け、必須・文字数はAPI定義に従う。

検査項目 `tests/architecture/test_portal.py::test_bulletin_inputs_use_the_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L136 inputs.keys() == bindings.keys() → dict_keys(['a...letin-title']) == dict_keys(['a...letin-title'])
L138 inputs[key][0] == component and not inputs[key][1] & {"required", "maxlength"} → ('choices' == 'choices'
L139 fields[key]["model"] == "Bulletin" and fields[key]["attribute"] == attribute → ('Bulletin' == 'Bulletin'
L140 fields[key]["required"] == (attribute in schema["required"]) → True == ('target' in ['target', 'title', 'nonce'])
L141 fields[key]["maximum"] == schema["properties"][attribute]["maxLength"] → 200 == 200
L138 inputs[key][0] == component and not inputs[key][1] & {"required", "maxlength"} → ('field' == 'field'
L139 fields[key]["model"] == "Bulletin" and fields[key]["attribute"] == attribute → ('Bulletin' == 'Bulletin'
L140 fields[key]["required"] == (attribute in schema["required"]) → True == ('title' in ['target', 'title', 'nonce'])
L141 fields[key]["maximum"] == schema["properties"][attribute]["maxLength"] → 200 == 200
L142 {entry["attribute"] for entry in fields.values() if entry["model"] == "Bulletin"} == {"target", "title"} → {'target', 'title'} == {'target', 'title'}
```
