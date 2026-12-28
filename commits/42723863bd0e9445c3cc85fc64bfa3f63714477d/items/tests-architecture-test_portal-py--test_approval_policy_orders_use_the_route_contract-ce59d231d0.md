# 管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。

検査項目 `tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L180 contract["attribute"] == attribute → 'steps' == 'steps'
L181 contract["required"] is False → False is False
L182 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L183 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L180 contract["attribute"] == attribute → 'access_steps' == 'access_steps'
L181 contract["required"] is False → False is False
L182 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L183 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L184 'line_unit="段"' in (FRONT / "ui.py").read_text(encoding="utf-8") → 'line_unit="段"' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom editor_contract import FORM_FIELDS\nfrom js imp...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L185 'save_policy, style="primary", cancel=True, validate=True' in (FRONT / "governance_ui.py").read_text(
        encoding="utf-8"
    ) → 'save_policy, style="primary", cancel=True, validate=True' in 'from approval_ui import route_value, selected_stage, stage_selection\nfrom js import window\nfrom navigation import a...  auto_values(state["policy"])\n        button("全体の経路を保存", save_policy, style="primary", cancel=True, validate=True)\n'
L189 "[policy-limit-keeps-order]" in scenario → '[policy-limit-keeps-order]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L190 "[policy-limit-no-write]" in scenario → '[policy-limit-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L191 "[policy-single-in-flight-write]" in scenario → '[policy-single-in-flight-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L192 "[policy-single-write]" in scenario → '[policy-single-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
