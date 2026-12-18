# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b5543cd11b6541849e3eac92caf84fff' in {'890c9f80e63a4e4c8c1b40359d06464a', 'b5543cd11b6541849e3eac92caf84fff'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '272ec8977a91419f8efb4aac339f27ca' not in {'890c9f80e63a4e4c8c1b40359d06464a', 'b5543cd11b6541849e3eac92caf84fff'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b5543cd11b6541849e3eac92caf84fff' not in {'890c9f80e63a4e4c8c1b40359d06464a', 'f5b72d9eab8c4b10ab821c4717df981c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '272ec8977a91419f8efb4aac339f27ca' in {'272ec8977a91419f8efb4aac339f27ca', '890c9f80e63a4e4c8c1b40359d06464a', 'b5543cd11b6541849e3eac92caf84fff', 'f5b72d9eab8c4b10ab821c4717df981c'}
```
