# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e8456e58f0b54dcfb002592f86b49f82' in {'96f527377794485782fa40c52bf5a642', 'e8456e58f0b54dcfb002592f86b49f82'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f6bb101d479343fcbe90531b23184144' not in {'96f527377794485782fa40c52bf5a642', 'e8456e58f0b54dcfb002592f86b49f82'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e8456e58f0b54dcfb002592f86b49f82' not in {'6b65804a90854411899b6ff0bac87aa0', '96f527377794485782fa40c52bf5a642'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f6bb101d479343fcbe90531b23184144' in {'6b65804a90854411899b6ff0bac87aa0', '96f527377794485782fa40c52bf5a642', 'e8456e58f0b54dcfb002592f86b49f82', 'f6bb101d479343fcbe90531b23184144'}
```
