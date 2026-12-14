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
L262 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '8f731997-835...-8230bc6d9f22' == '8f731997-835...-8230bc6d9f22'
L269 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '050d3654-5b8e-42e6-8a58-979d9c20be2c'}]
L271 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L272 {str(e.trace) for e in events} == {request.aws_request_id} → {'8f731997-83...8230bc6d9f22'} == {'8f731997-83...8230bc6d9f22'}
L273 str(events[-1].requestId) == worker_request.aws_request_id → 'f770e610-bad...-58580adefd46' == 'f770e610-bad...-58580adefd46'
L274 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L285 trace in message → '8f731997-835f-4407-b44a-8230bc6d9f22' in '障害分類：非同期\n要求ID：f770e610-bad1-46be-91b6-58580adefd46\n相関ID：8f731997-835f-4407-b44a-8230bc6d9f22\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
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
