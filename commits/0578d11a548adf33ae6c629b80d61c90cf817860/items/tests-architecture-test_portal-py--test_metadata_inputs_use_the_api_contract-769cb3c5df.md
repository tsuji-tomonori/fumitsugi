# 管理者が新規属性のキーを切り詰めずに検証し、編集では既存キーの公開範囲を更新できる。

検査項目 `tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L227 path["source"] == "path" and path["operation"] == "PUT /api/metadata/{key}" → ('path' == 'path'
L228 path["attribute"] == "key" and path["model"] is None → ('key' == 'key'
L229 path["pattern"] == rf"^(?:{CUSTOM_METADATA_KEY})$" and path["maximum"] == CUSTOM_METADATA_KEY_MAX == 63 → ('^(?:[a-z][a-z0-9-]{0,62})$' == '^(?:[a-z][a-z0-9-]{0,62})$'
L230 MetadataField.model_fields.keys() == {"label", "visibility", "expected"} → dict_keys(['l..., 'expected']) == {'expected', ... 'visibility'}
L233 key["required"] is path["required"] is True → True is True
L234 key["schema"]["pattern"] == "^(部署|プロジェクト|" + CUSTOM_METADATA_KEY + ")$" → '^(\u90e8\u7f...0-9-]{0,62})$' == '^(\u90e8\u7f...0-9-]{0,62})$'
L236 scope["model"] == MetadataField.__name__ and scope["attribute"] == "visibility" → ('MetadataField' == 'MetadataField'
L237 scope["required"] is MetadataField.model_fields["visibility"].is_required() is True → True is True
L238 scope["default"] is None → None is None
L256 call in list(ast.walk(guard)) and call.func.id == "field" → (Call(func=Name(id='field', ctx=Load()), args=[Constant(value='field-key', kind=None), Constant(value='項目キー（英小文字で始め、英小文字・数字・ハイフンを使用）', kind=None)], keywords=[keyword(arg='count_characters', value=Constant(value=True, kind=None))]) in [If(test=Compare(left=Constant(value='id', kind=None), ops=[NotIn()], comparators=[Name(id='item', ctx=Load(...))]), b...count_characters', value=Constant(...))])), C
L257 {arg.arg: ast.literal_eval(arg.value) for arg in call.keywords} == {"count_characters": True} → {'count_characters': True} == {'count_characters': True}
L259 "[metadata-key-preserves-invalid]" in portal and "[metadata-key-before-request]" in portal → ('[metadata-key-preserves-invalid]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n' and '[metadata-key-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\ncon
```
