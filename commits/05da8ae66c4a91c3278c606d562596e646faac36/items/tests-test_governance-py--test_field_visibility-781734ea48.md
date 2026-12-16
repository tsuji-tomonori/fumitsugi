# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b79155c0c0f74fbcab57004ebb7069e0' in {'1125ac0dc69548409fba39bb03a2377f', 'b79155c0c0f74fbcab57004ebb7069e0'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '681a44411bd344369b7098f5fa8576ef' not in {'1125ac0dc69548409fba39bb03a2377f', 'b79155c0c0f74fbcab57004ebb7069e0'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b79155c0c0f74fbcab57004ebb7069e0' not in {'0fb284935e484ed5849e4fe15fc1ae54', '1125ac0dc69548409fba39bb03a2377f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '681a44411bd344369b7098f5fa8576ef' in {'0fb284935e484ed5849e4fe15fc1ae54', '1125ac0dc69548409fba39bb03a2377f', '681a44411bd344369b7098f5fa8576ef', 'b79155c0c0f74fbcab57004ebb7069e0'}
```
