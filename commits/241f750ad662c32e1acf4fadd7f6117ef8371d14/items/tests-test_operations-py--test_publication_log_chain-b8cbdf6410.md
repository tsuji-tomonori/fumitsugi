# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L172 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L173 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L174 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L181 active.get() is None → None is None
L184 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '5638c830-116...-f5a409a13c15' == '5638c830-116...-f5a409a13c15'
L191 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'f9e18803-7619-42c5-92bf-774e071db015'}]
L193 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L194 {str(e.trace) for e in events} == {request.aws_request_id} → {'5638c830-11...f5a409a13c15'} == {'5638c830-11...f5a409a13c15'}
L195 str(events[-1].requestId) == worker_request.aws_request_id → '0b54c3e8-a15...-37bae6f5287c' == '0b54c3e8-a15...-37bae6f5287c'
L196 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L207 trace in message → '5638c830-116c-4a65-9df6-f5a409a13c15' in '障害分類：非同期\n要求ID：0b54c3e8-a152-4a1f-905b-37bae6f5287c\n相関ID：5638c830-116c-4a65-9df6-f5a409a13c15\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L208 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
