# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → '76bda5d4-593...-dc4c19fa6d17' == '76bda5d4-593...-dc4c19fa6d17'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('21b53aa75e3f42118467fac7c07cee10' and 1 == 1)
```
