# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '463dad1ad4b54ec6bc08c11ec95ed477' in {'463dad1ad4b54ec6bc08c11ec95ed477', 'e84c9bb3624f4a62ac5ecbafb8c3bff9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5bdbf6d2b7124c8a9772e7c538fd21bc' not in {'463dad1ad4b54ec6bc08c11ec95ed477', 'e84c9bb3624f4a62ac5ecbafb8c3bff9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '463dad1ad4b54ec6bc08c11ec95ed477' not in {'8c80521ee7554b529033a20001d672c2', 'e84c9bb3624f4a62ac5ecbafb8c3bff9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5bdbf6d2b7124c8a9772e7c538fd21bc' in {'463dad1ad4b54ec6bc08c11ec95ed477', '5bdbf6d2b7124c8a9772e7c538fd21bc', '8c80521ee7554b529033a20001d672c2', 'e84c9bb3624f4a62ac5ecbafb8c3bff9'}
```
