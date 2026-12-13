# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '073607054eb147fbbd5b196570162305' in {'073607054eb147fbbd5b196570162305', '863df35c84bd48b8afbd1697dad9d5f8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '8b6b1850bc6f4fd596f931729cc2a139' not in {'073607054eb147fbbd5b196570162305', '863df35c84bd48b8afbd1697dad9d5f8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '073607054eb147fbbd5b196570162305' not in {'863df35c84bd48b8afbd1697dad9d5f8', 'a3d6e013526b441b9d2a75872baac992'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '8b6b1850bc6f4fd596f931729cc2a139' in {'073607054eb147fbbd5b196570162305', '863df35c84bd48b8afbd1697dad9d5f8', '8b6b1850bc6f4fd596f931729cc2a139', 'a3d6e013526b441b9d2a75872baac992'}
```
