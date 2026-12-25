# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L249 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L250 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L251 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L258 active.get() is None → None is None
L259 not queue.send_message.called → not False
L263 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → 'd1a80887-d84...-71536ca38bb2' == 'd1a80887-d84...-71536ca38bb2'
L270 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'ed6ce637-9d0c-4045-908c-5c7753738a1a'}]
L272 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L273 {str(e.trace) for e in events} == {request.aws_request_id} → {'d1a80887-d8...71536ca38bb2'} == {'d1a80887-d8...71536ca38bb2'}
L274 str(events[-1].requestId) == worker_request.aws_request_id → 'ed03e185-3db...-c31175dada6a' == 'ed03e185-3db...-c31175dada6a'
L275 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L286 trace in message → 'd1a80887-d84a-46df-95d8-71536ca38bb2' in '障害分類：非同期\n要求ID：ed03e185-3db2-4724-9813-c31175dada6a\n相関ID：d1a80887-d84a-46df-95d8-71536ca38bb2\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L287 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
L294 caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC → (40 == 40 and <Failure.ASYN...\u540c\u671f'> == <Failure.ASYN...\u540c\u671f'>
L298 worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []} → {'batchItemFailures': []} == {'batchItemFailures': []}
L301 (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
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
