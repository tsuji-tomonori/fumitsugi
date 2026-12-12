# 索引に失敗したメッセージだけを再配信する。

検査項目 `tests/test_storage.py::test_worker_retries`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L85 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
