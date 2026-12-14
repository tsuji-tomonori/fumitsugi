# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '89432aeabe954093b7a6c6ed018a8d9d' in {'89432aeabe954093b7a6c6ed018a8d9d', 'dbc15277060c4646a4ad53808367f923'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a69b805a9dad4d73bab0d073e7a3dd84' not in {'89432aeabe954093b7a6c6ed018a8d9d', 'dbc15277060c4646a4ad53808367f923'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '89432aeabe954093b7a6c6ed018a8d9d' not in {'27d6388803994246a2723631be12165f', 'dbc15277060c4646a4ad53808367f923'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a69b805a9dad4d73bab0d073e7a3dd84' in {'27d6388803994246a2723631be12165f', '89432aeabe954093b7a6c6ed018a8d9d', 'a69b805a9dad4d73bab0d073e7a3dd84', 'dbc15277060c4646a4ad53808367f923'}
```
