# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '63776f07e3bd4b648d454b9d89e40a91' in {'63776f07e3bd4b648d454b9d89e40a91', 'ac434c9eee9c479487ea7891b68d6977'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '707e2df2cbfe482fa22cce6cc72764b8' not in {'63776f07e3bd4b648d454b9d89e40a91', 'ac434c9eee9c479487ea7891b68d6977'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '63776f07e3bd4b648d454b9d89e40a91' not in {'9e4612894a3642f08002138d44c3cd62', 'ac434c9eee9c479487ea7891b68d6977'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '707e2df2cbfe482fa22cce6cc72764b8' in {'63776f07e3bd4b648d454b9d89e40a91', '707e2df2cbfe482fa22cce6cc72764b8', '9e4612894a3642f08002138d44c3cd62', 'ac434c9eee9c479487ea7891b68d6977'}
```
