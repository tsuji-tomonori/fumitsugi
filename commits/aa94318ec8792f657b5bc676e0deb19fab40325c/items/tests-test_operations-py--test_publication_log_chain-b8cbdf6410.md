# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L170 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L171 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L172 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L179 active.get() is None → None is None
L182 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '11dd083f-3e0...-b3145463b341' == '11dd083f-3e0...-b3145463b341'
L189 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'ca549909-8912-4597-842e-57907aecbd7b'}]
L191 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L192 {str(e.trace) for e in events} == {request.aws_request_id} → {'11dd083f-3e...b3145463b341'} == {'11dd083f-3e...b3145463b341'}
L193 str(events[-1].requestId) == worker_request.aws_request_id → '941e02aa-1f0...-509ba32daa5f' == '941e02aa-1f0...-509ba32daa5f'
L194 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L205 trace in message → '11dd083f-3e08-4764-8d7a-b3145463b341' in 'エラー 1件\nリクエストまたはイベントID：11dd083f-3e08-4764-8d7a-b3145463b341\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L206 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
