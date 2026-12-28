# 執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。

検査項目 `tests/architecture/test_portal.py::test_document_creation_requires_member_project`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L390 "project" in descriptor["required"] → 'project' in ['project']
L391 "default" not in descriptor["properties"]["project"] → 'default' not in {'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'title': 'Project', ...}
L392 descriptor["properties"]["project"]["minLength"] == 1 → 1 == 1
L393 descriptor["properties"]["project"]["maxLength"] == 200 → 200 == 200
L395 'choices("project", "プロジェクト", ' in workspace → 'choices("project", "プロジェクト", ' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom approval_ui import graph_cards, parse_stage, route_valu...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L396 '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in workspace → '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom approval_ui import graph_cards, parse_stage, route_valu...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L397 (
        'button("執筆を始める", create_doc, pending_create, style="primary", validate=True, cancel=True)'
        in workspace
    ) → 'button("執筆を始める", create_doc, pending_create, style="primary", validate=True, cancel=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom approval_ui import graph_cards, parse_stage, route_valu...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L402 'g["kind"] == "プロジェクト" and g["is_member"]' in ui → 'g["kind"] == "プロジェクト" and g["is_member"]' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom editor_contract import FORM_FIELDS\nfrom js imp...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L404 "[document-project-keeps-input]" in evidence → '[document-project-keeps-input]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L405 "[document-project-refused-before-write]" in evidence → '[document-project-refused-before-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L412 fields[key] == fields[policy_key] → {'required': ...th': 200, ...} == {'required': ...th': 200, ...}
L413 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L412 fields[key] == fields[policy_key] → {'required': ...th': 200, ...} == {'required': ...th': 200, ...}
L413 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L414 "[document-route-no-write]" in evidence → '[document-route-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
