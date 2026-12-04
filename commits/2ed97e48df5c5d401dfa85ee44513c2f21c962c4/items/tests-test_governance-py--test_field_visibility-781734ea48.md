# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3e0c203bed7c4706a6f543ce41d4f66b' in {'3e0c203bed7c4706a6f543ce41d4f66b', 'a7abbce532ff4c119054f64418289413'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4a7aff9ebbe44e9b86ab1349cd16b8f8' not in {'3e0c203bed7c4706a6f543ce41d4f66b', 'a7abbce532ff4c119054f64418289413'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3e0c203bed7c4706a6f543ce41d4f66b' not in {'5c8f2d3dd3004292b590b422d0eb5ebd', 'a7abbce532ff4c119054f64418289413'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4a7aff9ebbe44e9b86ab1349cd16b8f8' in {'3e0c203bed7c4706a6f543ce41d4f66b', '4a7aff9ebbe44e9b86ab1349cd16b8f8', '5c8f2d3dd3004292b590b422d0eb5ebd', 'a7abbce532ff4c119054f64418289413'}
```
