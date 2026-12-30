# 執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。

検査項目 `tests/architecture/test_portal.py::test_document_creation_requires_member_project`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L398 "project" in descriptor["required"] → 'project' in ['project']
L399 "default" not in descriptor["properties"]["project"] → 'default' not in {'maxLength': 200, 'minLength': 1, 'pattern': '\\S', 'title': 'Project', ...}
L400 descriptor["properties"]["project"]["minLength"] == 1 → 1 == 1
L401 descriptor["properties"]["project"]["maxLength"] == 200 → 200 == 200
L403 'choices("project", "プロジェクト", ' in workspace → 'choices("project", "プロジェクト", ' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L404 '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in workspace → '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L405 (
        'button("執筆を始める", create_doc, pending_create, style="primary", validate=True, cancel=True)'
        in workspace
    ) → 'button("執筆を始める", create_doc, pending_create, style="primary", validate=True, cancel=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L410 'g["kind"] == "プロジェクト" and g["is_member"]' in ui → 'g["kind"] == "プロジェクト" and g["is_member"]' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom apis.session import ResourceUnavailable, Servic...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L412 "[document-project-keeps-input]" in evidence → '[document-project-keeps-input]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L413 "[document-project-refused-before-write]" in evidence → '[document-project-refused-before-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L420 fields[key] == fields[policy_key] → {'required': ...th': 200, ...} == {'required': ...th': 200, ...}
L421 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L420 fields[key] == fields[policy_key] → {'required': ...th': 200, ...} == {'required': ...th': 200, ...}
L421 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L422 "[document-route-no-write]" in evidence → '[document-route-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
