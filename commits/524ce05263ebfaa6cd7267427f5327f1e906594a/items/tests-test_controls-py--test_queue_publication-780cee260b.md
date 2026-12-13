# 公開版に対応する索引メッセージだけを遅延配信する。

検査項目 `tests/test_controls.py::test_queue_publication`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L90 str(UUID(trace)) == trace → '34b90f7e-548...-d503d641c2ce' == '34b90f7e-548...-d503d641c2ce'
L93 not queue.send_message.called → not False
L102 waiting["draft"] and queue.send_message.call_count == 1 → ('0c3ca3eeed3740cd8cce7a2a71594405' and 1 == 1)
```
