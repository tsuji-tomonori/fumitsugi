# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'eac9b756ba5e485896deded48689f4a5' in {'c9a6fab1c4dd4ba494b77d2ee9ad94eb', 'eac9b756ba5e485896deded48689f4a5'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6428bea35f9b490cb05eb645f8c03a9d' not in {'c9a6fab1c4dd4ba494b77d2ee9ad94eb', 'eac9b756ba5e485896deded48689f4a5'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'eac9b756ba5e485896deded48689f4a5' not in {'a8f5a3d8565745d18b467d002b29cfa9', 'c9a6fab1c4dd4ba494b77d2ee9ad94eb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6428bea35f9b490cb05eb645f8c03a9d' in {'6428bea35f9b490cb05eb645f8c03a9d', 'a8f5a3d8565745d18b467d002b29cfa9', 'c9a6fab1c4dd4ba494b77d2ee9ad94eb', 'eac9b756ba5e485896deded48689f4a5'}
```
