# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '8f288719f35a4d2aa194896f15f82338' in {'82b438b7fd5643319fc3875f25b75a0d', '8f288719f35a4d2aa194896f15f82338'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '465225f0b0ef4296a4ed4d905551c025' not in {'82b438b7fd5643319fc3875f25b75a0d', '8f288719f35a4d2aa194896f15f82338'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '8f288719f35a4d2aa194896f15f82338' not in {'2d6775780c0d4dbc834acd0a8b624190', '82b438b7fd5643319fc3875f25b75a0d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '465225f0b0ef4296a4ed4d905551c025' in {'2d6775780c0d4dbc834acd0a8b624190', '465225f0b0ef4296a4ed4d905551c025', '82b438b7fd5643319fc3875f25b75a0d', '8f288719f35a4d2aa194896f15f82338'}
```
