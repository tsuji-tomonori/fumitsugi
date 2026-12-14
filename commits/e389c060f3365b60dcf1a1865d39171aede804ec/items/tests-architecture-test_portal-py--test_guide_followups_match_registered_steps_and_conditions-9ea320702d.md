# 役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。

検査項目 `tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L158 actual.keys() == followups.keys() → dict_keys(['s...rg-transfer']) == dict_keys(['s...rg-transfer'])
L160 actual[key] == (role, page) → ('閲覧する人', '文書') == ('閲覧する人', '文書')
L161 address(page) == route → '#/documents' == '#/documents'
L162 condition in active → 'KNOW-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('閲覧する人', '質問') == ('閲覧する人', '質問')
L161 address(page) == route → '#/questions' == '#/questions'
L162 condition in active → 'KNOW-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('閲覧する人', '閲覧申請') == ('閲覧する人', '閲覧申請')
L161 address(page) == route → '#/requests' == '#/requests'
L162 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('閲覧する人', '操作履歴') == ('閲覧する人', '操作履歴')
L161 address(page) == route → '#/activity-history' == '#/activity-history'
L162 condition in active → 'OPS-030' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L161 address(page) == route → '#/workspace' == '#/workspace'
L162 condition in active → 'UI-001' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('執筆する人', '編集・承認') == ('執筆する人', '編集・承認')
L161 address(page) == route → '#/workspace' == '#/workspace'
L162 condition in active → 'PUB-033' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('執筆する人', '公開通知') == ('執筆する人', '公開通知')
L161 address(page) == route → '#/notices' == '#/notices'
L162 condition in active → 'PUB-040' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('承認する人', '編集・承認') == ('承認する人', '編集・承認')
L161 address(page) == route → '#/workspace' == '#/workspace'
L162 condition in active → 'PUB-003' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('承認する人', '閲覧申請') == ('承認する人', '閲覧申請')
L161 address(page) == route → '#/requests' == '#/requests'
L162 condition in active → 'ACCESS-008' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('管理者', 'メタデータ・承認設定') == ('管理者', 'メタデータ・承認設定')
L161 address(page) == route → '#/settings' == '#/settings'
L162 condition in active → 'ACCESS-004' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L161 address(page) == route → '#/organization' == '#/organization'
L162 condition in active → 'ACCESS-006' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
L160 actual[key] == (role, page) → ('管理者', '組織') == ('管理者', '組織')
L161 address(page) == route → '#/organization' == '#/organization'
L162 condition in active → 'ACCESS-027' in {'ACCESS-001', 'ACCESS-002', 'ACCESS-003', 'ACCESS-004', 'ACCESS-005', 'ACCESS-006', ...}
```
