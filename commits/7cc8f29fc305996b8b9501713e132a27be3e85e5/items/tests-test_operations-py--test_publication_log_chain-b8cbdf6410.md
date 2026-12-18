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
L262 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '2b1ef7ea-f2b...-c8d9cf2b35b9' == '2b1ef7ea-f2b...-c8d9cf2b35b9'
L269 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '43080207-c872-43c0-b2c6-76c4c15e8d90'}]
L271 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L272 {str(e.trace) for e in events} == {request.aws_request_id} → {'2b1ef7ea-f2...c8d9cf2b35b9'} == {'2b1ef7ea-f2...c8d9cf2b35b9'}
L273 str(events[-1].requestId) == worker_request.aws_request_id → 'dfd2e173-9d1...-27f47d7ef90d' == 'dfd2e173-9d1...-27f47d7ef90d'
L274 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L285 trace in message → '2b1ef7ea-f2ba-4503-b4bc-c8d9cf2b35b9' in '障害分類：非同期\n要求ID：dfd2e173-9d1a-44ea-95e5-27f47d7ef90d\n相関ID：2b1ef7ea-f2ba-4503-b4bc-c8d9cf2b35b9\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L286 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
L293 caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC → (40 == 40 and <Failure.ASYN...\u540c\u671f'> == <Failure.ASYN...\u540c\u671f'>
L297 worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []} → {'batchItemFailures': []} == {'batchItemFailures': []}
L300 (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
        Operation.INDEX,
        200,
        None,
        logging.INFO,
    ) → (<Operation.I...200, None, 20) == (<Operation.I...200, None, 20)
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
