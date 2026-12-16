# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ef2fde54161f41baad895bbd2254257c' in {'4c8611d63c254d038d2156639ad9b910', 'ef2fde54161f41baad895bbd2254257c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '263f2ed8dfe145f5a8ba6243167b67dd' not in {'4c8611d63c254d038d2156639ad9b910', 'ef2fde54161f41baad895bbd2254257c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ef2fde54161f41baad895bbd2254257c' not in {'18e8a8db5c0545e58f9a4e4ef167a341', '4c8611d63c254d038d2156639ad9b910'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '263f2ed8dfe145f5a8ba6243167b67dd' in {'18e8a8db5c0545e58f9a4e4ef167a341', '263f2ed8dfe145f5a8ba6243167b67dd', '4c8611d63c254d038d2156639ad9b910', 'ef2fde54161f41baad895bbd2254257c'}
```
