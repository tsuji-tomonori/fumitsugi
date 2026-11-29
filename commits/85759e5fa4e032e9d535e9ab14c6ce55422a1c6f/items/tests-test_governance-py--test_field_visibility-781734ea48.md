# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e8cb6d22604842d38b1aba5788ec8cb4' in {'e8cb6d22604842d38b1aba5788ec8cb4', 'fcc72386713a47d1bff801d5ed7841fb'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bb4fe4696ec4438dba518a8642b3bb9a' not in {'e8cb6d22604842d38b1aba5788ec8cb4', 'fcc72386713a47d1bff801d5ed7841fb'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e8cb6d22604842d38b1aba5788ec8cb4' not in {'b8635755d8234e32ab4bce2c36acde01', 'fcc72386713a47d1bff801d5ed7841fb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bb4fe4696ec4438dba518a8642b3bb9a' in {'b8635755d8234e32ab4bce2c36acde01', 'bb4fe4696ec4438dba518a8642b3bb9a', 'e8cb6d22604842d38b1aba5788ec8cb4', 'fcc72386713a47d1bff801d5ed7841fb'}
```
