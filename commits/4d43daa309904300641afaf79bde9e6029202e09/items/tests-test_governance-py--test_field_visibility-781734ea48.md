# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'cd6319ab0fb94fa3a7b820d63f4eab5a' in {'0d1d946ae195462c86a5b6aeea74e6a1', 'cd6319ab0fb94fa3a7b820d63f4eab5a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0ebef51e5e254227b9f8a81b25f97c9c' not in {'0d1d946ae195462c86a5b6aeea74e6a1', 'cd6319ab0fb94fa3a7b820d63f4eab5a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'cd6319ab0fb94fa3a7b820d63f4eab5a' not in {'0d1d946ae195462c86a5b6aeea74e6a1', 'e79a9284b28f445b8651427d834c9041'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0ebef51e5e254227b9f8a81b25f97c9c' in {'0d1d946ae195462c86a5b6aeea74e6a1', '0ebef51e5e254227b9f8a81b25f97c9c', 'cd6319ab0fb94fa3a7b820d63f4eab5a', 'e79a9284b28f445b8651427d834c9041'}
```
