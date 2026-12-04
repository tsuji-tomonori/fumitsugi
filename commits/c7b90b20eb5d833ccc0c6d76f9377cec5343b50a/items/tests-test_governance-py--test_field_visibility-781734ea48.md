# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1d1d818208a341ec822faf397377f8ef' in {'0cfe142b5e58419bbb5079a39f33782d', '1d1d818208a341ec822faf397377f8ef'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a5cd119aaf6d48229775afef6aa21301' not in {'0cfe142b5e58419bbb5079a39f33782d', '1d1d818208a341ec822faf397377f8ef'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1d1d818208a341ec822faf397377f8ef' not in {'0cfe142b5e58419bbb5079a39f33782d', 'b8823156f6644d3f973734bfd8428864'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a5cd119aaf6d48229775afef6aa21301' in {'0cfe142b5e58419bbb5079a39f33782d', '1d1d818208a341ec822faf397377f8ef', 'a5cd119aaf6d48229775afef6aa21301', 'b8823156f6644d3f973734bfd8428864'}
```
