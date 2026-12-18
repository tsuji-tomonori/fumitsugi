# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b10aaccd9ed0496c8d8122a43fff3777' in {'a7d6afa596de4f4389c53c949af5cfa8', 'b10aaccd9ed0496c8d8122a43fff3777'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '745147d2658e40ebb80547cee95e267c' not in {'a7d6afa596de4f4389c53c949af5cfa8', 'b10aaccd9ed0496c8d8122a43fff3777'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b10aaccd9ed0496c8d8122a43fff3777' not in {'54c8052bf3f543bab036fd62e0be94d1', 'a7d6afa596de4f4389c53c949af5cfa8'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '745147d2658e40ebb80547cee95e267c' in {'54c8052bf3f543bab036fd62e0be94d1', '745147d2658e40ebb80547cee95e267c', 'a7d6afa596de4f4389c53c949af5cfa8', 'b10aaccd9ed0496c8d8122a43fff3777'}
```
