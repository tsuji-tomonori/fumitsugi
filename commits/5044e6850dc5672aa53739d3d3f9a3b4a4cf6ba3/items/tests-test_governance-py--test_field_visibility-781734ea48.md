# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '520aa1f441e64b0aaeaa4825eaec96f2' in {'520aa1f441e64b0aaeaa4825eaec96f2', 'da4679da487b4c9784421bffc33aa729'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'dbede81fbd684fe1a949d1be253f5f39' not in {'520aa1f441e64b0aaeaa4825eaec96f2', 'da4679da487b4c9784421bffc33aa729'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '520aa1f441e64b0aaeaa4825eaec96f2' not in {'8169ee5626134e9a8f47085656b16b7d', 'da4679da487b4c9784421bffc33aa729'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'dbede81fbd684fe1a949d1be253f5f39' in {'520aa1f441e64b0aaeaa4825eaec96f2', '8169ee5626134e9a8f47085656b16b7d', 'da4679da487b4c9784421bffc33aa729', 'dbede81fbd684fe1a949d1be253f5f39'}
```
