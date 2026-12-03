# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c5097a0a5019494ea6a9d6e07d3dd649' in {'2df271738dd244cabfabbae1510981e4', 'c5097a0a5019494ea6a9d6e07d3dd649'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '39c4ee5e48154660aca4f634f632c644' not in {'2df271738dd244cabfabbae1510981e4', 'c5097a0a5019494ea6a9d6e07d3dd649'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c5097a0a5019494ea6a9d6e07d3dd649' not in {'2df271738dd244cabfabbae1510981e4', '59317d2d1b264dd08519ebfca2a3b999'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '39c4ee5e48154660aca4f634f632c644' in {'2df271738dd244cabfabbae1510981e4', '39c4ee5e48154660aca4f634f632c644', '59317d2d1b264dd08519ebfca2a3b999', 'c5097a0a5019494ea6a9d6e07d3dd649'}
```
