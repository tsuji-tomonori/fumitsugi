# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '91edcc0f48ba410d96c4b8b7acf900b8' in {'2fb44d2c7693487eb2beac5db77cc88f', '91edcc0f48ba410d96c4b8b7acf900b8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1966d7213a6f462f98e39829eb70b0d5' not in {'2fb44d2c7693487eb2beac5db77cc88f', '91edcc0f48ba410d96c4b8b7acf900b8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '91edcc0f48ba410d96c4b8b7acf900b8' not in {'2fb44d2c7693487eb2beac5db77cc88f', '412ae030be314052a3c148db8a567756'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1966d7213a6f462f98e39829eb70b0d5' in {'1966d7213a6f462f98e39829eb70b0d5', '2fb44d2c7693487eb2beac5db77cc88f', '412ae030be314052a3c148db8a567756', '91edcc0f48ba410d96c4b8b7acf900b8'}
```
