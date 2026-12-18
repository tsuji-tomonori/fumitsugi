# 執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。

検査項目 `tests/architecture/test_portal.py::test_document_creation_requires_member_project`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L316 "project" in descriptor["required"] → 'project' in ['project']
L317 "default" not in descriptor["properties"]["project"] → 'default' not in {'maxLength': 200, 'minLength': 1, 'title': 'Project', 'type': 'string'}
L318 descriptor["properties"]["project"]["minLength"] == 1 → 1 == 1
L319 descriptor["properties"]["project"]["maxLength"] == 200 → 200 == 200
L321 'choices("project", "プロジェクト", ' in workspace → 'choices("project", "プロジェクト", ' in 'import asyncio\nimport base64\n\nfrom attachment_download import UNAVAILABLE, fetch_attachment, transfer_attachment\n...    restrictions(group, False)\n        button("保存", save_group, group, style="primary", validate=True, cancel=True)\n'
L322 '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in workspace → '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in 'import asyncio\nimport base64\n\nfrom attachment_download import UNAVAILABLE, fetch_attachment, transfer_attachment\n...    restrictions(group, False)\n        button("保存", save_group, group, style="primary", validate=True, cancel=True)\n'
L323 'button("執筆を始める", create_doc, style="primary", validate=True, cancel=True)' in workspace → 'button("執筆を始める", create_doc, style="primary", validate=True, cancel=True)' in 'import asyncio\nimport base64\n\nfrom attachment_download import UNAVAILABLE, fetch_attachment, transfer_attachment\n...    restrictions(group, False)\n        button("保存", save_group, group, style="primary", validate=True, cancel=True)\n'
L325 'g["kind"] == "プロジェクト" and g["is_member"]' in ui → 'g["kind"] == "プロジェクト" and g["is_member"]' in 'import asyncio\nimport re\n\nfrom editor_contract import FORM_FIELDS\nfrom js import Event, Object, document, window\...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L327 "[document-project-keeps-input]" in evidence → '[document-project-keeps-input]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L328 "[document-project-refused-before-write]" in evidence → '[document-project-refused-before-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L335 fields[key] == fields[policy_key] → {'required': ...h': None, ...} == {'required': ...h': None, ...}
L336 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L335 fields[key] == fields[policy_key] → {'required': ...h': None, ...} == {'required': ...h': None, ...}
L336 fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32 → 32 == 32
L337 "[document-route-no-write]" in evidence → '[document-route-no-write]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
```
