# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L23 project["id"] in {g["id"] for g in wiki.groups()} → '4ba4f8a587de4cb28894777b29684a0e' in {'4ba4f8a587de4cb28894777b29684a0e', '723c897321174d939756b9d64699d094'}
L24 tag["id"] not in {g["id"] for g in wiki.groups()} → '117036a930644792a0eae2da428ad245' not in {'4ba4f8a587de4cb28894777b29684a0e', '723c897321174d939756b9d64699d094'}
L27 project["id"] not in {g["id"] for g in wiki.groups()} → '4ba4f8a587de4cb28894777b29684a0e' not in {'35b19dd1677440dbbdbdda96532da760', '723c897321174d939756b9d64699d094'}
L29 tag["id"] in {g["id"] for g in wiki.groups()} → '117036a930644792a0eae2da428ad245' in {'117036a930644792a0eae2da428ad245', '35b19dd1677440dbbdbdda96532da760', '4ba4f8a587de4cb28894777b29684a0e', '723c897321174d939756b9d64699d094'}
```
