# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L174 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L175 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L176 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L183 active.get() is None → None is None
L184 not queue.send_message.called → not False
L188 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '23227b8f-d68...-0aefa14bac30' == '23227b8f-d68...-0aefa14bac30'
L195 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '6b422306-98c8-4c2b-a1dd-e3ffd7fc7b76'}]
L197 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L198 {str(e.trace) for e in events} == {request.aws_request_id} → {'23227b8f-d6...0aefa14bac30'} == {'23227b8f-d6...0aefa14bac30'}
L199 str(events[-1].requestId) == worker_request.aws_request_id → '7f26e73c-125...-704325d49afb' == '7f26e73c-125...-704325d49afb'
L200 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L211 trace in message → '23227b8f-d68c-481b-bc35-0aefa14bac30' in '障害分類：非同期\n要求ID：7f26e73c-125f-4053-bad5-704325d49afb\n相関ID：23227b8f-d68c-481b-bc35-0aefa14bac30\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L212 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
