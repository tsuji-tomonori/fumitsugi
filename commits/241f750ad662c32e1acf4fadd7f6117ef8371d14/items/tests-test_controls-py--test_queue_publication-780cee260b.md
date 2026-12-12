# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → 'c8706780-f72...-e6f90156151f' == 'c8706780-f72...-e6f90156151f'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('47f667aec40e47028c98e16fa2516a55' and 1 == 1)
```
