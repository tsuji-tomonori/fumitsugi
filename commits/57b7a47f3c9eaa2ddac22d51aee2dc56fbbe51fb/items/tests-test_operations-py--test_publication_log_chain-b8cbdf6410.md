# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L248 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L249 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L250 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L257 active.get() is None → None is None
L258 not queue.send_message.called → not False
L262 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '3466ebb8-19a...-f0898ba7eb27' == '3466ebb8-19a...-f0898ba7eb27'
L269 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'd193fd70-e24d-499a-b79d-82c1bf27e52e'}]
L271 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L272 {str(e.trace) for e in events} == {request.aws_request_id} → {'3466ebb8-19...f0898ba7eb27'} == {'3466ebb8-19...f0898ba7eb27'}
L273 str(events[-1].requestId) == worker_request.aws_request_id → '0d343fcf-8e6...-05c2dce934f5' == '0d343fcf-8e6...-05c2dce934f5'
L274 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L285 trace in message → '3466ebb8-19a8-4a6e-aab2-f0898ba7eb27' in '障害分類：非同期\n要求ID：0d343fcf-8e62-475c-9485-05c2dce934f5\n相関ID：3466ebb8-19a8-4a6e-aab2-f0898ba7eb27\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L286 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
