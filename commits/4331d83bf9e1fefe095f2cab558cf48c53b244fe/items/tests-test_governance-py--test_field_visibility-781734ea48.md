# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '99bbdcad273149d7ba1befdfb335e819' in {'99bbdcad273149d7ba1befdfb335e819', 'fc2e13a9a5584606b2a1523d1933b9ca'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1a3f6f9a27d74b89b4522a5efe4ce98f' not in {'99bbdcad273149d7ba1befdfb335e819', 'fc2e13a9a5584606b2a1523d1933b9ca'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '99bbdcad273149d7ba1befdfb335e819' not in {'009651e4d72e42b09daf25e8c2df1fda', 'fc2e13a9a5584606b2a1523d1933b9ca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1a3f6f9a27d74b89b4522a5efe4ce98f' in {'009651e4d72e42b09daf25e8c2df1fda', '1a3f6f9a27d74b89b4522a5efe4ce98f', '99bbdcad273149d7ba1befdfb335e819', 'fc2e13a9a5584606b2a1523d1933b9ca'}
```
