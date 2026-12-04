# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7cf920d1e6484a6393a8a02c6d50e649' in {'7cf920d1e6484a6393a8a02c6d50e649', '9b5cb26a37964e8c926176ed077abbc1'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd5fa691256ac429d90f2ef9097e7ae5b' not in {'7cf920d1e6484a6393a8a02c6d50e649', '9b5cb26a37964e8c926176ed077abbc1'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7cf920d1e6484a6393a8a02c6d50e649' not in {'9b5cb26a37964e8c926176ed077abbc1', 'eae8065d523d40dd828dd77f24934b3c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd5fa691256ac429d90f2ef9097e7ae5b' in {'7cf920d1e6484a6393a8a02c6d50e649', '9b5cb26a37964e8c926176ed077abbc1', 'd5fa691256ac429d90f2ef9097e7ae5b', 'eae8065d523d40dd828dd77f24934b3c'}
```
