# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ae7c8f1978424e48b6d98e3dc55acf78' in {'ae7c8f1978424e48b6d98e3dc55acf78', 'c7dac33f4bec4832bbc0bfae7e820265'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd1322e3ba14b4ea4b75e16de987f85d6' not in {'ae7c8f1978424e48b6d98e3dc55acf78', 'c7dac33f4bec4832bbc0bfae7e820265'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ae7c8f1978424e48b6d98e3dc55acf78' not in {'c7dac33f4bec4832bbc0bfae7e820265', 'd625626ca78e44638672653aea873864'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd1322e3ba14b4ea4b75e16de987f85d6' in {'ae7c8f1978424e48b6d98e3dc55acf78', 'c7dac33f4bec4832bbc0bfae7e820265', 'd1322e3ba14b4ea4b75e16de987f85d6', 'd625626ca78e44638672653aea873864'}
```
