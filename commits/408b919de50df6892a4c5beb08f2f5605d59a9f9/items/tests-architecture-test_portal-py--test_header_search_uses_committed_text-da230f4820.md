# 日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。

検査項目 `tests/architecture/test_portal.py::test_header_search_uses_committed_text`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1800 {"on_input", "on_keydown", "on_compositionstart", "on_compositionend"} <= handlers → {'on_compositionend', 'on_compositionstart', 'on_input', 'on_keydown'} <= {'aria_autocomplete', 'aria_controls', 'aria_describedby', 'aria_expanded', 'aria_label', 'autocomplete', ...}
L1802 'await require("./flows/header_search_ime145.cjs")(page,' in portal → 'await require("./flows/header_search_ime145.cjs")(page,' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1804 screenshots["145-header-search-ime"].startswith("UI-056：") → True
L1805 'capture("145-header-search-ime", field)' in portal → 'capture("145-header-search-ime", field)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
