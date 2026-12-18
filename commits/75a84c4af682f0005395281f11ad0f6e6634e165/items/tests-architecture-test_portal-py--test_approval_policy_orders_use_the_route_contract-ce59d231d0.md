# 管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。

検査項目 `tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L132 contract["attribute"] == attribute → 'steps' == 'steps'
L133 contract["required"] is False → False is False
L134 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L135 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L132 contract["attribute"] == attribute → 'access_steps' == 'access_steps'
L133 contract["required"] is False → False is False
L134 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L135 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L136 'line_unit="段"' in (FRONT / "ui.py").read_text(encoding="utf-8") → 'line_unit="段"' in 'import asyncio\nimport re\n\nfrom editor_contract import FORM_FIELDS\nfrom js import Event, Object, document, window\...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L137 'save_policy, style="primary", cancel=True, validate=True' in (FRONT / "governance_ui.py").read_text(
        encoding="utf-8"
    ) → 'save_policy, style="primary", cancel=True, validate=True' in 'from js import window\nfrom navigation import access_detail_available, address\nfrom puepy import t\nfrom session imp...  auto_values(state["policy"])\n        button("全体の経路を保存", save_policy, style="primary", cancel=True, validate=True)\n'
L141 "[policy-limit-keeps-order]" in scenario → '[policy-limit-keeps-order]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L142 "[policy-limit-no-write]" in scenario → '[policy-limit-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L143 "[policy-single-in-flight-write]" in scenario → '[policy-single-in-flight-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L144 "[policy-single-write]" in scenario → '[policy-single-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
