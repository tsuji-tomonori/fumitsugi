# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → '4326d374-f47...-5212b7c283a7' == '4326d374-f47...-5212b7c283a7'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('151018a56bc4408d8c720e84ea84e6f8' and 1 == 1)
```
