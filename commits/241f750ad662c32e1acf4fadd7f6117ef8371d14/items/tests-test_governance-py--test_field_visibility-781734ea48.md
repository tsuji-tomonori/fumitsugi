# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bdacbf384cde478fa68cbdd24a1b2ffb' in {'9c4006385e0044da960fcbe5772a64a6', 'bdacbf384cde478fa68cbdd24a1b2ffb'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '77d3ee3fc3844d789f81c21075a268ad' not in {'9c4006385e0044da960fcbe5772a64a6', 'bdacbf384cde478fa68cbdd24a1b2ffb'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bdacbf384cde478fa68cbdd24a1b2ffb' not in {'2d4c8d14c25e421084860de05db051a6', '9c4006385e0044da960fcbe5772a64a6'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '77d3ee3fc3844d789f81c21075a268ad' in {'2d4c8d14c25e421084860de05db051a6', '77d3ee3fc3844d789f81c21075a268ad', '9c4006385e0044da960fcbe5772a64a6', 'bdacbf384cde478fa68cbdd24a1b2ffb'}
```
