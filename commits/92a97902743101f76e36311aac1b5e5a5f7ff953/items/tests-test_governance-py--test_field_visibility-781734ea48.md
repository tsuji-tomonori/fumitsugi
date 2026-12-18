# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a5f528a6f1274727b96b016e2a33455a' in {'a4e649f84e4b4fbeae59f98af978a421', 'a5f528a6f1274727b96b016e2a33455a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1271fe22ea68494593aea29d45c944f8' not in {'a4e649f84e4b4fbeae59f98af978a421', 'a5f528a6f1274727b96b016e2a33455a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a5f528a6f1274727b96b016e2a33455a' not in {'8f6ebacca7b343a9a28dab555603d2dc', 'a4e649f84e4b4fbeae59f98af978a421'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1271fe22ea68494593aea29d45c944f8' in {'1271fe22ea68494593aea29d45c944f8', '8f6ebacca7b343a9a28dab555603d2dc', 'a4e649f84e4b4fbeae59f98af978a421', 'a5f528a6f1274727b96b016e2a33455a'}
```
