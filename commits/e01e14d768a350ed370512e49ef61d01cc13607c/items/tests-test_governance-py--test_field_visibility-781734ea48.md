# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c066f7db28e946d5be11f6c3224f56e4' in {'3de401fb9c8e43d2890c77dd95e163f8', 'c066f7db28e946d5be11f6c3224f56e4'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1ef24553057a41a0a1c1f0fd77db7378' not in {'3de401fb9c8e43d2890c77dd95e163f8', 'c066f7db28e946d5be11f6c3224f56e4'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c066f7db28e946d5be11f6c3224f56e4' not in {'3de401fb9c8e43d2890c77dd95e163f8', '637c7392453b48fb808f231f78d6f226'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1ef24553057a41a0a1c1f0fd77db7378' in {'1ef24553057a41a0a1c1f0fd77db7378', '3de401fb9c8e43d2890c77dd95e163f8', '637c7392453b48fb808f231f78d6f226', 'c066f7db28e946d5be11f6c3224f56e4'}
```
