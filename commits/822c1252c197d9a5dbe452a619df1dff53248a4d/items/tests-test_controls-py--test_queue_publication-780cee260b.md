# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → 'f210efeb-d25...-cb50b2341f5d' == 'f210efeb-d25...-cb50b2341f5d'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('3cf6a63f16bc414cad3372ec1612c28b' and 1 == 1)
```
