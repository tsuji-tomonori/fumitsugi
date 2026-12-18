# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '2b563267b63744f8a94fb26e01567c13' in {'2b563267b63744f8a94fb26e01567c13', 'e208b9e1627e4571b7e8ff83034b246e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '71da8b01470c4ab097becef7c7fc7234' not in {'2b563267b63744f8a94fb26e01567c13', 'e208b9e1627e4571b7e8ff83034b246e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '2b563267b63744f8a94fb26e01567c13' not in {'a2013189c3a143d6953b589d3a6ed8b8', 'e208b9e1627e4571b7e8ff83034b246e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '71da8b01470c4ab097becef7c7fc7234' in {'2b563267b63744f8a94fb26e01567c13', '71da8b01470c4ab097becef7c7fc7234', 'a2013189c3a143d6953b589d3a6ed8b8', 'e208b9e1627e4571b7e8ff83034b246e'}
```
