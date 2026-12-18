# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0a91014afcbb4d1b89aa14bc26d56af7' in {'038be85c800645c990a01c114da17137', '0a91014afcbb4d1b89aa14bc26d56af7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0f0edcfd9d4f43dcacb67b34e755aa28' not in {'038be85c800645c990a01c114da17137', '0a91014afcbb4d1b89aa14bc26d56af7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0a91014afcbb4d1b89aa14bc26d56af7' not in {'038be85c800645c990a01c114da17137', '4f5f962a8c5247f8b51746eac3847540'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0f0edcfd9d4f43dcacb67b34e755aa28' in {'038be85c800645c990a01c114da17137', '0a91014afcbb4d1b89aa14bc26d56af7', '0f0edcfd9d4f43dcacb67b34e755aa28', '4f5f962a8c5247f8b51746eac3847540'}
```
