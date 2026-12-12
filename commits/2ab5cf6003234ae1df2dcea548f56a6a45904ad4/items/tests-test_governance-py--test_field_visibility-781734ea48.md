# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '34b1624d8b40494cb52014383330fdee' in {'34b1624d8b40494cb52014383330fdee', '62d7826a377c49009940339fc6332e27'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '8accdd5b472241bd8bbcbd3a0e6d4cac' not in {'34b1624d8b40494cb52014383330fdee', '62d7826a377c49009940339fc6332e27'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '34b1624d8b40494cb52014383330fdee' not in {'62d7826a377c49009940339fc6332e27', 'b7ba3cbb61eb4a918879c059f90b13b1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '8accdd5b472241bd8bbcbd3a0e6d4cac' in {'34b1624d8b40494cb52014383330fdee', '62d7826a377c49009940339fc6332e27', '8accdd5b472241bd8bbcbd3a0e6d4cac', 'b7ba3cbb61eb4a918879c059f90b13b1'}
```
