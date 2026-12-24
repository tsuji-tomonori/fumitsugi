# 公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。

検査項目 `tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L21 limits["sections"] == revision["properties"]["sections"]["maxItems"] == 50 → 50 == 50
L22 limits["heading"] == section["heading"]["maxLength"] == 200 → 200 == 200
L23 limits["section"] == section["text"]["maxLength"] == 8000 → 8000 == 8000
L24 limits["text_bytes"] == revision["x-text-max-bytes"] == 50_000 → 50000 == 50000
L31 Revision(title="文書", sections=boundary, expected=1).sections[0].text == boundary[0]["text"] → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L43 PersonalDraft(title="文書", text=unfinished, expected=1, generation=0).text == unfinished → '\u7bc0\u304c...b\u66f8\u304d' == '\u7bc0\u304c...b\u66f8\u304d'
L47 check_files(files, limits, intake=False) == [] → [] == []
L48 check_files([("補足.md", 1)] * 6, limits, intake=False) → [FileProblem(name='補足.md', message='名前が重複しています。', index=1, choose=False), FileProblem(name='補足.md', message='名前が重複していま... message='名前が重複しています。', index=5, choose=False), FileProblem(name='補足.md', message='添付は5件以内です。', index=5, choose=False)]
L49 check_files([("補足.md", 525001)], limits, intake=False) → [FileProblem(name='補足.md', message='添付1件は525,000バイト以内です。', index=0, choose=False)]
L50 check_files([("a.txt", 500001), ("b.txt", 500000)], limits, intake=False) → [FileProblem(name='添付', message='添付の合計は1,000,000バイト以内です。', index=None, choose=False)]
L51 check_files([("a.txt", 1), ("A.txt", 1)], limits, intake=False) → [FileProblem(name='A.txt', message='名前が重複しています。', index=1, choose=False)]
L52 check_files([("不" * 101, 1)], limits, intake=False) → [FileProblem(name='不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不', message='ファイル名を変更してください。', index=0, choose=False)]
L53 personal["$defs"]["Attachment"]["properties"]["data"]["maxLength"] == limits["attachment_base64"] → 700000 == 700000
L54 limits["attachments"] == next(
        option["maxItems"]
        for option in personal["properties"]["attachments"]["anyOf"]
        if option["type"] == "array"
    ) → 5 == 5
L69 f"[{marker}]" in flow → '[editor-title-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-file-before-publication]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-file-before-draft]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-cover-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-unfinished-draft-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L69 f"[{marker}]" in flow → '[editor-publication-corrected-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L70 (
        'await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L76 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
L76 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
L76 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
```
