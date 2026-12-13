# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7f25a3b000c54ebeb51b5d06e58287de' in {'7f25a3b000c54ebeb51b5d06e58287de', 'c4c172511e3143d8b257ab61840d4762'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '52703b398f2b45a5b9b66212e61a83aa' not in {'7f25a3b000c54ebeb51b5d06e58287de', 'c4c172511e3143d8b257ab61840d4762'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7f25a3b000c54ebeb51b5d06e58287de' not in {'345841a57baf415d831efa84e73d85ad', 'c4c172511e3143d8b257ab61840d4762'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '52703b398f2b45a5b9b66212e61a83aa' in {'345841a57baf415d831efa84e73d85ad', '52703b398f2b45a5b9b66212e61a83aa', '7f25a3b000c54ebeb51b5d06e58287de', 'c4c172511e3143d8b257ab61840d4762'}
```
