# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'db6a9c9977734dad9f146edd8f5ea88e' in {'6e7cf147a3f949dca652d585362b4355', 'db6a9c9977734dad9f146edd8f5ea88e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '66f9cdefb5494db0af30d79f73ac9037' not in {'6e7cf147a3f949dca652d585362b4355', 'db6a9c9977734dad9f146edd8f5ea88e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'db6a9c9977734dad9f146edd8f5ea88e' not in {'63f2130b873d4710ab30e3d36717314f', '6e7cf147a3f949dca652d585362b4355'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '66f9cdefb5494db0af30d79f73ac9037' in {'63f2130b873d4710ab30e3d36717314f', '66f9cdefb5494db0af30d79f73ac9037', '6e7cf147a3f949dca652d585362b4355', 'db6a9c9977734dad9f146edd8f5ea88e'}
```
