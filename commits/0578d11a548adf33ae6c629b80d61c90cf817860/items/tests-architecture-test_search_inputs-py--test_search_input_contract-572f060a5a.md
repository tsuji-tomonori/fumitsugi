# 2つの検索欄は空欄のまま使え、200文字を超えた入力は保持して通信せず、取得失敗の後も一覧位置を保って再試行できる。

検査項目 `tests/architecture/test_search_inputs.py::test_search_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L21 entry["model"] == Query.__name__ → 'Query' == 'Query'
L22 entry["attribute"] == "query" → 'query' == 'query'
L23 entry["maximum"] == schema["properties"]["query"]["maxLength"] == 200 → 200 == 200
L24 entry["required"] is False → False is False
L25 entry["request_required"] is Query.model_fields["query"].is_required() is True → True is True
L26 entry["send_when"] == "nonempty" and entry["default"] == "" → ('nonempty' == 'nonempty'
L21 entry["model"] == Query.__name__ → 'Query' == 'Query'
L22 entry["attribute"] == "query" → 'query' == 'query'
L23 entry["maximum"] == schema["properties"]["query"]["maxLength"] == 200 → 200 == 200
L24 entry["required"] is False → False is False
L25 entry["request_required"] is Query.model_fields["query"].is_required() is True → True is True
L26 entry["send_when"] == "nonempty" and entry["default"] == "" → ('nonempty' == 'nonempty'
L27 Query(query=" ß" + "ß" * 199 + " ").query == "ß" * 200 → '\xdf\xdf\xdf...f\xdf\xdf\xdf' == '\xdf\xdf\xdf...f\xdf\xdf\xdf'
期待した例外 ValidationError → 1 validation error for Query
期待した例外 ValidationError → 1 validation error for Query
L43 {kw.arg: ast.literal_eval(kw.value) for kw in field.keywords} == {"count_characters": True} → {'count_characters': True} == {'count_characters': True}
L54 options["validate"] is True and options["preserve_on_error"] is True → (True is True and True is True)
L63 attributes["data_max_characters"] == "FORM_FIELDS['screen-search']['maximum']" → "FORM_FIELDS[...']['maximum']" == "FORM_FIELDS[...']['maximum']"
L64 attributes["aria_describedby"] == "'search-status'" → "'search-status'" == "'search-status'"
L65 "maxlength" not in attributes and "required" not in attributes → ('maxlength' not in {'id': "'screen-search'", 'type': "'search'", 'role': "'combobox'", 'autocomplete': "'off'", ...} and 'required' not in {'id': "'screen-search'", 'type': "'search'", 'role': "'combobox'", 'autocomplete': "'off'", ...})
L68 'await require("./flows/search_input115.cjs")(page,capture);' in portal → 'await require("./flows/search_input115.cjs")(page,capture);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L72 f"[{key}-{condition}]" in flow → '[list-search-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L72 f"[{key}-{condition}]" in flow → '[list-search-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L72 f"[{key}-{condition}]" in flow → '[list-search-empty-no-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L72 f"[{key}-{condition}]" in flow → '[header-search-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L72 f"[{key}-{condition}]" in flow → '[header-search-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L72 f"[{key}-{condition}]" in flow → '[header-search-empty-no-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L74 'await require("./search_retry115.cjs")(page,width,scope.id);' in listing → 'await require("./search_retry115.cjs")(page,width,scope.id);' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function listReturn(browser, origin,guideCapt...GET"&&r[1]!=="/api/catalog"));\n    }finally{await old.close();}\n  } finally {\n    await fixture.close();\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-route]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-tag]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-results]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-position]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L77 f"[list-search-503-{condition}]" in retry → '[list-search-503-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L80 screens[key].startswith("UI-084：") → True
L81 f'capture("{key}",' in flow → 'capture("115-list-search-invalid",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L80 screens[key].startswith("UI-084：") → True
L81 f'capture("{key}",' in flow → 'capture("115-header-search-invalid",' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
```
