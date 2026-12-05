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
L182 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '30be09d0-89d...-21b7b805c0ce' == '30be09d0-89d...-21b7b805c0ce'
L189 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '8dcde45f-025c-475c-b5a3-1bb40c145704'}]
L191 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L192 {str(e.trace) for e in events} == {request.aws_request_id} → {'30be09d0-89...21b7b805c0ce'} == {'30be09d0-89...21b7b805c0ce'}
L193 str(events[-1].requestId) == worker_request.aws_request_id → '00a2403f-cf2...-104df2a06cd9' == '00a2403f-cf2...-104df2a06cd9'
L194 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L205 trace in message → '30be09d0-89d0-4622-86ce-21b7b805c0ce' in '障害分類：非同期\n要求ID：00a2403f-cf29-4c30-8d07-104df2a06cd9\n相関ID：30be09d0-89d0-4622-86ce-21b7b805c0ce\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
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
