# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '4fa3dd1cd9544a5c81ed71739c48127b' in {'07ccbb86a6ff400e8076bd33de52c4df', '4fa3dd1cd9544a5c81ed71739c48127b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b30b3026b7de414897c8013d1fd10db7' not in {'07ccbb86a6ff400e8076bd33de52c4df', '4fa3dd1cd9544a5c81ed71739c48127b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '4fa3dd1cd9544a5c81ed71739c48127b' not in {'07ccbb86a6ff400e8076bd33de52c4df', 'fc6a5d5c830e4c0dbd2eef9d55f123fb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b30b3026b7de414897c8013d1fd10db7' in {'07ccbb86a6ff400e8076bd33de52c4df', '4fa3dd1cd9544a5c81ed71739c48127b', 'b30b3026b7de414897c8013d1fd10db7', 'fc6a5d5c830e4c0dbd2eef9d55f123fb'}
```
