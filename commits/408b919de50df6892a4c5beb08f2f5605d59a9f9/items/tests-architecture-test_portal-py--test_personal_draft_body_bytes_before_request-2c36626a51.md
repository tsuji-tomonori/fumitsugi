# 個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。

検査項目 `tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L326 limit == PersonalDraft.model_json_schema()["properties"]["text"]["maxLength"] == 50_000 → 50000 == 50000
L329 len(PersonalDraft(text=boundary, **values).text.encode()) == limit → 50000 == 50000
期待した例外 ValidationError → 1 validation error for PersonalDraft
L333 "[personal-draft-byte-limit]" in flow and "[personal-draft-before-request]" in flow → ('[personal-draft-byte-limit]' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/promises");\nconst {join} = require("...ound,label);\n  assert.equal(stop.border,stop.foreground,label);\n  assert.ok(main.focus && neutral.focus,label);\n}\n' and '[personal-draft-before-request]' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/pro
```
