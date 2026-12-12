# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3a11de9ee1d34ad7ae6faec1d8a2813a' in {'13ed2ec0d24a4a63b1dbf1d45fa086b2', '3a11de9ee1d34ad7ae6faec1d8a2813a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bdec6e5c819d49959e05bac7a1d49f30' not in {'13ed2ec0d24a4a63b1dbf1d45fa086b2', '3a11de9ee1d34ad7ae6faec1d8a2813a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3a11de9ee1d34ad7ae6faec1d8a2813a' not in {'13ed2ec0d24a4a63b1dbf1d45fa086b2', '14462c3b7ef345e8a1bc87ee2335f2ca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bdec6e5c819d49959e05bac7a1d49f30' in {'13ed2ec0d24a4a63b1dbf1d45fa086b2', '14462c3b7ef345e8a1bc87ee2335f2ca', '3a11de9ee1d34ad7ae6faec1d8a2813a', 'bdec6e5c819d49959e05bac7a1d49f30'}
```
