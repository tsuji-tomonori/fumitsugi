# 差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。

検査項目 `tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L466 (contract["model"], contract["attribute"]) == ("Vote", "reason") → ('Vote', 'reason') == ('Vote', 'reason')
L467 contract["maximum"] == text["maxLength"] → 200 == 200
L468 contract["accept"] is False and contract["required"] is True → (False is False and True is True)
L469 Vote(revision="draft", accept=True).reason is None → None is None
L472 f"[{marker}]" in Path("tests/e2e/flows/review_diff145.cjs").read_text() → '[return-reason-unavailable]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L472 f"[{marker}]" in Path("tests/e2e/flows/review_diff145.cjs").read_text() → '[return-reason-retained]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L472 f"[{marker}]" in Path("tests/e2e/flows/review_diff145.cjs").read_text() → '[return-reason-retry-once]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L473 (
        'button("差し戻す", vote, False, validate_inline="vote-reason", preserve_on_error=True)'
        in (FRONT / "pages/workspace.py").read_text()
    ) → 'button("差し戻す", vote, False, validate_inline="vote-reason", preserve_on_error=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
```
