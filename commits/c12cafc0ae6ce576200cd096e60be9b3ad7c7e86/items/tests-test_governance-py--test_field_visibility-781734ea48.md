# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e7c33625954c45f8a33974d5a68c37dc' in {'7e26778a860d46b6bf32bdea79679d47', 'e7c33625954c45f8a33974d5a68c37dc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '707af326a69348978a059db0e334f4f5' not in {'7e26778a860d46b6bf32bdea79679d47', 'e7c33625954c45f8a33974d5a68c37dc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e7c33625954c45f8a33974d5a68c37dc' not in {'7e26778a860d46b6bf32bdea79679d47', '9d211e14984245448e95419a921a95f0'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '707af326a69348978a059db0e334f4f5' in {'707af326a69348978a059db0e334f4f5', '7e26778a860d46b6bf32bdea79679d47', '9d211e14984245448e95419a921a95f0', 'e7c33625954c45f8a33974d5a68c37dc'}
```
