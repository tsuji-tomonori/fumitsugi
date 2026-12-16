# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1b0556bd3fa74705a890c16671b717ac' in {'1b0556bd3fa74705a890c16671b717ac', '5f123c53d2c141248417febaafeadb5d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '824745b1e0284b09953126f3837a4f88' not in {'1b0556bd3fa74705a890c16671b717ac', '5f123c53d2c141248417febaafeadb5d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1b0556bd3fa74705a890c16671b717ac' not in {'5f123c53d2c141248417febaafeadb5d', '662d75187e26463e847f1416d043dda5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '824745b1e0284b09953126f3837a4f88' in {'1b0556bd3fa74705a890c16671b717ac', '5f123c53d2c141248417febaafeadb5d', '662d75187e26463e847f1416d043dda5', '824745b1e0284b09953126f3837a4f88'}
```
