# 手動更新の実行結果を自動読込や他の同一API、別画面、拒否、確定状態未検査で代用させない。

検査項目 `tests/architecture/test_manual_actions.py::test_operation_guide_intervals`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L83 len(selected) == 1 → 1 == 1
L88 len([row for row in rows if row.startswith("|")]) == 40 → 40 == 40
L89 any("notice-refresh334" in row and "未読と要対応を確認" in row for row in rows) → True
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.open_messages GET /api/messages notice-refresh334
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.open_messages GET /api/messages notice-refresh334
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.open_messages GET /api/messages notice-refresh334
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.open_messages GET /api/messages notice-refresh334
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.open_messages GET /api/messages notice-refresh334
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。pages.workspace.withdraw_submission POST /api/documents/{key}/withdrawal writer-publication-withdraw
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.contact_operations POST /api/activity/{trace}/inquiries inquiry-create332
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.contact_operations POST /api/activity/{trace}/inquiries inquiry-create332
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.contact_operations POST /api/activity/{trace}/inquiries inquiry-create332
期待した例外 ValueError → 手動操作と成功した通信区間の対応が不正です。app.contact_operations POST /api/activity/{trace}/inquiries inquiry-create332
```
