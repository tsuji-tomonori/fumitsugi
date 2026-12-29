# 公開文書への質問が上限を超えたら入力を保って送信せず、修正した質問だけを一度送る。

検査項目 `tests/architecture/test_portal.py::test_public_question_preserves_over_limit_input`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L268 definition["model"] == Query.__name__ and definition["attribute"] == "query" → ('Query' == 'Query'
L269 definition["required"] is Query.model_fields["query"].is_required() is True → True is True
L270 definition["maximum"] == Query.model_json_schema()["properties"]["query"]["maxLength"] == 200 → 200 == 200
L282 {arg.arg: ast.literal_eval(arg.value) for arg in field_call.keywords} == {
        "required": True,
        "count_characters": True,
    } → {'required': ...acters': True} == {'required': ...acters': True}
L287 "[question-preserves-over-limit]" in portal and "[question-before-request]" in portal → ('[question-preserves-over-limit]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n' and '[question-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst co
```
