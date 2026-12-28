# 文書内の質問が上限を超えたら入力と会話を保持し、修正後は同じ文書に一度だけ質問する。

検査項目 `tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L288 definition["model"] == AnswerQuery.__name__ and definition["attribute"] == "query" → ('AnswerQuery' == 'AnswerQuery'
L289 definition["required"] is AnswerQuery.model_fields["query"].is_required() is True → True is True
L290 definition["maximum"] == AnswerQuery.model_json_schema()["properties"]["query"]["maxLength"] == 200 → 200 == 200
L292 'id="validation-for-reader-question"' in source and 'validate_inline="reader-question"' in source → ('id="validation-for-reader-question"' in '"""公開文書の閲覧位置を保ったまま使う質問パネル。"""\n\nimport asyncio\nfrom urllib.parse import urlencode\n\nfrom editor import inline, uni...x="-1")\n                if last < len(text):\n                    flank(text[last:])\n        position += len(text)\n' and 'validate_inline="reader-question"' in '"""公開文書の閲覧位置を保ったまま使う質問パネル。"""\n\nimport asyncio\nfrom urllib.parse import
L294 "[reader-question-keeps-original]" in flow and "[reader-question-before-request]" in flow → ('[reader-question-keeps-original]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = require("node:fs/promises");\nconst {join} = ...); }\n    finally { await browser.close(); }\n  })().catch(error=>{ console.error(error); process.exitCode=1; });\n}\n' and '[reader-question-before-request]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = requi
```
