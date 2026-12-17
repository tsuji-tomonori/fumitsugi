# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7bf7f589f8df4af1861cab885e32a551' in {'7bf7f589f8df4af1861cab885e32a551', 'e2282a2348c24c9a9b3d72cd5f10cb33'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '92edb7217e0d4a64a122a8bc8a1b336b' not in {'7bf7f589f8df4af1861cab885e32a551', 'e2282a2348c24c9a9b3d72cd5f10cb33'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7bf7f589f8df4af1861cab885e32a551' not in {'9fa4fd62dd404925963414d5d379094b', 'e2282a2348c24c9a9b3d72cd5f10cb33'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '92edb7217e0d4a64a122a8bc8a1b336b' in {'7bf7f589f8df4af1861cab885e32a551', '92edb7217e0d4a64a122a8bc8a1b336b', '9fa4fd62dd404925963414d5d379094b', 'e2282a2348c24c9a9b3d72cd5f10cb33'}
```
