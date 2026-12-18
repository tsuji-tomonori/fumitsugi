# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '8cdb6a430fdd42578e6b80b4649d5eb9' in {'1e3bd45015874d0a9d977677e8123b5c', '8cdb6a430fdd42578e6b80b4649d5eb9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f3ec11e1ec054d3dbce3d20249dbd9e5' not in {'1e3bd45015874d0a9d977677e8123b5c', '8cdb6a430fdd42578e6b80b4649d5eb9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '8cdb6a430fdd42578e6b80b4649d5eb9' not in {'1e3bd45015874d0a9d977677e8123b5c', '7df813b0571549bfbaf9194b03b1698b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f3ec11e1ec054d3dbce3d20249dbd9e5' in {'1e3bd45015874d0a9d977677e8123b5c', '7df813b0571549bfbaf9194b03b1698b', '8cdb6a430fdd42578e6b80b4649d5eb9', 'f3ec11e1ec054d3dbce3d20249dbd9e5'}
```
