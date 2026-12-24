# 招待の形式を送信前に検査し、中止や形式違反では送信せず、失敗後は同じ入力で一度だけ再試行できる。

検査項目 `tests/architecture/test_portal.py::test_invitation_input_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L456 compiled["pattern"] == fields["pattern"] and compiled["maximum"] == fields["maxLength"] → ('^[^@\\s]+@[^...+\\.[^@\\s]+$' == '^[^@\\s]+@[^...+\\.[^@\\s]+$'
L462 Invitation(**boundary).model_dump() == boundary → {'email': 'aa...𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷名'} == {'email': 'aa...𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷𠮷名'}
L463 len(boundary["email"]) == 254 → 254 == 254
L467 "data_input_pattern" in (FRONT / "ui.py").read_text(encoding="utf-8") → 'data_input_pattern' in 'import asyncio\nimport re\n\nfrom editor_contract import FORM_FIELDS\nfrom js import Event, Object, document, window\...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L468 'input_mode="email"' in (FRONT / "workspace.py").read_text(encoding="utf-8") → 'input_mode="email"' in 'import asyncio\nimport base64\n\nfrom approval_ui import graph_cards, parse_stage, route_value, selected_stage, stage...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L470 all(
        script.count(f"[{key}]") == 1
        for key in (
            "invite-empty-cancel",
            "invite-format",
            "invite-no-mutation",
            "invite-once",
            "invite-over-limit-before-request",
            "invite-boundary-once",
        )
    ) → True
L481 'require("./flows/invitation115.cjs")' in Path("tests/e2e/portal.cjs").read_text(encoding="utf-8") → 'require("./flows/invitation115.cjs")' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
