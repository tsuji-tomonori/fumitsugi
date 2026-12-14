# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '987aba558fbd4b09a0e498d5f9e42e66' in {'491b56d1dd3a427281cfcc662495fc56', '987aba558fbd4b09a0e498d5f9e42e66'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4870cad4d80d49978bb54cccb0298354' not in {'491b56d1dd3a427281cfcc662495fc56', '987aba558fbd4b09a0e498d5f9e42e66'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '987aba558fbd4b09a0e498d5f9e42e66' not in {'491b56d1dd3a427281cfcc662495fc56', '87b1e90a1bb74343b2242e751428018e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4870cad4d80d49978bb54cccb0298354' in {'4870cad4d80d49978bb54cccb0298354', '491b56d1dd3a427281cfcc662495fc56', '87b1e90a1bb74343b2242e751428018e', '987aba558fbd4b09a0e498d5f9e42e66'}
```
