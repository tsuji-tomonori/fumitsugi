# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → 'd5d71de1-c4f...-bef3e025e7b9' == 'd5d71de1-c4f...-bef3e025e7b9'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('d51320c5e811462992f46ea23392731d' and 1 == 1)
```
