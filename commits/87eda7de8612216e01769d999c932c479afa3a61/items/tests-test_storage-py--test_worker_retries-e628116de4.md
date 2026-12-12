# 索引に失敗したメッセージだけを再配信する。

検査項目 `tests/test_storage.py::test_worker_retries`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L85 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
