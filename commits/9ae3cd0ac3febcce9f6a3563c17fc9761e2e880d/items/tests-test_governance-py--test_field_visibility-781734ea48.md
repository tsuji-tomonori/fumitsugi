# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1643e021f7dc405c9450c4c470107fe5' in {'1643e021f7dc405c9450c4c470107fe5', 'da7fcfaa54de4583af786cd2e63798d7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c011a2457cbb444087ce5adab480918d' not in {'1643e021f7dc405c9450c4c470107fe5', 'da7fcfaa54de4583af786cd2e63798d7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1643e021f7dc405c9450c4c470107fe5' not in {'b713307b678e4a42aa3fad5fb6c82ede', 'da7fcfaa54de4583af786cd2e63798d7'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c011a2457cbb444087ce5adab480918d' in {'1643e021f7dc405c9450c4c470107fe5', 'b713307b678e4a42aa3fad5fb6c82ede', 'c011a2457cbb444087ce5adab480918d', 'da7fcfaa54de4583af786cd2e63798d7'}
```
