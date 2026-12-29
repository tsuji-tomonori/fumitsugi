# 管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。

検査項目 `tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L188 contract["attribute"] == attribute → 'steps' == 'steps'
L189 contract["required"] is False → False is False
L190 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L191 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L188 contract["attribute"] == attribute → 'access_steps' == 'access_steps'
L189 contract["required"] is False → False is False
L190 contract["default"] == schema["properties"][attribute]["default"] == [] → [] == []
L191 contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L192 'line_unit="段"' in (FRONT / "components/ui.py").read_text(encoding="utf-8") → 'line_unit="段"' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom apis.session import ResourceUnavailable, Servic...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L193 'save_policy, style="primary", cancel=True, validate=True' in (
        FRONT / "pages/governance_ui.py"
    ).read_text(encoding="utf-8") → 'save_policy, style="primary", cancel=True, validate=True' in 'from apis.session import ResourceUnavailable, StaleDecision, request\nfrom components.approval_ui import route_value,...  auto_values(state["policy"])\n        button("全体の経路を保存", save_policy, style="primary", cancel=True, validate=True)\n'
L197 "[policy-limit-keeps-order]" in scenario → '[policy-limit-keeps-order]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L198 "[policy-limit-no-write]" in scenario → '[policy-limit-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L199 "[policy-single-in-flight-write]" in scenario → '[policy-single-in-flight-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L200 "[policy-single-write]" in scenario → '[policy-single-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
