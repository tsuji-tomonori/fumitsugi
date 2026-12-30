# 公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。

検査項目 `tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L108 optional == {type(None): NATIVE_NULL_DEFAULTS, bool: NATIVE_FALSE_DEFAULTS, list: NATIVE_EMPTY_DEFAULTS} → {<class 'None...ctions', ...}} == {<class 'None...tions', ...})}
L109 not submitted_content_matches({"value": None}, {}) → not False
L110 not submitted_content_matches({"hidden": True}, {}) → not False
L111 not submitted_content_matches({"chart_views": [{}]}, {}) → not False
L112 not submitted_content_matches({"a": 1}, []) → not False
L113 not submitted_content_matches([1], {}) → not False
L114 not submitted_content_matches([1], [True]) → not False
L115 not submitted_content_matches([1], [1, 2]) → not False
L116 submitted_content_matches({"hidden": False, "font": None, "removed_sheets": []}, {}) → True
L117 submitted_content_matches({"value": 1}, {"value": 1.0}) → True
L131 draft_response_matches(body, saved) → True
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L147 not draft_response_matches(body, wrong) → not False
L150 draft_response_matches(native_body, saved | {"spreadsheet": native | {"chart_views": []}}) → True
L151 not draft_response_matches(native_body, saved) → not False
L152 not draft_response_matches(native_body, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}}) → not False
L166 "removed_tables" not in empty_saved["spreadsheet"] → 'removed_tables' not in {'format_version': 1, 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'tables': [], 'placements': []}
L167 draft_response_matches(empty_body, empty_saved) → True
L170 deleted_saved["spreadsheet"]["removed_tables"] == [removed] → ['aaaaaaaaaaa...aaaa/removed'] == ['aaaaaaaaaaa...aaaa/removed']
L171 draft_response_matches(deleted_body, deleted_saved) → True
L172 not draft_response_matches(deleted_body, empty_saved) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L174 not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        ) → not False
L179 not submitted_content_matches({"removed_tables": unexpected}, {}) → not False
L179 not submitted_content_matches({"removed_tables": unexpected}, {}) → not False
L179 not submitted_content_matches({"removed_tables": unexpected}, {}) → not False
L179 not submitted_content_matches({"removed_tables": unexpected}, {}) → not False
L179 not submitted_content_matches({"removed_tables": unexpected}, {}) → not False
L188 (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body) → ('documents/s...ted': 3, ...}) == ('documents/s...ted': 3, ...})
期待した例外 ServiceUnavailable → 保存応答と送信した版が一致しません。再試行してください。
L214 state["personal_retry"] == {"document": "synthetic", "body": body} → {'document': ...ted': 3, ...}} == {'document': ...ted': 3, ...}}
L188 (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body) → ('documents/s...ted': 3, ...}) == ('documents/s...ted': 3, ...})
期待した例外 ServiceUnavailable → 保存応答と送信した版が一致しません。再試行してください。
L214 state["personal_retry"] == {"document": "synthetic", "body": body} → {'document': ...ted': 3, ...}} == {'document': ...ted': 3, ...}}
L188 (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body) → ('documents/s...ted': 3, ...}) == ('documents/s...ted': 3, ...})
期待した例外 ServiceUnavailable → 応答消失
L214 state["personal_retry"] == {"document": "synthetic", "body": body} → {'document': ...ted': 3, ...}} == {'document': ...ted': 3, ...}}
L188 (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body) → ('documents/s...ted': 3, ...}) == ('documents/s...ted': 3, ...})
L217 asyncio.run(scope["personal_request"]("synthetic", body)) == saved → {'title': '合成...cted': 3, ...} == {'title': '合成...cted': 3, ...}
L188 (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body) → ('documents/s...ted': 3, ...}) == ('documents/s...ted': 3, ...})
期待した例外 ValueError → 明示的拒否
L221 "personal_retry" not in state → 'personal_retry' not in {}
L16 check_draft_response_matcher(expected_error) == [
        ("ServiceUnavailable", True),
        ("ServiceUnavailable", True),
        ("ServiceUnavailable", True),
        ("ValueError", False),
    ] → [('ServiceUna...rror', False)] == [('ServiceUna...rror', False)]
L26 limits["sections"] == revision["properties"]["sections"]["maxItems"] == 50 → 50 == 50
L27 limits["heading"] == section["heading"]["maxLength"] == 200 → 200 == 200
L28 limits["section"] == section["text"]["maxLength"] == 8000 → 8000 == 8000
L29 limits["text_bytes"] == revision["x-text-max-bytes"] == 50_000 → 50000 == 50000
L36 Revision(title="文書", sections=boundary, expected=1).sections[0].text == boundary[0]["text"] → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
期待した例外 ValueError → 本文は50節以内です。
期待した例外 ValidationError → 1 validation error for Revision
期待した例外 ValueError → 見出しは200文字以内です。
期待した例外 ValidationError → 1 validation error for Revision
期待した例外 ValueError → 各節の本文は8000文字以内です。
期待した例外 ValidationError → 1 validation error for Revision
期待した例外 ValueError → 本文は50,000バイト以内です。
期待した例外 ValidationError → 1 validation error for Revision
L48 PersonalDraft(title="文書", text=unfinished, expected=1, generation=0).text == unfinished → '\u7bc0\u304c...b\u66f8\u304d' == '\u7bc0\u304c...b\u66f8\u304d'
期待した例外 ValueError → 各節に見出しと本文を入力してください。
L52 check_files(files, limits, intake=False) == [] → [] == []
L53 check_files([("補足.md", 1)] * 6, limits, intake=False) → [FileProblem(name='補足.md', message='名前が重複しています。', index=1, choose=False), FileProblem(name='補足.md', message='名前が重複していま... message='名前が重複しています。', index=5, choose=False), FileProblem(name='補足.md', message='添付は5件以内です。', index=5, choose=False)]
L54 check_files([("補足.md", 525001)], limits, intake=False) → [FileProblem(name='補足.md', message='添付1件は525,000バイト以内です。', index=0, choose=False)]
L55 check_files([("a.txt", 500001), ("b.txt", 500000)], limits, intake=False) → [FileProblem(name='添付', message='添付の合計は1,000,000バイト以内です。', index=None, choose=False)]
L56 check_files([("a.txt", 1), ("A.txt", 1)], limits, intake=False) → [FileProblem(name='A.txt', message='名前が重複しています。', index=1, choose=False)]
L57 check_files([("不" * 101, 1)], limits, intake=False) → [FileProblem(name='不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不不', message='ファイル名を変更してください。', index=0, choose=False)]
L58 personal["$defs"]["Attachment"]["properties"]["data"]["maxLength"] == limits["attachment_base64"] → 700000 == 700000
L59 limits["attachments"] == next(
        option["maxItems"]
        for option in personal["properties"]["attachments"]["anyOf"]
        if option["type"] == "array"
    ) → 5 == 5
L74 f"[{marker}]" in flow → '[editor-title-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-file-before-publication]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-file-before-draft]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-cover-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-unfinished-draft-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L74 f"[{marker}]" in flow → '[editor-publication-corrected-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L75 (
        'await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L81 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
L81 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
L81 screens[f"115-editor-{key}-invalid"].startswith("UI-087：") → True
```
