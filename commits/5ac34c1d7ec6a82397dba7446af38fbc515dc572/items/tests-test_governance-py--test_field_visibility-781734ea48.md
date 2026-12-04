# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '9c838b69870d40238d18af4dc1404407' in {'3b74bef1dcb447a88367b10f8f328ada', '9c838b69870d40238d18af4dc1404407'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f61da528422a4951862daf94afe110ab' not in {'3b74bef1dcb447a88367b10f8f328ada', '9c838b69870d40238d18af4dc1404407'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '9c838b69870d40238d18af4dc1404407' not in {'3b74bef1dcb447a88367b10f8f328ada', '9f326375b5164fd3bb0580c86055ad9e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f61da528422a4951862daf94afe110ab' in {'3b74bef1dcb447a88367b10f8f328ada', '9c838b69870d40238d18af4dc1404407', '9f326375b5164fd3bb0580c86055ad9e', 'f61da528422a4951862daf94afe110ab'}
```
