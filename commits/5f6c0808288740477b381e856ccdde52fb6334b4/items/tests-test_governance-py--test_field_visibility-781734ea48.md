# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '24c5f8ef965443bb9f0d1291ecc6234a' in {'24c5f8ef965443bb9f0d1291ecc6234a', '5492cb7b9dba4a7e9c353ea870642a6b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1ecd8d881b77499f81f22a3b0ec65b2f' not in {'24c5f8ef965443bb9f0d1291ecc6234a', '5492cb7b9dba4a7e9c353ea870642a6b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '24c5f8ef965443bb9f0d1291ecc6234a' not in {'0f41a806292b47ebbf42e06f1d0e561d', '5492cb7b9dba4a7e9c353ea870642a6b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1ecd8d881b77499f81f22a3b0ec65b2f' in {'0f41a806292b47ebbf42e06f1d0e561d', '1ecd8d881b77499f81f22a3b0ec65b2f', '24c5f8ef965443bb9f0d1291ecc6234a', '5492cb7b9dba4a7e9c353ea870642a6b'}
```
