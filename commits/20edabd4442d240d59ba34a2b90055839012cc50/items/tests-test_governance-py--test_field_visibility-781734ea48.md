# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '35835e96171a4a4dbc9a682cc2b01818' in {'35835e96171a4a4dbc9a682cc2b01818', '5394e781732146c2b6208523bd3d0327'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '94ad8c2580a74dfdbf425117c8e69bcd' not in {'35835e96171a4a4dbc9a682cc2b01818', '5394e781732146c2b6208523bd3d0327'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '35835e96171a4a4dbc9a682cc2b01818' not in {'5394e781732146c2b6208523bd3d0327', '9240130b2b244be299642bf8680285e9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '94ad8c2580a74dfdbf425117c8e69bcd' in {'35835e96171a4a4dbc9a682cc2b01818', '5394e781732146c2b6208523bd3d0327', '9240130b2b244be299642bf8680285e9', '94ad8c2580a74dfdbf425117c8e69bcd'}
```
