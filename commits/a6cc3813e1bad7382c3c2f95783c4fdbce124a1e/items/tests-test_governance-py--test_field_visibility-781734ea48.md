# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b58a09b0d87a414793368304c1196fd7' in {'1183458c86da4241abea7a8116f2cf91', 'b58a09b0d87a414793368304c1196fd7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f04e3f903caf4d4e8db2297ce1a70ee6' not in {'1183458c86da4241abea7a8116f2cf91', 'b58a09b0d87a414793368304c1196fd7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b58a09b0d87a414793368304c1196fd7' not in {'08f85d4e2b8249439ca7dd55cfd98380', '1183458c86da4241abea7a8116f2cf91'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f04e3f903caf4d4e8db2297ce1a70ee6' in {'08f85d4e2b8249439ca7dd55cfd98380', '1183458c86da4241abea7a8116f2cf91', 'b58a09b0d87a414793368304c1196fd7', 'f04e3f903caf4d4e8db2297ce1a70ee6'}
```
