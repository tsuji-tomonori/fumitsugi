# 役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。

検査項目 `tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1123 actual.keys() == followups.keys() → dict_keys(['1...rg-transfer']) == dict_keys(['s...access-task'])
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'KNOW-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'KNOW-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '操作履歴') == ('閲覧する人', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-030' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-001' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-033' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '公開通知') == ('執筆する人', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'PUB-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1126 address(page) == route → '#/settings' == '#/settings'
L1127 condition in active → 'ACCESS-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-027' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'KNOW-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-042' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-039' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-043' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'KNOW-005' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'OPS-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'UI-061' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'KNOW-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'ACCESS-029' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-056' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-084' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-084' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-037' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-038' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-046' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'ACCESS-044' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-029' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-078' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-075' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-085' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-025' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'UI-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-009' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-014' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-028' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'OPS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-001' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-042' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-048' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-049' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'QA-072' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '操作履歴') == ('承認する人', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'UI-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'UI-062' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '公開通知') == ('管理者', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'UI-068' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'UI-069' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'UI-070' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1126 address(page) == route → '#/settings' == '#/settings'
L1127 condition in active → 'UI-072' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-073' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-074' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1126 address(page) == route → '#/settings' == '#/settings'
L1127 condition in active → 'UI-076' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1126 address(page) == route → '#/settings' == '#/settings'
L1127 condition in active → 'UI-077' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'UI-079' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'UI-080' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-081' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'UI-082' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-083' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-057' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'UI-059' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-041' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-064' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-052' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-066' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-067' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-071' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-041' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-050' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '操作ガイド') == ('閲覧する人', '操作ガイド')
L1126 address(page) == route → '#/guide' == '#/guide'
L1127 condition in active → 'UI-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'ACCESS-023' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'KNOW-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'KNOW-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-024' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-034' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '組織') == ('承認する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-010' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-011' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'ACCESS-012' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-013' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'KNOW-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'KNOW-037' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'KNOW-038' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'KNOW-039' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1126 address(page) == route → '#/questions' == '#/questions'
L1127 condition in active → 'KNOW-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-046' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'OPS-059' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'PUB-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-087' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-087' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'UI-088' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'UI-088' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'UI-089' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-091' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-091' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', 'レビュー') == ('執筆する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-092' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1126 address(page) == route → '#/settings' == '#/settings'
L1127 condition in active → 'UI-092' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-093' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1126 address(page) == route → '#/reviews' == '#/reviews'
L1127 condition in active → 'UI-093' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'ACCESS-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'PUB-052' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1126 address(page) == route → '#/organization' == '#/organization'
L1127 condition in active → 'ACCESS-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '操作履歴') == ('監査担当', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '操作履歴') == ('監査担当', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1126 address(page) == route → '#/activity' == '#/activity'
L1127 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1126 address(page) == route → '#/documents' == '#/documents'
L1127 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1126 address(page) == route → '#/notices' == '#/notices'
L1127 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('閲覧する人', '操作履歴') == ('閲覧する人', '操作履歴')
L1126 address(page) == route → '#/activity-history' == '#/activity-history'
L1127 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1126 address(page) == route → '#/workspace' == '#/workspace'
L1127 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1125 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1126 address(page) == route → '#/requests' == '#/requests'
L1127 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1138 manifest["user"]["UI-084"]["followups"] → [['portal', 'tests/e2e/flows/search_input115.cjs', '[list-search-before-request]']]
L1139 manifest["user"]["UI-085"]["followups"] → [['portal', 'tests/e2e/flows/rule_review.cjs', '[fact-over-limit-before-request]']]
L1140 manifest["user"]["UI-086"]["followups"] → [['portal', 'tests/e2e/flows/collection_limits115.cjs', '[selection-count-no-write]']]
L1141 manifest["user"]["ACCESS-044"]["locations"] → [['writer', 'workspace', '未保存の条件で次回の公開・閲覧経路を試行する']]
L1147 ("画面の登録網羅：未完了" if unfinished else "画面の登録網羅：登録完了") in report → '画面の登録網羅：未完了' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1148 "実行結果と画像は未確認" in report → '実行結果と画像は未確認' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1149 all(f"### {cid}\n" in report for cid in manifest["user"]) → True
L1150 all(f"| {cid}：" in report for cid in manifest["outside"]) → True
期待した例外 ValueError → 利用者向け分類の欠落・余剰・重複: ['UI-084']
期待した例外 ValueError → 利用者向け分類の欠落・余剰・重複: []
期待した例外 ValueError → 対象外の理由が必要です。
期待した例外 ValueError → 対応するscreensに欠落・余剰・誤リンクがあります。PUB-003
期待した例外 ValueError → 操作ガイドの画面・役割・条件・実行箇所が一致しません。115-list-search-invalid
期待した例外 ValueError → 案内または画面追試の不足理由が一致しません。PUB-003: screens
期待した例外 ValueError → 操作ガイドの登録に欠落または余剰があります。
期待した例外 ValueError → 公開ログイン手順の登録が一致しません。
期待した例外 ValueError → 公開ログイン手順の対応が不正です。ACCESS-001
期待した例外 ValueError → 通常利用者向け条件のブラウザー観測点がありません。ACCESS-001
期待した例外 ValueError → 共通の操作案内の条件・役割・実画面が一致しません。org-transfer: UI-084
期待した例外 ValueError → 実行工程に到達できる追試の観測点がありません。UI-084: tests/e2e/flows/search_input115.cjs
期待した例外 ValueError → 実画面の登録に不明な受入条件、未対応画像、または存在しない画像があります。
期待した例外 ValueError → 追試の重複があります。UI-084
期待した例外 ValueError → 操作ガイドの画面・役割・条件・実行箇所が一致しません。access-vote
期待した例外 ValueError → 案内の登録が重複しています。UI-084
L1184 MAP.is_file() → True
期待した例外 ValueError → ブラウザー試験の実行元か分割数が不一致です。
期待した例外 ValueError → 操作の実画面がありません。
L1203 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
L1232 len(condition_items(tmp_path, current, source)) == len(current) → 645 == 645
期待した例外 ValueError → 条件別の受入結果の版または登録が不一致です。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
L1305 "全ブラウザー工程成功" in report → '全ブラウザー工程成功' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1306 ("画面の登録網羅：未完了" if unfinished else "画面の登録網羅：登録完了") in report → '画面の登録網羅：未完了' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1307 "](screenshots/search.png)" in report → '](screenshots/search.png)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1308 "受入テスト結果：合格" in report → '受入テスト結果：合格' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1309 "screenshots/guide-images/search-light-original.png" in report → 'screenshots/guide-images/search-light-original.png' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1310 "screenshots/guide-images/search-dark-marked.png" in report → 'screenshots/guide-images/search-dark-marked.png' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1311 "個別ブラウザー観測点未登録" in report → '個別ブラウザー観測点未登録' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1312 "同一実行の条件別案内観測点" in report and "実行範囲に未確認を含む通常条件：0件" in report → ('同一実行の条件別案内観測点' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面対応は全条件の...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n' and '実行範囲に未確認を含む通常条件：0件' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全645条件：利用者向け186、画面操作対象外459。\n条件ID付き画面証跡 121/186、通常ガイド手順 119/186、公開ログイン手順 2条件。\n条件別の画面
期待した例外 ValueError → 検査結果への対応が不正です。UI-084
期待した例外 ValueError → 受入条件が未実行または不合格です。UI-084
期待した例外 ValueError → 完了していないブラウザー試験があります。
```
