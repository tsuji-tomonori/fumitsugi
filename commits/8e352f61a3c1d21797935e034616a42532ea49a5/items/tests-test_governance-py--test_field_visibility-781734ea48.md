# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7776509712e646fc8224ca3cc84e32e4' in {'39a2c5a7bc8e4142a7eef87c1dbc1927', '7776509712e646fc8224ca3cc84e32e4'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b00cb8c95ef4485c8debe06df4378f2e' not in {'39a2c5a7bc8e4142a7eef87c1dbc1927', '7776509712e646fc8224ca3cc84e32e4'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7776509712e646fc8224ca3cc84e32e4' not in {'36f9de24ab1b44d98ae52888659c0e39', '39a2c5a7bc8e4142a7eef87c1dbc1927'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b00cb8c95ef4485c8debe06df4378f2e' in {'36f9de24ab1b44d98ae52888659c0e39', '39a2c5a7bc8e4142a7eef87c1dbc1927', '7776509712e646fc8224ca3cc84e32e4', 'b00cb8c95ef4485c8debe06df4378f2e'}
```
