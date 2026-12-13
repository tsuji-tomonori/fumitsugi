# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '8b2ac3f7591144f0af4c7111f19fc565' in {'645ab41c8c104a78a800b7cb6c4b0516', '8b2ac3f7591144f0af4c7111f19fc565'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '96a112b20adb41dd8dd0c973fe200e3e' not in {'645ab41c8c104a78a800b7cb6c4b0516', '8b2ac3f7591144f0af4c7111f19fc565'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '8b2ac3f7591144f0af4c7111f19fc565' not in {'645ab41c8c104a78a800b7cb6c4b0516', '86cebef3f076408a8358f4153669d5a9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '96a112b20adb41dd8dd0c973fe200e3e' in {'645ab41c8c104a78a800b7cb6c4b0516', '86cebef3f076408a8358f4153669d5a9', '8b2ac3f7591144f0af4c7111f19fc565', '96a112b20adb41dd8dd0c973fe200e3e'}
```
