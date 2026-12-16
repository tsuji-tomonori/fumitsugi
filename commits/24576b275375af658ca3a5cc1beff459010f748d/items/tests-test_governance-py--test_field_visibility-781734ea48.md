# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '9fc80c28c83447a2bfae529008f132af' in {'9fc80c28c83447a2bfae529008f132af', 'cc8f554c58074f1186ab30cbace6493a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '13e8106e1341419eacd9f64dd598bfaf' not in {'9fc80c28c83447a2bfae529008f132af', 'cc8f554c58074f1186ab30cbace6493a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '9fc80c28c83447a2bfae529008f132af' not in {'aa866d639c2c4737ab95a6b65d258bdc', 'cc8f554c58074f1186ab30cbace6493a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '13e8106e1341419eacd9f64dd598bfaf' in {'13e8106e1341419eacd9f64dd598bfaf', '9fc80c28c83447a2bfae529008f132af', 'aa866d639c2c4737ab95a6b65d258bdc', 'cc8f554c58074f1186ab30cbace6493a'}
```
