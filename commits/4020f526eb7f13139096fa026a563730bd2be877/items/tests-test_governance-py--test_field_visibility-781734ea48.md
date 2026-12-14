# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3dd692aa965a4689afe97ef8c68bc96b' in {'3dd692aa965a4689afe97ef8c68bc96b', '710068bfec8e4e3fac6a0319eba32fc2'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a445f27afdfb4c14b3e176189ff98885' not in {'3dd692aa965a4689afe97ef8c68bc96b', '710068bfec8e4e3fac6a0319eba32fc2'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3dd692aa965a4689afe97ef8c68bc96b' not in {'0378b5c31a57450f8b1d04afab794de2', '710068bfec8e4e3fac6a0319eba32fc2'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a445f27afdfb4c14b3e176189ff98885' in {'0378b5c31a57450f8b1d04afab794de2', '3dd692aa965a4689afe97ef8c68bc96b', '710068bfec8e4e3fac6a0319eba32fc2', 'a445f27afdfb4c14b3e176189ff98885'}
```
