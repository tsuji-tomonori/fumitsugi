# 移管先は移管のときだけ必須とし、未入力と中止では組織を変えない。

検査項目 `tests/architecture/test_portal.py::test_admin_move_destination_follows_action`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1063 "on_change=change_destination" in definitions["change_controls"] → 'on_change=change_destination' in 'def change_controls():\n    if item := state.get("change_preview"):\n        command, impact = item\n        with t.d...を選択"), *destinations], "", required=True)\n        button("影響範囲を確認", preview_admin_change, validate=True, cancel=True)'
L1064 "field.required = moving" in definitions["change_destination"] → 'field.required = moving' in 'def change_destination(event):\n    if event.target.id != "change-action":\n        return\n    field = document.getE...g\n    field.required = moving\n    if not moving:\n        field.dispatchEvent(Event.new("input", bubbles_options()))'
L1065 "field.disabled = not moving" in definitions["change_destination"] → 'field.disabled = not moving' in 'def change_destination(event):\n    if event.target.id != "change-action":\n        return\n    field = document.getE...g\n    field.required = moving\n    if not moving:\n        field.dispatchEvent(Event.new("input", bubbles_options()))'
L1066 "field.parentElement.hidden = not moving" in definitions["change_destination"] → 'field.parentElement.hidden = not moving' in 'def change_destination(event):\n    if event.target.id != "change-action":\n        return\n    field = document.getE...g\n    field.required = moving\n    if not moving:\n        field.dispatchEvent(Event.new("input", bubbles_options()))'
L1068 'if action == "移管":' in preview and 'command["parent"] = value("change-parent")' in preview → ('if action == "移管":' in 'async def preview_admin_change():\n    action = value("change-action")\n    command = {"action": action, "target": va...uest("organization-changes/preview", "POST", command)\n    state.update(change_preview=(command, impact), dirty=False)' and 'command["parent"] = value("change-parent")' in 'async def preview_admin_change():\n    action = value("change-action")\n    comma
L1070 script.count("[org-transfer-required]") == 1 → 1 == 1
L1071 script.count("[org-transfer-no-mutation]") == 1 → 1 == 1
```
