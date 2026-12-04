# 同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。

検査項目 `tests/test_operations.py::test_api_trace`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L24 first["session"] == second["session"] and len(first["session"]) == 24 → ('c3756d4f2b58e592b7f5a1db' == 'c3756d4f2b58e592b7f5a1db'
L25 second["requestId"] == "second" and second["status"] == 503 → ('second' == 'second'
L26 other["session"] is None → None is None
L27 caplog.records[1].levelno == logging.ERROR → 40 == 40
L28 all(value not in caplog.text for value in claims.values()) → True
```
