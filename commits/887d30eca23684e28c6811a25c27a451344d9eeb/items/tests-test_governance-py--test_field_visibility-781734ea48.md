# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '647b525bbb59437fb7f2fac15a8196b2' in {'647b525bbb59437fb7f2fac15a8196b2', 'ef61ab7e19e74107b3462a5ba4bfce45'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '3789bee9135b42bb8f6a3fea72bab3c9' not in {'647b525bbb59437fb7f2fac15a8196b2', 'ef61ab7e19e74107b3462a5ba4bfce45'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '647b525bbb59437fb7f2fac15a8196b2' not in {'3d099d40b1624fc9852bf8bbf5d4c952', 'ef61ab7e19e74107b3462a5ba4bfce45'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '3789bee9135b42bb8f6a3fea72bab3c9' in {'3789bee9135b42bb8f6a3fea72bab3c9', '3d099d40b1624fc9852bf8bbf5d4c952', '647b525bbb59437fb7f2fac15a8196b2', 'ef61ab7e19e74107b3462a5ba4bfce45'}
```
