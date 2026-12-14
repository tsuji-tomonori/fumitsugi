# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0503cb776d384e16bccb7b59c2e85c2b' in {'0503cb776d384e16bccb7b59c2e85c2b', '85c2011ba50a47b3939a682b70b7b014'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6c679ff628734449a78ee5a77cdefe54' not in {'0503cb776d384e16bccb7b59c2e85c2b', '85c2011ba50a47b3939a682b70b7b014'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0503cb776d384e16bccb7b59c2e85c2b' not in {'85c2011ba50a47b3939a682b70b7b014', 'b5323bfea78749b0a65bf4367f78bdaa'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6c679ff628734449a78ee5a77cdefe54' in {'0503cb776d384e16bccb7b59c2e85c2b', '6c679ff628734449a78ee5a77cdefe54', '85c2011ba50a47b3939a682b70b7b014', 'b5323bfea78749b0a65bf4367f78bdaa'}
```
