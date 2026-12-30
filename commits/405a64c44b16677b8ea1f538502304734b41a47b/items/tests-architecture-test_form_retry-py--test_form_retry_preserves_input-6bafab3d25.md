# 規程名201文字は送信せず、規程提案・属性更新の失敗後も入力を保持する。

検査項目 `tests/architecture/test_form_retry.py::test_form_retry_preserves_input`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L14 title["maximum"] == Rule.model_json_schema()["properties"]["title"]["maxLength"] == 200 → 200 == 200
L27 attributes["validate"] and attributes["preserve_on_error"] and attributes["cancel"] → (True and True and True)
L27 attributes["validate"] and attributes["preserve_on_error"] and attributes["cancel"] → (True and True and True)
L42 f"[{marker}]" in flow → '[rule-title-codepoint-retention]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[rule-title-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[rule-proposal-keep-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[rule-proposal-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-error-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-cancel-keep-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-cancel-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-conflict-denied]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-conflict-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L42 f"[{marker}]" in flow → '[metadata-conflict-current]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L43 (
        'await require("./flows/form_retry115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    ) → 'await require("./flows/form_retry115.cjs")(browser, portal, captureOn);' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L49 screens[key].startswith("UI-092：") → True
L49 screens[key].startswith("UI-092：") → True
```
