# 役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。

検査項目 `tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1134 actual.keys() == followups.keys() → dict_keys(['1...rg-transfer']) == dict_keys(['s...ice-preview'])
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'KNOW-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'KNOW-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '操作履歴') == ('閲覧する人', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-030' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-001' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-033' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '公開通知') == ('執筆する人', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'PUB-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1137 address(page) == route → '#/settings' == '#/settings'
L1138 condition in active → 'ACCESS-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-027' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'KNOW-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-042' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-039' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-043' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'KNOW-005' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'OPS-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'UI-061' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'KNOW-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'ACCESS-029' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-056' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-084' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-084' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-037' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-038' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-046' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'ACCESS-044' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-086' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-029' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-078' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-075' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-085' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-025' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'UI-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-009' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-014' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-028' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'OPS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-001' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-042' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-048' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-049' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'QA-072' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '操作履歴') == ('承認する人', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'UI-036' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'UI-062' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '公開通知') == ('管理者', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'UI-068' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'UI-069' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'UI-070' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1137 address(page) == route → '#/settings' == '#/settings'
L1138 condition in active → 'UI-072' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-073' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-074' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1137 address(page) == route → '#/settings' == '#/settings'
L1138 condition in active → 'UI-076' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1137 address(page) == route → '#/settings' == '#/settings'
L1138 condition in active → 'UI-077' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'UI-079' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'UI-080' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-081' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'UI-082' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-083' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-057' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'UI-059' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-041' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-064' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-052' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-065' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-066' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-067' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-071' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-041' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-050' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '操作ガイド') == ('閲覧する人', '操作ガイド')
L1137 address(page) == route → '#/guide' == '#/guide'
L1138 condition in active → 'UI-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'ACCESS-023' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'KNOW-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'KNOW-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-024' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-034' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '組織') == ('承認する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-007' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-010' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-011' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'ACCESS-012' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-013' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'KNOW-002' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'KNOW-037' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'KNOW-038' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'KNOW-039' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L1137 address(page) == route → '#/questions' == '#/questions'
L1138 condition in active → 'KNOW-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-046' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'OPS-059' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-051' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-087' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-087' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'UI-088' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'UI-088' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'UI-089' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-091' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-091' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', 'レビュー') == ('執筆する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-092' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L1137 address(page) == route → '#/settings' == '#/settings'
L1138 condition in active → 'UI-092' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-093' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', 'レビュー') == ('承認する人', 'レビュー')
L1137 address(page) == route → '#/reviews' == '#/reviews'
L1138 condition in active → 'UI-093' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'ACCESS-047' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'PUB-052' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '組織') == ('閲覧する人', '組織')
L1137 address(page) == route → '#/organization' == '#/organization'
L1138 condition in active → 'ACCESS-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('管理者', '操作履歴') == ('管理者', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '操作履歴') == ('監査担当', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '操作履歴') == ('監査担当', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-063' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('監査担当', '閲覧状況') == ('監査担当', '閲覧状況')
L1137 address(page) == route → '#/activity' == '#/activity'
L1138 condition in active → 'QA-141' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-134' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'QA-133' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-055' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'UI-053' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L1137 address(page) == route → '#/documents' == '#/documents'
L1138 condition in active → 'UI-054' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '公開通知') == ('閲覧する人', '公開通知')
L1137 address(page) == route → '#/notices' == '#/notices'
L1138 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('閲覧する人', '操作履歴') == ('閲覧する人', '操作履歴')
L1137 address(page) == route → '#/activity-history' == '#/activity-history'
L1138 condition in active → 'OPS-045' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L1137 address(page) == route → '#/requests' == '#/requests'
L1138 condition in active → 'ACCESS-035' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-473' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-456' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-470' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-524' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1136 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L1137 address(page) == route → '#/workspace' == '#/workspace'
L1138 condition in active → 'PUB-462' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L1149 manifest["user"]["UI-084"]["followups"] → [['portal', 'tests/e2e/flows/search_input115.cjs', '[list-search-before-request]']]
L1150 manifest["user"]["UI-085"]["followups"] → [['portal', 'tests/e2e/flows/rule_review.cjs', '[fact-over-limit-before-request]']]
L1151 manifest["user"]["UI-086"]["followups"] → [['portal', 'tests/e2e/flows/collection_limits115.cjs', '[selection-count-no-write]']]
L1152 manifest["user"]["ACCESS-044"]["locations"] → [['writer', 'workspace', '未保存の条件で次回の公開・閲覧経路を試行する']]
L1157 ordinary.keys() | isolated.keys() == manifest["user"].keys() → {'ACCESS-001'...ESS-008', ...} == dict_keys(['A...', 'PUB-466'])
L1158 ordinary.keys().isdisjoint(isolated) → True
L1159 len(ordinary) >= 121 and len(isolated) >= 65 → (201 >= 121 and 65 >= 65)
L1160 all(row["screens"] and (row["guide"] or row.get("public_guide")) for row in ordinary.values()) → True
L1161 all(row["images"] and row["guide"] and row["cases"] for row in isolated.values()) → True
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#access-048)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [ACCESS-048](guide-traceability.md#access-048)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#pub-187)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [PUB-187](guide-traceability.md#pub-187)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#pub-188)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [PUB-188](guide-traceability.md#pub-188)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#pub-189)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [PUB-189](guide-traceability.md#pub-189)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#pub-190)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [PUB-190](guide-traceability.md#pub-190)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-187)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-187](guide-traceability.md#ui-187)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-188)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-188](guide-traceability.md#ui-188)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-189)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-189](guide-traceability.md#ui-189)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-190)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-190](guide-traceability.md#ui-190)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-191)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-191](guide-traceability.md#ui-191)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-192)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-192](guide-traceability.md#ui-192)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-193)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-193](guide-traceability.md#ui-193)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-195)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-195](guide-traceability.md#ui-195)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-196)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-196](guide-traceability.md#ui-196)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-197)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-197](guide-traceability.md#ui-197)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-198)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-198](guide-traceability.md#ui-198)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-199)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-199](guide-traceability.md#ui-199)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-200)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-200](guide-traceability.md#ui-200)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-201)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-201](guide-traceability.md#ui-201)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-202)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-202](guide-traceability.md#ui-202)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-203)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-203](guide-traceability.md#ui-203)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-204)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-204](guide-traceability.md#ui-204)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-206)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-206](guide-traceability.md#ui-206)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-207)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-207](guide-traceability.md#ui-207)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-208)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-208](guide-traceability.md#ui-208)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-209)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-209](guide-traceability.md#ui-209)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-211)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-211](guide-traceability.md#ui-211)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-212)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-212](guide-traceability.md#ui-212)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-213)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-213](guide-traceability.md#ui-213)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-214)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-214](guide-traceability.md#ui-214)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-216)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-216](guide-traceability.md#ui-216)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-217)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-217](guide-traceability.md#ui-217)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-218)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-218](guide-traceability.md#ui-218)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-220)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-220](guide-traceability.md#ui-220)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-221)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-221](guide-traceability.md#ui-221)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-222)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-222](guide-traceability.md#ui-222)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-223)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-223](guide-traceability.md#ui-223)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-224)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-224](guide-traceability.md#ui-224)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-225)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-225](guide-traceability.md#ui-225)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-226)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-226](guide-traceability.md#ui-226)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-227)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-227](guide-traceability.md#ui-227)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-228)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-228](guide-traceability.md#ui-228)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-229)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-229](guide-traceability.md#ui-229)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-230)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-230](guide-traceability.md#ui-230)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-234)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-234](guide-traceability.md#ui-234)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-235)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-235](guide-traceability.md#ui-235)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-238)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-238](guide-traceability.md#ui-238)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-239)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-239](guide-traceability.md#ui-239)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-240)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-240](guide-traceability.md#ui-240)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-244)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-244](guide-traceability.md#ui-244)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-245)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-245](guide-traceability.md#ui-245)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-247)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-247](guide-traceability.md#ui-247)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-248)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-248](guide-traceability.md#ui-248)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-253)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-253](guide-traceability.md#ui-253)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-254)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-254](guide-traceability.md#ui-254)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-255)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-255](guide-traceability.md#ui-255)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-259)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-259](guide-traceability.md#ui-259)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-260)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-260](guide-traceability.md#ui-260)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-261)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-261](guide-traceability.md#ui-261)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-262)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-262](guide-traceability.md#ui-262)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-266)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-266](guide-traceability.md#ui-266)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-272)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-272](guide-traceability.md#ui-272)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-278)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-278](guide-traceability.md#ui-278)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-280)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-280](guide-traceability.md#ui-280)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1164 f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report → '[専用索引](native-guide-traceability.md#ui-281)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1165 f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated → '## [UI-281](guide-traceability.md#ui-281)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
L1166 f"通常画面の登録 {len(ordinary)}/{len(ordinary)}条件" in report → '通常画面の登録 201/201条件' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1167 f"隔離画面の登録 {len(isolated)}/{len(isolated)}条件" in report → '隔離画面の登録 65/65条件' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1168 "- 未完了：" not in report and "本番OFF" not in report and "既定OFF" not in report → ('- 未完了：' not in '# 受入条件と役割別の...常操作ではない。 |\n'
L1169 "画面の登録網羅：登録完了" in report → '画面の登録網羅：登録完了' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1170 "実行結果と画像は未確認" in report → '実行結果と画像は未確認' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1171 all(f"### {cid}\n" in report for cid in manifest["user"]) → True
L1172 all(f"| {cid}：" in report for cid in manifest["outside"]) → True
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
L1206 MAP.is_file() → True
期待した例外 ValueError → ブラウザー試験の実行元か分割数が不一致です。
期待した例外 ValueError → 操作の実画面がありません。
L1225 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
L1254 len(condition_items(tmp_path, current, source)) == len(current) → 769 == 769
期待した例外 ValueError → 条件別の受入結果の版または登録が不一致です。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
L1327 "全ブラウザー工程成功" in report → '全ブラウザー工程成功' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1328 "画面の登録網羅：登録完了" in report → '画面の登録網羅：登録完了' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1329 "](screenshots/search.png)" in report → '](screenshots/search.png)' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1330 "受入テスト結果：合格" in report → '受入テスト結果：合格' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1331 "screenshots/guide-images/search-light-original.png" in report → 'screenshots/guide-images/search-light-original.png' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1332 "screenshots/guide-images/search-dark-marked.png" in report → 'screenshots/guide-images/search-dark-marked.png' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1333 "個別ブラウザー観測点未登録" in report → '個別ブラウザー観測点未登録' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n'
L1334 "同一実行の条件別案内観測点" in report and "実行範囲に未確認を含む通常条件：0件" in report → ('同一実行の条件別案内観測点' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 65/65条件。...質条件。 |\n| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |\n' and '実行範囲に未確認を含む通常条件：0件' in '# 受入条件と役割別の操作ガイド・画面追試\n\n全769条件：利用者向け266、画面操作対象外503。\n通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。\n隔離画面の登録 6
期待した例外 ValueError → 検査結果への対応が不正です。UI-084
期待した例外 ValueError → 受入条件が未実行または不合格です。UI-084
期待した例外 ValueError → 完了していないブラウザー試験があります。
```
