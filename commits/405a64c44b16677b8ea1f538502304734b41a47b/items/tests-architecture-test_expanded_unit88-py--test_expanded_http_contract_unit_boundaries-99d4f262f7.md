# 公開HTTP全経路の独立入力台帳、拒否の対応先、未実測応答の表示を別々に照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1366 len(routes) == 59 → 59 == 59
L1367 routes["GET", "/api/documents/{key}/versions/{revision}"] is None → None is None
L1368 len(body_contract.SAMPLES) == 23 → 23 == 23
L1416 len(expected_schemas) == 54 → 54 == 54
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1437 len(requests) == 27 and len(roots) == 23 → (27 == 27 and 23 == 23)
L1438 roots == body_contract.SAMPLES.keys() → {'AccessVote'...ocument', ...} == dict_keys(['P...'Evaluation'])
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1422 ref.startswith("#/components/schemas/") → True
L1446 reached == expected_schemas → {'AccessVote'..., 'Axis', ...} == {'AccessVote'..., 'Axis', ...}
L1447 body_contract.reachable_schemas(schemas) == expected_schemas → {'AccessVote'..., 'Axis', ...} == {'AccessVote'..., 'Axis', ...}
L1448 body_contract.SCHEMA_DIGESTS.keys() == expected_schemas → dict_keys(['O..., 'Workbook']) == {'AccessVote'..., 'Axis', ...}
L1449 len(cases) == len({case.key for case in cases}) == 572 → 572 == 572
L1450 routes["POST", "/api/documents/{key}/revisions"] == "Revision" → 'Revision' == 'Revision'
L1451 routes["PUT", "/api/documents/{key}/personal-draft"] == "PersonalDraft" → 'PersonalDraft' == 'PersonalDraft'
L1452 routes["GET", "/api/profile"] is None → None is None
L1453 not request_contract.DECLARED_ONLY_404.keys() & set(request_contract.MISSING_TARGETS) → not (dict_keys([('GET', '/api/me'), ('GET', '/api/profile'), ('PUT', '/api/profile'), ('GET', '/api/metadata'), ('PUT', '/a...it-records'), ('POST', '/api/audit-export'), ('GET', '/api/messages'), ('GET', '/api/notices'), ('GET', '/api/rules')]) & {('GET', '/api/documents/{key}/audit'), ('GET', '/api/documents/{key}/metrics'), ('GET', '/api/documents/{key}/persona.../api/documents/{key}/versions')
L1454 len(request_contract.DECLARED_ONLY_404) == 24 → 24 == 24
L1455 request_contract.DEPENDENCY_503 == {("GET", "/api/profile"), ("POST", "/api/invitations")} → {('GET', '/ap...invitations')} == {('GET', '/ap...invitations')}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0, 'name': '氏名', 'display_name': '表示名'} and {'display_name', 'name'} == {'display_name', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid', 'name': '氏名', 'display_name': '表示名'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0', 'name': '氏名', 'display_name': '表示名'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True, 'name': '氏名', 'display_name': '表示名'} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False, 'name': '氏名', 'display_name': '表示名'} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5, 'name': '氏名', 'display_name': '表示名'} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}, 'name': '氏名', 'display_name': '表示名'} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': [], 'name': '氏名', 'display_name': '表示名'} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('name' in {'expected': 0, 'name': '氏名', 'display_name': '表示名'} and {'display_name', 'expected'} == {'display_name', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ..._name': '表示名'} == {'expected': ..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'expected': 0, 'name': '', 'display_name': '表示名'} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ..._name': '表示名'} == {'expected': ..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'expected': 0, 'name': ' \t\n', 'display_name': '表示名'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ..._name': '表示名'} == {'expected': ..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'expected': 0, 'name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'display_name': '表示名'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ..._name': '表示名'} == {'expected': ..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'expected': 0, 'name': {'unexpected': True}, 'display_name': '表示名'} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ..._name': '表示名'} == {'expected': ..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('display_name' in {'expected': 0, 'name': '氏名', 'display_name': '表示名'} and {'expected', 'name'} == {'expected', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0, 'name': '氏名'} == {'expected': 0, 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'expected': 0, 'name': '氏名', 'display_name': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0, 'name': '氏名'} == {'expected': 0, 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'expected': 0, 'name': '氏名', 'display_name': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0, 'name': '氏名'} == {'expected': 0, 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'expected': 0, 'name': '氏名', 'display_name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0, 'name': '氏名'} == {'expected': 0, 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'expected': 0, 'name': '氏名', 'display_name': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'display_nam...cted', 'name'} == {'display_nam...cted', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0, 'name': '氏名'} == {'expected': 0, 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'label'] == ['body', 'label']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('label' in {'label': '属性', 'visibility': '全員'} and {'visibility'} == {'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'visibility': '全員'} == {'visibility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'label'] == ['body', 'label']
L1467 case.field in body and body[case.field] == case.invalid.value → ('label' in {'label': '', 'visibility': '全員'} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'label', 'visibility'} == {'label', 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'visibility': '全員'} == {'visibility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'label'] == ['body', 'label']
L1467 case.field in body and body[case.field] == case.invalid.value → ('label' in {'label': ' \t\n', 'visibility': '全員'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'label', 'visibility'} == {'label', 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'visibility': '全員'} == {'visibility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'label'] == ['body', 'label']
L1467 case.field in body and body[case.field] == case.invalid.value → ('label' in {'label': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'visibility': '全員'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'label', 'visibility'} == {'label', 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'visibility': '全員'} == {'visibility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'label'] == ['body', 'label']
L1467 case.field in body and body[case.field] == case.invalid.value → ('label' in {'label': {'unexpected': True}, 'visibility': '全員'} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'label', 'visibility'} == {'label', 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'visibility': '全員'} == {'visibility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'visibility'] == ['body', 'visibility']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('visibility' in {'label': '属性', 'visibility': '全員'} and {'label'} == {'label'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性'} == {'label': '属性'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'visibility'] == ['body', 'visibility']
L1467 case.field in body and body[case.field] == case.invalid.value → ('visibility' in {'label': '属性', 'visibility': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'label', 'visibility'} == {'label', 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性'} == {'label': '属性'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'label': '属性', 'visibility': '全員', 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ... 'visibility'} == {'expected', ... 'visibility'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'label': '属性...bility': '全員'} == {'label': '属性...bility': '全員'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'auto_values': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'auto_values'} == {'auto_values'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'auto_values': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'auto_values'} == {'auto_values'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'auto_values': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'auto_values'} == {'auto_values'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'auto_values': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'auto_values'} == {'auto_values'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'steps'} == {'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'access_steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps'} == {'access_steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0, 'accept': True} and {'accept'} == {'accept'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid', 'accept': True} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0', 'accept': True} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True, 'accept': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False, 'accept': True} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5, 'accept': True} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}, 'accept': True} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': [], 'accept': True} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'expected': 0, 'accept': True, 'stage_id': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'stage_id'} == {'accept', 'e...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'expected': 0, 'accept': True, 'stage_id': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'stage_id'} == {'accept', 'e...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'expected': 0, 'accept': True, 'stage_id': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'stage_id'} == {'accept', 'e...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'expected': 0, 'accept': True, 'stage_id': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'stage_id'} == {'accept', 'e...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'accept'] == ['body', 'accept']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('accept' in {'expected': 0, 'accept': True} and {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'accept'] == ['body', 'accept']
L1467 case.field in body and body[case.field] == case.invalid.value → ('accept' in {'expected': 0, 'accept': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'expected'} == {'accept', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'expected': 0, 'accept': True, 'reason': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...ed', 'reason'} == {'accept', 'e...ed', 'reason'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'expected': 0, 'accept': True, 'reason': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...ed', 'reason'} == {'accept', 'e...ed', 'reason'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'expected': 0, 'accept': True, 'reason': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...ed', 'reason'} == {'accept', 'e...ed', 'reason'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'expected': 0, 'accept': True, 'reason': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...ed', 'reason'} == {'accept', 'e...ed', 'reason'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...accept': True} == {'expected': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('name' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'kind', 'leaders'} == {'kind', 'leaders'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': '', 'kind': '部署', 'leaders': ['contract']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': ' \t\n', 'kind': '部署', 'leaders': ['contract']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'kind': '部署', 'leaders': ['contract']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': {'unexpected': True}, 'kind': '部署', 'leaders': ['contract']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('kind' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'leaders', 'name'} == {'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': '', 'leaders': ['contract']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': ' \t\n', 'leaders': ['contract']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'leaders': ['contract']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': {'unexpected': True}, 'leaders': ['contract']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'kind', 'name'} == {'kind', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['contract', 'contract', 'contract', 'contract', 'contract', 'contract', ...]} and ['contract', ...ontract', ...] == ['contract', ...ontract', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': ['contract', 'contract', 'contract', 'contract', 'contract', 'contract', ...]} and ['contract', ...ontract', ...] == ['contract', ...ontract', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('action' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and {'target'} == {'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...aaaaaaaaaaaa'} == {'target': 'a...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1467 case.field in body and body[case.field] == case.invalid.value → ('action' in {'action': 'invalid', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'target'} == {'action', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...aaaaaaaaaaaa'} == {'target': 'a...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('target' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and {'action'} == {'action'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削除'} == {'action': '削除'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'action': '削除', 'target': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'target'} == {'action', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削除'} == {'action': '削除'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'action': '削除', 'target': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'target'} == {'action', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削除'} == {'action': '削除'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'action': '削除', 'target': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'target'} == {'action', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削除'} == {'action': '削除'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'action': '削除', 'target': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'target'} == {'action', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削除'} == {'action': '削除'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'parent': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'parent', 'target'} == {'action', 'parent', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削...aaaaaaaaaaaa'} == {'action': '削...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'parent': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'parent', 'target'} == {'action', 'parent', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削...aaaaaaaaaaaa'} == {'action': '削...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'parent': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'parent', 'target'} == {'action', 'parent', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削...aaaaaaaaaaaa'} == {'action': '削...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'parent': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'parent', 'target'} == {'action', 'parent', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '削...aaaaaaaaaaaa'} == {'action': '削...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('change' in {'change': {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}, 'receipt': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and {'receipt'} == {'receipt'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'receipt': '...aaaaaaaaaaaa'} == {'receipt': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'change': 'invalid', 'receipt': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'change', 'receipt'} == {'change', 'receipt'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'receipt': '...aaaaaaaaaaaa'} == {'receipt': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('receipt' in {'change': {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}, 'receipt': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and {'change'} == {'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'change': {'...aaaaaaaaaaa'}} == {'change': {'...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1467 case.field in body and body[case.field] == case.invalid.value → ('receipt' in {'change': {'action': '削除', 'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}, 'receipt': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'change', 'receipt'} == {'change', 'receipt'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'change': {'...aaaaaaaaaaa'}} == {'change': {'...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'email'] == ['body', 'email']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('email' in {'email': '[非表示]', 'name': '氏名', 'display_name': '表示名'} and {'display_name', 'name'} == {'display_name', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'email'] == ['body', 'email']
L1467 case.field in body and body[case.field] == case.invalid.value → ('email' in {'email': 'not-an-address', 'name': '氏名', 'display_name': '表示名'} and 'not-an-address' == 'not-an-address'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'email'] == ['body', 'email']
L1467 case.field in body and body[case.field] == case.invalid.value → ('email' in {'email': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@x.y', 'name': '氏名', 'display_name': '表示名'} and 'aaaaaaaaaaaa...aaaaaaaaa@x.y' == 'aaaaaaaaaaaa...aaaaaaaaa@x.y'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '氏名'..._name': '表示名'} == {'name': '氏名'..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('name' in {'email': '[非表示]', 'name': '氏名', 'display_name': '表示名'} and {'display_name', 'email'} == {'display_name', 'email'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy..._name': '表示名'} == {'email': 'sy..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'email': '[非表示]', 'name': '', 'display_name': '表示名'} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy..._name': '表示名'} == {'email': 'sy..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'email': '[非表示]', 'name': ' \t\n', 'display_name': '表示名'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy..._name': '表示名'} == {'email': 'sy..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'email': '[非表示]', 'name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'display_name': '表示名'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy..._name': '表示名'} == {'email': 'sy..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'email': '[非表示]', 'name': {'unexpected': True}, 'display_name': '表示名'} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy..._name': '表示名'} == {'email': 'sy..._name': '表示名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('display_name' in {'email': '[非表示]', 'name': '氏名', 'display_name': '表示名'} and {'email', 'name'} == {'email', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy... 'name': '氏名'} == {'email': 'sy... 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'email': '[非表示]', 'name': '氏名', 'display_name': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy... 'name': '氏名'} == {'email': 'sy... 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'email': '[非表示]', 'name': '氏名', 'display_name': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy... 'name': '氏名'} == {'email': 'sy... 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'email': '[非表示]', 'name': '氏名', 'display_name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy... 'name': '氏名'} == {'email': 'sy... 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'display_name'] == ['body', 'display_name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('display_name' in {'email': '[非表示]', 'name': '氏名', 'display_name': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'display_nam...mail', 'name'} == {'display_nam...mail', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'email': 'sy... 'name': '氏名'} == {'email': 'sy... 'name': '氏名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'auto_values': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'auto_values...ders', 'name'} == {'auto_values...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...ame', 'steps'} == {'kind', 'lea...ame', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'access_steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_step...ders', 'name'} == {'access_step...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ders', 'name'} == {'expected', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('name' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'kind', 'leaders'} == {'kind', 'leaders'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': '', 'kind': '部署', 'leaders': ['contract']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': ' \t\n', 'kind': '部署', 'leaders': ['contract']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'kind': '部署', 'leaders': ['contract']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'name'] == ['body', 'name']
L1467 case.field in body and body[case.field] == case.invalid.value → ('name' in {'name': {'unexpected': True}, 'kind': '部署', 'leaders': ['contract']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'kind': '部署'... ['contract']} == {'kind': '部署'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('kind' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'leaders', 'name'} == {'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': '', 'leaders': ['contract']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': ' \t\n', 'leaders': ['contract']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'leaders': ['contract']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'kind'] == ['body', 'kind']
L1467 case.field in body and body[case.field] == case.invalid.value → ('kind' in {'name': '合成', 'kind': {'unexpected': True}, 'leaders': ['contract']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'parent'] == ['body', 'parent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('parent' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'parent': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...me', 'parent'} == {'kind', 'lea...me', 'parent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'aliases'] == ['body', 'aliases']
L1467 case.field in body and body[case.field] == case.invalid.value → ('aliases' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'aliases': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'aliases', '...ders', 'name'} == {'aliases', '...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'keywords'] == ['body', 'keywords']
L1467 case.field in body and body[case.field] == case.invalid.value → ('keywords' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'keywords': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'keywords', ...ders', 'name'} == {'keywords', ...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'exclusions'] == ['body', 'exclusions']
L1467 case.field in body and body[case.field] == case.invalid.value → ('exclusions' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'exclusions': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'exclusions'...ders', 'name'} == {'exclusions'...ders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['contract']} and {'kind', 'name'} == {'kind', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['contract', 'contract', 'contract', 'contract', 'contract', 'contract', ...]} and ['contract', ...ontract', ...] == ['contract', ...ontract', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'leaders'] == ['body', 'leaders']
L1467 case.field in body and body[case.field] == case.invalid.value → ('leaders' in {'name': '合成', 'kind': '部署', 'leaders': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'leaders', 'name'} == {'kind', 'leaders', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成', 'kind': '部署'} == {'name': '合成', 'kind': '部署'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': ['contract', 'contract', 'contract', 'contract', 'contract', 'contract', ...]} and ['contract', ...ontract', ...] == ['contract', ...ontract', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'members'] == ['body', 'members']
L1467 case.field in body and body[case.field] == case.invalid.value → ('members' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'members': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...bers', 'name'} == {'kind', 'lea...bers', 'name'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'name': '合成', 'kind': '部署', 'leaders': ['contract'], 'viewers': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'kind', 'lea...e', 'viewers'} == {'kind', 'lea...e', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'name': '合成'... ['contract']} == {'name': '合成'... ['contract']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('project' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'request_access'] == ['body', 'request_access']
L1467 case.field in body and body[case.field] == case.invalid.value → ('request_access' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'request_access': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'request_access'} == {'project', 'request_access'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'auto_values'] == ['body', 'auto_values']
L1467 case.field in body and body[case.field] == case.invalid.value → ('auto_values' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'auto_values': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'auto_values', 'project'} == {'auto_values', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'steps'] == ['body', 'steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'project', 'steps'} == {'project', 'steps'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaa', 'assignee': 'admin'}]} and [{'id': 'aaaa...ee': 'admin'}] == [{'id': 'aaaa...ee': 'admin'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': '字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}]} and [{'id': 's1',...字字字字字字字字字字字'}] == [{'id': 's1',...字字字字字字字字字字字'}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': 'admin', 'when_any': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'access_steps'] == ['body', 'access_steps']
L1467 case.field in body and body[case.field] == case.invalid.value → ('access_steps' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'access_steps': [{'id': 's1', 'assignee': 'admin', 'after': ['item', 'item', 'item', 'item', 'item', 'item', ...]}]} and [{'id': 's1',...'item', ...]}] == [{'id': 's1',...'item', ...]}]
L1468 set(body) == set(reference) | {case.field} → {'access_steps', 'project'} == {'access_steps', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', 'project'} == {'expected', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('project' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'project'} == {'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'request_access'] == ['body', 'request_access']
L1467 case.field in body and body[case.field] == case.invalid.value → ('request_access' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'request_access': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'request_access'} == {'project', 'request_access'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'viewers'] == ['body', 'viewers']
L1467 case.field in body and body[case.field] == case.invalid.value → ('viewers' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'viewers': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'project', 'viewers'} == {'project', 'viewers'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...aaaaaaaaaaaa'} == {'project': '...aaaaaaaaaaaa'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'applicant'] == ['body', 'applicant']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('applicant' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and {'settings'} == {'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'settings': ...aaaaaaaaaaa'}} == {'settings': ...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'applicant'] == ['body', 'applicant']
L1467 case.field in body and body[case.field] == case.invalid.value → ('applicant' in {'applicant': '', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'settings': ...aaaaaaaaaaa'}} == {'settings': ...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'applicant'] == ['body', 'applicant']
L1467 case.field in body and body[case.field] == case.invalid.value → ('applicant' in {'applicant': ' \t\n', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'settings': ...aaaaaaaaaaa'}} == {'settings': ...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'applicant'] == ['body', 'applicant']
L1467 case.field in body and body[case.field] == case.invalid.value → ('applicant' in {'applicant': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'settings': ...aaaaaaaaaaa'}} == {'settings': ...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'applicant'] == ['body', 'applicant']
L1467 case.field in body and body[case.field] == case.invalid.value → ('applicant' in {'applicant': {'unexpected': True}, 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'settings': ...aaaaaaaaaaa'}} == {'settings': ...aaaaaaaaaaa'}}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and {'applicant'} == {'applicant'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 'invalid'}} and {'project': '...d': 'invalid'} == {'project': '...d': 'invalid'}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': '0'}} and {'project': '...xpected': '0'} == {'project': '...xpected': '0'}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': True}} and {'project': '...pected': True} == {'project': '...pected': True}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': False}} and {'project': '...ected': False} == {'project': '...ected': False}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': 0.5}} and {'project': '...xpected': 0.5} == {'project': '...xpected': 0.5}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': {}}} and {'project': '...expected': {}} == {'project': '...expected': {}}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'settings'] == ['body', 'settings']
L1467 case.field in body and body[case.field] == case.invalid.value → ('settings' in {'applicant': 'contract', 'settings': {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expected': []}} and {'project': '...expected': []} == {'project': '...expected': []}
L1468 set(body) == set(reference) | {case.field} → {'applicant', 'settings'} == {'applicant', 'settings'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'applicant': 'contract'} == {'applicant': 'contract'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('action' in {'action': '追加', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'} and {'revision'} == {'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...bbbbbbbbbbbb'} == {'revision': ...bbbbbbbbbbbb'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1467 case.field in body and body[case.field] == case.invalid.value → ('action' in {'action': 'invalid', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...bbbbbbbbbbbb'} == {'revision': ...bbbbbbbbbbbb'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('revision' in {'action': '追加', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'} and {'action'} == {'action'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '追加'} == {'action': '追加'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': '追加', 'revision': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '追加'} == {'action': '追加'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': '追加', 'revision': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '追加'} == {'action': '追加'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': '追加', 'revision': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '追加'} == {'action': '追加'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': '追加', 'revision': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '追加'} == {'action': '追加'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('action' in {'action': 'open'} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1467 case.field in body and body[case.field] == case.invalid.value → ('action' in {'action': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action'} == {'action'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'action': 'open', 'generation': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'action', 'generation'} == {'action', 'generation'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': 'gggggggggggggggggggggggggggggggg'} and 'gggggggggggg...ggggggggggggg' == 'gggggggggggg...ggggggggggggg'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA'} and 'AAAAAAAAAAAA...AAAAAAAAAAAAA' == 'AAAAAAAAAAAA...AAAAAAAAAAAAA'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': ' aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and ' aaaaaaaaaaa...aaaaaaaaaaaaa' == ' aaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': 1} and 1 == 1)
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'action': 'open', 'revision': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'action', 'revision'} == {'action', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': 'gggggggggggggggggggggggggggggggg'} and 'gggggggggggg...ggggggggggggg' == 'gggggggggggg...ggggggggggggg'
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA'} and 'AAAAAAAAAAAA...AAAAAAAAAAAAA' == 'AAAAAAAAAAAA...AAAAAAAAAAAAA'
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': ' aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'} and ' aaaaaaaaaaa...aaaaaaaaaaaaa' == ' aaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': 1} and 1 == 1)
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'action': 'open', 'retry_id': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'action', 'retry_id'} == {'action', 'retry_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'source'] == ['body', 'source']
L1467 case.field in body and body[case.field] == case.invalid.value → ('source' in {'action': 'open', 'source': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'source'} == {'action', 'source'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'source'] == ['body', 'source']
L1467 case.field in body and body[case.field] == case.invalid.value → ('source' in {'action': 'open', 'source': {'name': '../文書.docx'}} and {'name': '../文書.docx'} == {'name': '../文書.docx'}
L1468 set(body) == set(reference) | {case.field} → {'action', 'source'} == {'action', 'source'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'source'] == ['body', 'source']
L1467 case.field in body and body[case.field] == case.invalid.value → ('source' in {'action': 'open', 'source': {'fingerprint': 'GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG'}} and {'fingerprint...GGGGGGGGGGGG'} == {'fingerprint...GGGGGGGGGGGG'}
L1468 set(body) == set(reference) | {case.field} → {'action', 'source'} == {'action', 'source'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'source'] == ['body', 'source']
L1467 case.field in body and body[case.field] == case.invalid.value → ('source' in {'action': 'open', 'source': {'data': True}} and {'data': True} == {'data': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'source'} == {'action', 'source'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': {'target': ' '}} and {'target': ' '} == {'target': ' '}
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': {'value': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'}} and {'value': '字字...字字字字字字字字字字字字'} == {'value': '字字...字字字字字字字字字字字字'}
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': {'options': {'0': 'x', '1': 'x', '2': 'x', '3': 'x', ...}}} and {'options': {...3': 'x', ...}} == {'options': {...3': 'x', ...}}
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': {'options': {'rule': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}}} and {'options': {...xxxxxxxxxxx'}} == {'options': {...xxxxxxxxxxx'}}
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'change'] == ['body', 'change']
L1467 case.field in body and body[case.field] == case.invalid.value → ('change' in {'action': 'open', 'change': {'unknown': 'x'}} and {'unknown': 'x'} == {'unknown': 'x'}
L1468 set(body) == set(reference) | {case.field} → {'action', 'change'} == {'action', 'change'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sheet'] == ['body', 'sheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sheet' in {'action': 'open', 'sheet': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'sheet'} == {'action', 'sheet'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sheet'] == ['body', 'sheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sheet' in {'action': 'open', 'sheet': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'sheet'} == {'action', 'sheet'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sheet'] == ['body', 'sheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sheet' in {'action': 'open', 'sheet': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'sheet'} == {'action', 'sheet'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sheet'] == ['body', 'sheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sheet' in {'action': 'open', 'sheet': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'sheet'} == {'action', 'sheet'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'area'] == ['body', 'area']
L1467 case.field in body and body[case.field] == case.invalid.value → ('area' in {'action': 'open', 'area': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'area'} == {'action', 'area'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'area'] == ['body', 'area']
L1467 case.field in body and body[case.field] == case.invalid.value → ('area' in {'action': 'open', 'area': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'area'} == {'action', 'area'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'area'] == ['body', 'area']
L1467 case.field in body and body[case.field] == case.invalid.value → ('area' in {'action': 'open', 'area': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'area'} == {'action', 'area'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'area'] == ['body', 'area']
L1467 case.field in body and body[case.field] == case.invalid.value → ('area' in {'action': 'open', 'area': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'area'} == {'action', 'area'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'format'] == ['body', 'format']
L1467 case.field in body and body[case.field] == case.invalid.value → ('format' in {'action': 'open', 'format': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'format'} == {'action', 'format'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'mode'] == ['body', 'mode']
L1467 case.field in body and body[case.field] == case.invalid.value → ('mode' in {'action': 'open', 'mode': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'mode'} == {'action', 'mode'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'consent'] == ['body', 'consent']
L1467 case.field in body and body[case.field] == case.invalid.value → ('consent' in {'action': 'open', 'consent': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'consent'} == {'action', 'consent'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': 'open'} == {'action': 'open'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'office'] == ['body', 'office']
L1467 case.field in body and body[case.field] == case.invalid.value → ('office' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'office': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'office'] == ['body', 'office']
L1467 case.field in body and body[case.field] == case.invalid.value → ('office' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'office': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'office'] == ['body', 'office']
L1467 case.field in body and body[case.field] == case.invalid.value → ('office' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'office': {'receipt': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}} and {'receipt': '...aaaaaaaaaaaa'} == {'receipt': '...aaaaaaaaaaaa'}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'office'] == ['body', 'office']
L1467 case.field in body and body[case.field] == case.invalid.value → ('office' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'office': {'consent': 1}} and {'consent': 1} == {'consent': 1}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'office'] == ['body', 'office']
L1467 case.field in body and body[case.field] == case.invalid.value → ('office' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'office': {'generation': True}} and {'generation': True} == {'generation': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('title' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and {'expected', 'sections'} == {'expected', 'sections'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...text': '本文'}]} == {'expected': ...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': '', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...text': '本文'}]} == {'expected': ...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': ' \t\n', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...text': '本文'}]} == {'expected': ...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...text': '本文'}]} == {'expected': ...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': {'unexpected': True}, 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...text': '本文'}]} == {'expected': ...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and {'sections', 'title'} == {'sections', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': 'invalid', 'sections': [{'heading': '節', 'text': '本文'}]} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': '0', 'sections': [{'heading': '節', 'text': '本文'}]} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': True, 'sections': [{'heading': '節', 'text': '本文'}]} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': False, 'sections': [{'heading': '節', 'text': '本文'}]} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': 0.5, 'sections': [{'heading': '節', 'text': '本文'}]} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': {}, 'sections': [{'heading': '節', 'text': '本文'}]} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'expected': [], 'sections': [{'heading': '節', 'text': '本文'}]} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'reason': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'reason': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'reason': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'reason': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'metadata': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'metadata': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'metadata': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'metadata': [' ']} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('sections' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}]} and {'expected', 'title'} == {'expected', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sections' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}, {'heading': '節', 'text': '本文'}, {'heading'...', 'text': '本文'}, {'heading': '節', 'text': '本文'}, {'heading': '節', 'text': '本文'}, {'heading': '節', 'text': '本文'}, ...]} and [{'heading': ...': '本文'}, ...] == [{'heading': ...': '本文'}, ...]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sections' in {'title': '題名', 'expected': 0, 'sections': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sections' in {'title': '題名', 'expected': 0, 'sections': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sections' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'text': '本文'}]} and [{'heading': ...'text': '本文'}] == [{'heading': ...'text': '本文'}]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'sections'] == ['body', 'sections']
L1467 case.field in body and body[case.field] == case.invalid.value → ('sections' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}]} and [{'heading': ...aaaaaaaaaaa'}] == [{'heading': ...aaaaaaaaaaa'}]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'expected': 0} == {'title': '題名', 'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected_route'] == ['body', 'expected_route']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected_route' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'expected_route': ['admin', 'admin', 'admin', 'admin', 'admin', 'admin', ...]} and ['admin', 'ad... 'admin', ...] == ['admin', 'ad... 'admin', ...]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected_route'] == ['body', 'expected_route']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected_route' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'expected_route': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ons', 'title'} == {'expected', ...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'spreadsheet'] == ['body', 'spreadsheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('spreadsheet' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'spreadsheet': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...eet', 'title'} == {'expected', ...eet', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'attachments': [{'name': 'file.txt', 'dat...j'}, {'name': 'file.txt', 'data': 'YWJj'}, {'name': 'file.txt', 'data': 'YWJj'}, {'name': 'file.txt', 'data': 'YWJj'}]} and [{'name': 'fi...ata': 'YWJj'}] == [{'name': 'fi...ata': 'YWJj'}]
L1468 set(body) == set(reference) | {case.field} → {'attachments...ons', 'title'} == {'attachments...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'attachments': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'attachments...ons', 'title'} == {'attachments...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'attachments': [{'name': '../file.txt', 'data': 'YWJj'}]} and [{'name': '.....ata': 'YWJj'}] == [{'name': '.....ata': 'YWJj'}]
L1468 set(body) == set(reference) | {case.field} → {'attachments...ons', 'title'} == {'attachments...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'cover_attachment'] == ['body', 'cover_attachment']
L1467 case.field in body and body[case.field] == case.invalid.value → ('cover_attachment' in {'title': '題名', 'expected': 0, 'sections': [{'heading': '節', 'text': '本文'}], 'cover_attachment': '../file.txt'} and '../file.txt' == '../file.txt'
L1468 set(body) == set(reference) | {case.field} → {'cover_attac...ons', 'title'} == {'cover_attac...ons', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...text': '本文'}]} == {'title': '題名...text': '本文'}]}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'expected': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'accept', 'e...', 'revision'} == {'accept', 'e...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'stage_id': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'stage_id'} == {'accept', 'r...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'stage_id': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'stage_id'} == {'accept', 'r...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'stage_id': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'stage_id'} == {'accept', 'r...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'stage_id'] == ['body', 'stage_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('stage_id' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'stage_id': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'stage_id'} == {'accept', 'r...', 'stage_id'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'accept'] == ['body', 'accept']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('accept' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True} and {'revision'} == {'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...bbbbbbbbbbbb'} == {'revision': ...bbbbbbbbbbbb'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'accept'] == ['body', 'accept']
L1467 case.field in body and body[case.field] == case.invalid.value → ('accept' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'revision'} == {'accept', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...bbbbbbbbbbbb'} == {'revision': ...bbbbbbbbbbbb'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'reason': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'revision'} == {'accept', 'r...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'reason': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'revision'} == {'accept', 'r...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'reason': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'revision'} == {'accept', 'r...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True, 'reason': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'r...', 'revision'} == {'accept', 'r...', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'revision': ...accept': True} == {'revision': ...accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('revision' in {'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'accept': True} and {'accept'} == {'accept'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'revision': '', 'accept': True} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'accept', 'revision'} == {'accept', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'revision': ' \t\n', 'accept': True} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'revision'} == {'accept', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'revision': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'accept': True} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'accept', 'revision'} == {'accept', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'revision'] == ['body', 'revision']
L1467 case.field in body and body[case.field] == case.invalid.value → ('revision' in {'revision': {'unexpected': True}, 'accept': True} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'accept', 'revision'} == {'accept', 'revision'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'accept': True} == {'accept': True}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0, 'action': '引受'} and {'action'} == {'action'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid', 'action': '引受'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0', 'action': '引受'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True, 'action': '引受'} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False, 'action': '引受'} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5, 'action': '引受'} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}, 'action': '引受'} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': [], 'action': '引受'} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '引受'} == {'action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('action' in {'expected': 0, 'action': '引受'} and {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1467 case.field in body and body[case.field] == case.invalid.value → ('action' in {'expected': 0, 'action': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'answer'] == ['body', 'answer']
L1467 case.field in body and body[case.field] == case.invalid.value → ('answer' in {'expected': 0, 'action': '引受', 'answer': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'action', 'a...', 'expected'} == {'action', 'a...', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...action': '引受'} == {'expected': ...action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'answer'] == ['body', 'answer']
L1467 case.field in body and body[case.field] == case.invalid.value → ('answer' in {'expected': 0, 'action': '引受', 'answer': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'action', 'a...', 'expected'} == {'action', 'a...', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...action': '引受'} == {'expected': ...action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'answer'] == ['body', 'answer']
L1467 case.field in body and body[case.field] == case.invalid.value → ('answer' in {'expected': 0, 'action': '引受', 'answer': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'action', 'a...', 'expected'} == {'action', 'a...', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...action': '引受'} == {'expected': ...action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'answer'] == ['body', 'answer']
L1467 case.field in body and body[case.field] == case.invalid.value → ('answer' in {'expected': 0, 'action': '引受', 'answer': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'action', 'a...', 'expected'} == {'action', 'a...', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': ...action': '引受'} == {'expected': ...action': '引受'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('query' in {'query': '検索'} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('query' in {'query': '質問'} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'query'] == ['body', 'query']
L1467 case.field in body and body[case.field] == case.invalid.value → ('query' in {'query': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'query'} == {'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'document'] == ['body', 'document']
L1467 case.field in body and body[case.field] == case.invalid.value → ('document' in {'query': '質問', 'document': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'document', 'query'} == {'document', 'query'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'query': '質問'} == {'query': '質問'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('title' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0} and {'expected', ...tion', 'text'} == {'expected', ...tion', 'text'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'text': '本文'...eneration': 0} == {'text': '本文'...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': '', 'text': '本文', 'expected': 0, 'generation': 0} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'text': '本文'...eneration': 0} == {'text': '本文'...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': ' \t\n', 'text': '本文', 'expected': 0, 'generation': 0} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'text': '本文'...eneration': 0} == {'text': '本文'...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'text': '本文', 'expected': 0, 'generation': 0} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'text': '本文'...eneration': 0} == {'text': '本文'...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'title': {'unexpected': True}, 'text': '本文', 'expected': 0, 'generation': 0} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'text': '本文'...eneration': 0} == {'text': '本文'...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'text'] == ['body', 'text']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('text' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0} and {'expected', ...ion', 'title'} == {'expected', ...ion', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'text'] == ['body', 'text']
L1467 case.field in body and body[case.field] == case.invalid.value → ('text' in {'title': '題名', 'text': '', 'expected': 0, 'generation': 0} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'text'] == ['body', 'text']
L1467 case.field in body and body[case.field] == case.invalid.value → ('text' in {'title': '題名', 'text': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'expected': 0, 'generation': 0} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'text'] == ['body', 'text']
L1467 case.field in body and body[case.field] == case.invalid.value → ('text' in {'title': '題名', 'text': {'unexpected': True}, 'expected': 0, 'generation': 0} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0} and {'generation'...ext', 'title'} == {'generation'...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': 'invalid', 'generation': 0} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': '0', 'generation': 0} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': True, 'generation': 0} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': False, 'generation': 0} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': 0.5, 'generation': 0} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': {}, 'generation': 0} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'title': '題名', 'text': '本文', 'expected': [], 'generation': 0} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0} and {'expected', 'text', 'title'} == {'expected', 'text', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': '0'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': True} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': False} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0.5} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': {}} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'generation'] == ['body', 'generation']
L1467 case.field in body and body[case.field] == case.invalid.value → ('generation' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...'expected': 0} == {'title': '題名...'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'gggggggggggg...ggggggggggggg' == 'gggggggggggg...ggggggggggggg'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'AAAAAAAAAAAA...AAAAAAAAAAAAA' == 'AAAAAAAAAAAA...AAAAAAAAAAAAA'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and ' aaaaaaaaaaa...aaaaaaaaaaaaa' == ' aaaaaaaaaaa...aaaaaaaaaaaaa'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 1 == 1)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'retry_id'] == ['body', 'retry_id']
L1467 case.field in body and body[case.field] == case.invalid.value → ('retry_id' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'reason'] == ['body', 'reason']
L1467 case.field in body and body[case.field] == case.invalid.value → ('reason' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'spreadsheet'] == ['body', 'spreadsheet']
L1467 case.field in body and body[case.field] == case.invalid.value → ('spreadsheet' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and [{'name': 'fi...ata': 'YWJj'}] == [{'name': 'fi...ata': 'YWJj'}]
L1468 set(body) == set(reference) | {case.field} → {'attachments...ext', 'title'} == {'attachments...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'attachments...ext', 'title'} == {'attachments...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'attachments'] == ['body', 'attachments']
L1467 case.field in body and body[case.field] == case.invalid.value → ('attachments' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and [{'name': '.....ata': 'YWJj'}] == [{'name': '.....ata': 'YWJj'}]
L1468 set(body) == set(reference) | {case.field} → {'attachments...ext', 'title'} == {'attachments...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'metadata'] == ['body', 'metadata']
L1467 case.field in body and body[case.field] == case.invalid.value → ('metadata' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and [' '] == [' ']
L1468 set(body) == set(reference) | {case.field} → {'expected', ...ext', 'title'} == {'expected', ...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'cover_attachment'] == ['body', 'cover_attachment']
L1467 case.field in body and body[case.field] == case.invalid.value → ('cover_attachment' in {'title': '題名', 'text': '本文', 'expected': 0, 'generation': 0, ...} and '../file.txt' == '../file.txt'
L1468 set(body) == set(reference) | {case.field} → {'cover_attac...ext', 'title'} == {'cover_attac...ext', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名...eneration': 0} == {'title': '題名...eneration': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('expected' in {'expected': 0, 'action': '掲載停止'} and {'action'} == {'action'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 'invalid', 'action': '掲載停止'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': '0', 'action': '掲載停止'} and '0' == '0'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': True, 'action': '掲載停止'} and True == True)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': False, 'action': '掲載停止'} and False == False)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': 0.5, 'action': '掲載停止'} and 0.5 == 0.5)
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': {}, 'action': '掲載停止'} and {} == {}
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'expected'] == ['body', 'expected']
L1467 case.field in body and body[case.field] == case.invalid.value → ('expected' in {'expected': [], 'action': '掲載停止'} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'action': '掲載停止'} == {'action': '掲載停止'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('action' in {'expected': 0, 'action': '掲載停止'} and {'expected'} == {'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'action'] == ['body', 'action']
L1467 case.field in body and body[case.field] == case.invalid.value → ('action' in {'expected': 0, 'action': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'action', 'expected'} == {'action', 'expected'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'expected': 0} == {'expected': 0}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('target' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成'} and {'nonce', 'title'} == {'nonce', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'nonce': '合成'} == {'title': '題名', 'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'target': '', 'title': '題名', 'nonce': '合成'} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'nonce': '合成'} == {'title': '題名', 'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'target': ' \t\n', 'title': '題名', 'nonce': '合成'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'nonce': '合成'} == {'title': '題名', 'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'target': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'title': '題名', 'nonce': '合成'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'nonce': '合成'} == {'title': '題名', 'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'target'] == ['body', 'target']
L1467 case.field in body and body[case.field] == case.invalid.value → ('target' in {'target': {'unexpected': True}, 'title': '題名', 'nonce': '合成'} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '題名', 'nonce': '合成'} == {'title': '題名', 'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('title' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成'} and {'nonce', 'target'} == {'nonce', 'target'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '', 'nonce': '合成'} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': ' \t\n', 'nonce': '合成'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'nonce': '合成'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': {'unexpected': True}, 'nonce': '合成'} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'nonce'] == ['body', 'nonce']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('nonce' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成'} and {'target', 'title'} == {'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'title': '題名'} == {'target': 'a...'title': '題名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'nonce'] == ['body', 'nonce']
L1467 case.field in body and body[case.field] == case.invalid.value → ('nonce' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'title': '題名'} == {'target': 'a...'title': '題名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'nonce'] == ['body', 'nonce']
L1467 case.field in body and body[case.field] == case.invalid.value → ('nonce' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'title': '題名'} == {'target': 'a...'title': '題名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'nonce'] == ['body', 'nonce']
L1467 case.field in body and body[case.field] == case.invalid.value → ('nonce' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'title': '題名'} == {'target': 'a...'title': '題名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'nonce'] == ['body', 'nonce']
L1467 case.field in body and body[case.field] == case.invalid.value → ('nonce' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'nonce', 'target', 'title'} == {'nonce', 'target', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'title': '題名'} == {'target': 'a...'title': '題名'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1467 case.field in body and body[case.field] == case.invalid.value → ('receipt' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成', 'receipt': ''} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'nonce', 're...get', 'title'} == {'nonce', 're...get', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1467 case.field in body and body[case.field] == case.invalid.value → ('receipt' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成', 'receipt': ' \t\n'} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 're...get', 'title'} == {'nonce', 're...get', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1467 case.field in body and body[case.field] == case.invalid.value → ('receipt' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成', 'receipt': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字'} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'nonce', 're...get', 'title'} == {'nonce', 're...get', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'receipt'] == ['body', 'receipt']
L1467 case.field in body and body[case.field] == case.invalid.value → ('receipt' in {'target': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '題名', 'nonce': '合成', 'receipt': {'unexpected': True}} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'nonce', 're...get', 'title'} == {'nonce', 're...get', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'target': 'a...'nonce': '合成'} == {'target': 'a...'nonce': '合成'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('project' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': ['観点']} and {'checks', 'title'} == {'checks', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '規程...ecks': ['観点']} == {'title': '規程...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': '', 'title': '規程', 'checks': ['観点']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '規程...ecks': ['観点']} == {'title': '規程...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': ' \t\n', 'title': '規程', 'checks': ['観点']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '規程...ecks': ['観点']} == {'title': '規程...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'title': '規程', 'checks': ['観点']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '規程...ecks': ['観点']} == {'title': '規程...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'project'] == ['body', 'project']
L1467 case.field in body and body[case.field] == case.invalid.value → ('project' in {'project': {'unexpected': True}, 'title': '規程', 'checks': ['観点']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'title': '規程...ecks': ['観点']} == {'title': '規程...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('title' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': ['観点']} and {'checks', 'project'} == {'checks', 'project'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...ecks': ['観点']} == {'project': '...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '', 'checks': ['観点']} and '' == '')
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...ecks': ['観点']} == {'project': '...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': ' \t\n', 'checks': ['観点']} and ' \t\n' == ' \t\n'
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...ecks': ['観点']} == {'project': '...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字', 'checks': ['観点']} and '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...ecks': ['観点']} == {'project': '...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'title'] == ['body', 'title']
L1467 case.field in body and body[case.field] == case.invalid.value → ('title' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': {'unexpected': True}, 'checks': ['観点']} and {'unexpected': True} == {'unexpected': True}
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...ecks': ['観点']} == {'project': '...ecks': ['観点']}
L1463 case.location[:2] == ["body", case.field] → ['body', 'checks'] == ['body', 'checks']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('checks' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': ['観点']} and {'project', 'title'} == {'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...'title': '規程'} == {'project': '...'title': '規程'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'checks'] == ['body', 'checks']
L1467 case.field in body and body[case.field] == case.invalid.value → ('checks' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': ['item', 'item', 'item', 'item', 'item', 'item', ...]} and ['item', 'ite..., 'item', ...] == ['item', 'ite..., 'item', ...]
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...'title': '規程'} == {'project': '...'title': '規程'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'checks'] == ['body', 'checks']
L1467 case.field in body and body[case.field] == case.invalid.value → ('checks' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': []} and [] == []
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...'title': '規程'} == {'project': '...'title': '規程'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'checks'] == ['body', 'checks']
L1467 case.field in body and body[case.field] == case.invalid.value → ('checks' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...'title': '規程'} == {'project': '...'title': '規程'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'checks'] == ['body', 'checks']
L1467 case.field in body and body[case.field] == case.invalid.value → ('checks' in {'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '規程', 'checks': ['字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字...字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字字']} and ['字字字字字字字字字字字...字字字字字字字字字字字字'] == ['字字字字字字字字字字字...字字字字字字字字字字字字']
L1468 set(body) == set(reference) | {case.field} → {'checks', 'project', 'title'} == {'checks', 'project', 'title'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {'project': '...'title': '規程'} == {'project': '...'title': '規程'}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1465 case.field in reference and set(body) == set(reference) - {case.field} → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 1, ...}]} and set() == set()
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...ocument': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 1, ...}, ...]} and [{'check': '項... 1, ...}, ...] == [{'check': '項... 1, ...}, ...]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': 'invalid'} and 'invalid' == 'invalid'
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 0, ...}]} and [{'check': '項...ion': 0, ...}] == [{'check': '項...ion': 0, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 1, ...}]} and [{'check': '項...ion': 1, ...}] == [{'check': '項...ion': 1, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 1, ...}]} and [{'check': '項...ion': 1, ...}] == [{'check': '項...ion': 1, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 'invalid', ...}]} and [{'check': '項...nvalid', ...}] == [{'check': '項...nvalid', ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': '0', ...}]} and [{'check': '項...n': '0', ...}] == [{'check': '項...n': '0', ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': True, ...}]} and [{'check': '項...': True, ...}] == [{'check': '項...': True, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': False, ...}]} and [{'check': '項...: False, ...}] == [{'check': '項...: False, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': 0.5, ...}]} and [{'check': '項...n': 0.5, ...}] == [{'check': '項...n': 0.5, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': {}, ...}]} and [{'check': '項...on': {}, ...}] == [{'check': '項...on': {}, ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1463 case.location[:2] == ["body", case.field] → ['body', 'facts'] == ['body', 'facts']
L1467 case.field in body and body[case.field] == case.invalid.value → ('facts' in {'facts': [{'check': '項目', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'revision': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'section': [], ...}]} and [{'check': '項...on': [], ...}] == [{'check': '項...on': [], ...}]
L1468 set(body) == set(reference) | {case.field} → {'facts'} == {'facts'}
L1469 {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        } → {} == {}
L1476 body_contract.SAMPLES == samples → {'ProfileUpda...': True}, ...} == {'ProfileUpda...': True}, ...}
L1477 kinds["required"] > 0 and kinds["count-over"] > 0 and kinds["length-over"] > 0 → (52 > 0 and 37 > 0 and 39 > 0)
L1479 required.location == ["body", "name"] and required.body() == {"expected": 0, "display_name": "表示名"} → (['body', 'name'] == ['body', 'name']
L1481 nested.location == ["body", "sections", 0, "text"] and len(nested.body()["sections"][0]["text"]) == 8001 → (['body', 'sec...s', 0, 'text'] == ['body', 'sec...s', 0, 'text']
L1484 len(nested.body()["sections"][0]["text"]) == 8001 → 8001 == 8001
L1485 [e.label for e in body_contract.string_errors(3, allow_empty=True)] == ["length-over", "non-string"] → ['length-over', 'non-string'] == ['length-over', 'non-string']
L1486 [e.label for e in body_contract.list_errors(2, "x", minimum=True)] == [
        "count-over",
        "empty",
        "non-array",
    ] → ['count-over'..., 'non-array'] == ['count-over'..., 'non-array']
L1494 request_contract.route_inventory(unused) == routes → {('GET', '/ap...'): None, ...} == {('GET', '/ap...'): None, ...}
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 本人連絡先の確認状態・応答形状・キャッシュ禁止契約が変更されています。
期待した例外 ValueError → 共通HTTP応答契約の変更: get /api/profile → 500
期待した例外 ValueError → 公開HTTP操作・入力の母集団差分: [('GET', '/api/profile'), ('PUT', '/api/profile')]
期待した例外 ValueError → 一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。
期待した例外 ValueError → 一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。
期待した例外 ValueError → 一覧の承認待ち件数の任意・整数応答契約が変更されています。
期待した例外 ValueError → 一覧能力の本人応答契約が変更されています。
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_paging
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_views
期待した例外 ValueError → 本文・表計算の引用応答形状が変更されています: Citation
期待した例外 ValueError → 本文・表計算の引用応答形状が変更されています: NativeCitation
期待した例外 ValueError → 本文・表計算の引用応答形状が変更されています: Answer
期待した例外 ValueError → 検索と回答の引用応答契約が変更されています。
期待した例外 ValueError → 検索と回答の引用応答契約が変更されています。
期待した例外 ValueError → 公開履歴の入力・応答契約が変更されています。
期待した例外 ValueError → 公開履歴・審査差分の応答形状が変更されています: ArchivedVersion
期待した例外 ValueError → 公開履歴・審査差分の応答形状が変更されています: PublicationComparison
L1577 request_contract.route_inventory(specification) == routes → {('GET', '/ap...'): None, ...} == {('GET', '/ap...'): None, ...}
期待した例外 ValueError → 入力モデルの母集団と検査台帳の差分があります。
期待した例外 ValueError → 本文入力の必須項目・追加禁止・フィールドの差分: ProfileUpdate
期待した例外 ValueError → 本文入力の必須項目・追加禁止・フィールドの差分: Revision
期待した例外 ValueError → 本文入力の必須項目・追加禁止・フィールドの差分: Group
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['Section']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['Revision', 'Section']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['DataFilter']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['PivotView']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['ChartView']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['ValidationRule']
L1620 request_contract.validation_body({"detail": [invalid_error]}) → True
L1621 request_contract.validation_body({"detail": [invalid_error | {"ctx": {}, "input": None}]}) → True
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1631 not request_contract.validation_body(value) → not False
L1637 proof["x-answer-proof"] == {
        "scope": "self",
        "bound_to": ["subject", "trace"],
        "invalid_status": 404,
        "request_body": False,
    } → {'scope': 'se..._body': False} == {'scope': 'se..._body': False}
L1643 routes["POST", proof_path] is None and "requestBody" not in proof → (None is None and 'requestBody' not in {'summary': 'Submit Inquiry', 'description': '問い合わせ本文は受け付けません。履歴のない回答からは本人用の受付情報が必要です。', 'operationId': 'submit_inquir...'type': 'null'}], 'description': '回答から発行された受付情報。誤った証明値や他人の値は履歴不存在として扱います。', 'title': 'X-Fumitsugi-Answer'}, ...}], ...})
期待した例外 ValueError → 回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。
期待した例外 ValueError → 回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。
期待した例外 ValueError → 回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-former-submit'), ('tests/test_governance.py::tes...owner', 'handoff-other'), ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope'), ...}
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-no-proof') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-former-submit'), ('tests/test_governance.py::tes...owner', 'handoff-other'), ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope'), ...}
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-empty-proof') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-former-submit'), ('tests/test_governance.py::tes...owner', 'handoff-other'), ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope'), ...}
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-wrong-proof') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-former-submit'), ('tests/test_governance.py::tes...owner', 'handoff-other'), ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope'), ...}
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-former-submit'), ('tests/test_governance.py::tes...owner', 'handoff-other'), ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-other-scope'), ...}
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
L1659 (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)] → ('tests/test_governance.py::test_answer_handoff_requires_owner', 'handoff-body') in {('tests/test_governance.py::test_activity_inquiry_access', 'activity-body'), ('tests/test_governance.py::test_answer_...s-scope-0'), ('tests/test_http_contracts.py::test_openapi_parameters', 'POST-/api/activity/{trace}/inquiries-trace-0')}
期待した例外 ValueError → 回答問い合わせの本文禁止検査が未登録です。
L1681 removed → [('tests/test_http_contracts.py::test_openapi_private_errors', 'private-document'), ('tests/test_http_contracts.py::te...r_roundtrip', 'unpublished-filename'), ('tests/test_api.py::test_revision_cover_roundtrip', 'unpublished-absent'), ...]
期待した例外 ValueError → 対象の404契約が未登録です: GET /api/documents/{key}
L1681 removed → [('tests/test_http_contracts.py::test_directory_dependency_boundary', 'invite-invalid-conflict-number'), ('tests/test_...valid-json-array'), ('tests/test_http_contracts.py::test_directory_dependency_boundary', 'invite-function-error'), ...]
期待した例外 ValueError → 依存先の503契約が未登録です: POST /api/invitations
L1681 removed → [('tests/test_governance.py::test_profile_suspension', 'stale-first-profile'), ('tests/test_governance.py::test_profile_suspension', 'stale-second-profile')]
期待した例外 ValueError → 公開した競合検査が未登録です: PUT /api/profile
L1689 {name: tuple(operations) for name, operations in CASE_OPERATIONS.items()} == original_order → {'tests/test_...k', ...), ...} == {'tests/test_...k', ...), ...}
L1690 (
        request_contract.unmeasured_reason("GET", "/api/profile", "404")
        == "宣言のみ・個別未実測（本人情報が未登録でも既定値を返す）"
    ) → '\u5ba3\u8a00...4\u3059\uff09' == '\u5ba3\u8a00...4\u3059\uff09'
L1694 request_contract.unmeasured_reason("GET", "/api/profile", "503") == "宣言のみ・個別未実測" → '\u5ba3\u8a00...a\u5b9f\u6e2c' == '\u5ba3\u8a00...a\u5b9f\u6e2c'
L1695 (
        request_contract.unmeasured_reason("GET", "/api/catalog", "503")
        == "宣言のみ・個別未実測（全操作への共通障害応答定義。個別依存先503は未登録）"
    ) → '\u5ba3\u8a00...b\u9332\uff09' == '\u5ba3\u8a00...b\u9332\uff09'
L1699 request_contract.unmeasured_reason("GET", "/api/documents/{key}", "404") == "宣言のみ・個別未実測" → '\u5ba3\u8a00...a\u5b9f\u6e2c' == '\u5ba3\u8a00...a\u5b9f\u6e2c'
L1722 any(
        "| 404 |  | 宣言のみ・個別未実測（本人照合先の異常は別の503・競合409） | — |" in line
        for line in unmeasured
    ) → True
L1726 any(
        "| 503 |" in line and "[test_directory_invitation]" in line and "未実測" not in line
        for line in report.splitlines()
    ) → True
L1730 any(
        "| 201 | ○ |" in line and "[invite]" in line and "[repeat-invite]" in line for line in report.splitlines()
    ) → True
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
```
