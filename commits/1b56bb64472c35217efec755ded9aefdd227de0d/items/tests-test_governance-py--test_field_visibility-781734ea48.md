# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '562b294b65a043b9bceb3dfc5417466f' in {'1582ceff78ca44d7b8bd25f888cce357', '562b294b65a043b9bceb3dfc5417466f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'acd08c77619243e89f50ac4182e534d3' not in {'1582ceff78ca44d7b8bd25f888cce357', '562b294b65a043b9bceb3dfc5417466f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '562b294b65a043b9bceb3dfc5417466f' not in {'1582ceff78ca44d7b8bd25f888cce357', 'f3382759ed26457f8e85b07a7250cfca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'acd08c77619243e89f50ac4182e534d3' in {'1582ceff78ca44d7b8bd25f888cce357', '562b294b65a043b9bceb3dfc5417466f', 'acd08c77619243e89f50ac4182e534d3', 'f3382759ed26457f8e85b07a7250cfca'}
```
