# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '2c9c0bdf233b4e688aa710ad43cf703b' in {'2c9c0bdf233b4e688aa710ad43cf703b', 'e6e6fff2add94b7f9cbe99c88e00bdd1'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'dcf0376811a24cf28be8995462160d47' not in {'2c9c0bdf233b4e688aa710ad43cf703b', 'e6e6fff2add94b7f9cbe99c88e00bdd1'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '2c9c0bdf233b4e688aa710ad43cf703b' not in {'2bae260d0a9d4f9ab2d13cfa4f8785b2', 'e6e6fff2add94b7f9cbe99c88e00bdd1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'dcf0376811a24cf28be8995462160d47' in {'2bae260d0a9d4f9ab2d13cfa4f8785b2', '2c9c0bdf233b4e688aa710ad43cf703b', 'dcf0376811a24cf28be8995462160d47', 'e6e6fff2add94b7f9cbe99c88e00bdd1'}
```
