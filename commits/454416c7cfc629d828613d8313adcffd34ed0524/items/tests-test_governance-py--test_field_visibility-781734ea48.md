# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '4f907435a6624dc2a19b13ad8e9b1df0' in {'4f907435a6624dc2a19b13ad8e9b1df0', '5100bc91951a43428531c59da0611f82'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f1cf69c4c37a460fbb5edc85b754e77b' not in {'4f907435a6624dc2a19b13ad8e9b1df0', '5100bc91951a43428531c59da0611f82'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '4f907435a6624dc2a19b13ad8e9b1df0' not in {'5100bc91951a43428531c59da0611f82', '67d81ea84e4446b9abd4d83450458d92'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f1cf69c4c37a460fbb5edc85b754e77b' in {'4f907435a6624dc2a19b13ad8e9b1df0', '5100bc91951a43428531c59da0611f82', '67d81ea84e4446b9abd4d83450458d92', 'f1cf69c4c37a460fbb5edc85b754e77b'}
```
