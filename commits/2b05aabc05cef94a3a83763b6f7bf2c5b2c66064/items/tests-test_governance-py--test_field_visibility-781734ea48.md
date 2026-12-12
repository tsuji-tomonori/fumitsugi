# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'de3a1cd29480463cbab69fad553b90bc' in {'cd9d1ec705ee4e04a12dd3d2350fe882', 'de3a1cd29480463cbab69fad553b90bc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f7d723b442a246d9ab8f034b3c0c7e74' not in {'cd9d1ec705ee4e04a12dd3d2350fe882', 'de3a1cd29480463cbab69fad553b90bc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'de3a1cd29480463cbab69fad553b90bc' not in {'31a4325287d046c39a2e0eb3bd3744d0', 'cd9d1ec705ee4e04a12dd3d2350fe882'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f7d723b442a246d9ab8f034b3c0c7e74' in {'31a4325287d046c39a2e0eb3bd3744d0', 'cd9d1ec705ee4e04a12dd3d2350fe882', 'de3a1cd29480463cbab69fad553b90bc', 'f7d723b442a246d9ab8f034b3c0c7e74'}
```
