# 改訂理由を任意とし、下書きと改訂申請の共通の長さに従う。

検査項目 `tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L488 draft_reason == revision_reason → {'anyOf': [{'...le': 'Reason'} == {'anyOf': [{'...le': 'Reason'}
L489 "reason" not in draft_schema["required"] and "reason" not in revision_schema["required"] → ('reason' not in ['title', 'text', 'expected', 'generation'] and 'reason' not in ['title', 'expected', 'sections'])
L490 entry["required"] is False and entry["default"] is None → (False is False and None is None)
L491 entry["maximum"] == next(
        option["maxLength"] for option in revision_reason["anyOf"] if option["type"] == "string"
    ) → 200 == 200
L496 'field("revision-reason", "改訂理由", saved.get("reason") or "", count_characters=True)' in workspace → 'field("revision-reason", "改訂理由", saved.get("reason") or "", count_characters=True)' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nfrom actions.attachment_download import UNAVAILABLE, fetch_a...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
```
