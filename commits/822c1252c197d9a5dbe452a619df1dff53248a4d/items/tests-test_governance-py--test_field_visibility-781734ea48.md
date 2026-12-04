# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '94eda9890c92403baf74481eec64e70a' in {'94eda9890c92403baf74481eec64e70a', 'eeee9d14aa62436d97fd8a3c09b19f9c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bc0891a5c53e452293bcfee00dcce490' not in {'94eda9890c92403baf74481eec64e70a', 'eeee9d14aa62436d97fd8a3c09b19f9c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '94eda9890c92403baf74481eec64e70a' not in {'073205d5914e4b04a8e9dcb496a014a8', 'eeee9d14aa62436d97fd8a3c09b19f9c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bc0891a5c53e452293bcfee00dcce490' in {'073205d5914e4b04a8e9dcb496a014a8', '94eda9890c92403baf74481eec64e70a', 'bc0891a5c53e452293bcfee00dcce490', 'eeee9d14aa62436d97fd8a3c09b19f9c'}
```
