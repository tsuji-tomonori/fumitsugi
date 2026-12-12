# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '8b4979960e594d5f919493e473c3b6ed' in {'7a0fe83db968452e9eb32ccba8cd8bd6', '8b4979960e594d5f919493e473c3b6ed'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'cb7c221fd53240cfa6efa1ce5f63d8f7' not in {'7a0fe83db968452e9eb32ccba8cd8bd6', '8b4979960e594d5f919493e473c3b6ed'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '8b4979960e594d5f919493e473c3b6ed' not in {'7a0fe83db968452e9eb32ccba8cd8bd6', 'bc28b650170e429dbf43ea3a5caf90c0'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'cb7c221fd53240cfa6efa1ce5f63d8f7' in {'7a0fe83db968452e9eb32ccba8cd8bd6', '8b4979960e594d5f919493e473c3b6ed', 'bc28b650170e429dbf43ea3a5caf90c0', 'cb7c221fd53240cfa6efa1ce5f63d8f7'}
```
