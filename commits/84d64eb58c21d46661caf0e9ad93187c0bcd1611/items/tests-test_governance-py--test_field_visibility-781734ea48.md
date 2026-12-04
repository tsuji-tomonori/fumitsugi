# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f23d47e1d7ed4b53a834ab764c7f5ed8' in {'2a2f4896d9cb484ca44fdc97dc827df1', 'f23d47e1d7ed4b53a834ab764c7f5ed8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4b441f9f9c2a4b63a224ae3b4998b8b5' not in {'2a2f4896d9cb484ca44fdc97dc827df1', 'f23d47e1d7ed4b53a834ab764c7f5ed8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f23d47e1d7ed4b53a834ab764c7f5ed8' not in {'2a2f4896d9cb484ca44fdc97dc827df1', 'f8683aefadf7486d8181414a377feecb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4b441f9f9c2a4b63a224ae3b4998b8b5' in {'2a2f4896d9cb484ca44fdc97dc827df1', '4b441f9f9c2a4b63a224ae3b4998b8b5', 'f23d47e1d7ed4b53a834ab764c7f5ed8', 'f8683aefadf7486d8181414a377feecb'}
```
