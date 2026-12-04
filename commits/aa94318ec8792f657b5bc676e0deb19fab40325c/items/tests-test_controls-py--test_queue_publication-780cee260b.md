# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L90 str(UUID(trace)) == trace → '006c5072-c0b...-ce78f2b00c14' == '006c5072-c0b...-ce78f2b00c14'
L98 waiting["draft"] and queue.send_message.call_count == 1 → ('e36616c14d0b478bae049ad4f6b2fdf1' and 1 == 1)
```
