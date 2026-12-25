# 索引に失敗したメッセージだけを再配信する。

検査項目 `tests/test_storage.py::test_worker_retries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
