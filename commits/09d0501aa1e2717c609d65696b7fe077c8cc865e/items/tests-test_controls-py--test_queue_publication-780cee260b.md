# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → 'f6c89a13-cf5...-241c685bdb95' == 'f6c89a13-cf5...-241c685bdb95'
L93 not queue.send_message.called → not False
L102 waiting["draft"] and queue.send_message.call_count == 1 → ('c10f34c6f16a4ba5ae5d954b16f9e062' and 1 == 1)
```
