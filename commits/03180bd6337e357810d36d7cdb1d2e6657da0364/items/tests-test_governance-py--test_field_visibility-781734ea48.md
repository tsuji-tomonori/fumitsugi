# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '243277b82d1b4947bfae4b0505943f88' in {'243277b82d1b4947bfae4b0505943f88', '2c9c65e388cf47bdb9febaa14a9c62b8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1a6cf19594474e5c8a378f4da6511cc3' not in {'243277b82d1b4947bfae4b0505943f88', '2c9c65e388cf47bdb9febaa14a9c62b8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '243277b82d1b4947bfae4b0505943f88' not in {'2c9c65e388cf47bdb9febaa14a9c62b8', 'e8836f8ace9f40fe81ada2a2a2999285'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1a6cf19594474e5c8a378f4da6511cc3' in {'1a6cf19594474e5c8a378f4da6511cc3', '243277b82d1b4947bfae4b0505943f88', '2c9c65e388cf47bdb9febaa14a9c62b8', 'e8836f8ace9f40fe81ada2a2a2999285'}
```
