# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c819cf252d504d4489623cd2c8d38931' in {'246b79c7b5c34d17bdffcfb95f2d09ad', 'c819cf252d504d4489623cd2c8d38931'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a303c8d51d60426b84a1a984b0d9e441' not in {'246b79c7b5c34d17bdffcfb95f2d09ad', 'c819cf252d504d4489623cd2c8d38931'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c819cf252d504d4489623cd2c8d38931' not in {'04eec967db874a31a3ca2730a1b90d1a', '246b79c7b5c34d17bdffcfb95f2d09ad'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a303c8d51d60426b84a1a984b0d9e441' in {'04eec967db874a31a3ca2730a1b90d1a', '246b79c7b5c34d17bdffcfb95f2d09ad', 'a303c8d51d60426b84a1a984b0d9e441', 'c819cf252d504d4489623cd2c8d38931'}
```
