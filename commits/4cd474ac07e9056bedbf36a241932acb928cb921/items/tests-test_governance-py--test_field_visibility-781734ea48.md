# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ef20345b5ec44585b0650d229839255f' in {'2a45ca2e42134cb59e7049772134c26b', 'ef20345b5ec44585b0650d229839255f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5b527ae40129431aa488e694bd73ebe0' not in {'2a45ca2e42134cb59e7049772134c26b', 'ef20345b5ec44585b0650d229839255f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ef20345b5ec44585b0650d229839255f' not in {'2a45ca2e42134cb59e7049772134c26b', 'dcaeb87acc0743dfa3456312af40b997'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5b527ae40129431aa488e694bd73ebe0' in {'2a45ca2e42134cb59e7049772134c26b', '5b527ae40129431aa488e694bd73ebe0', 'dcaeb87acc0743dfa3456312af40b997', 'ef20345b5ec44585b0650d229839255f'}
```
