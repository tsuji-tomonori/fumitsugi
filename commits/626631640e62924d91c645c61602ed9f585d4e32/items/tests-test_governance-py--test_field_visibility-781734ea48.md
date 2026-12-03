# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bcaa61910383474d86bb5b660224ae0d' in {'ba86299a15354da6b5323e899783ddb1', 'bcaa61910383474d86bb5b660224ae0d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '02384327805048dcae66ead9e0535ea9' not in {'ba86299a15354da6b5323e899783ddb1', 'bcaa61910383474d86bb5b660224ae0d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bcaa61910383474d86bb5b660224ae0d' not in {'80bc234b54764e96bc1789b216e7973f', 'ba86299a15354da6b5323e899783ddb1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '02384327805048dcae66ead9e0535ea9' in {'02384327805048dcae66ead9e0535ea9', '80bc234b54764e96bc1789b216e7973f', 'ba86299a15354da6b5323e899783ddb1', 'bcaa61910383474d86bb5b660224ae0d'}
```
