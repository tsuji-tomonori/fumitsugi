# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L172 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L173 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L174 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L181 active.get() is None → None is None
L182 not queue.send_message.called → not False
L186 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '0e4378f8-b76...-55b1a1b89152' == '0e4378f8-b76...-55b1a1b89152'
L193 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'c75191b0-0571-4bb5-83f5-7de587559d42'}]
L195 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L196 {str(e.trace) for e in events} == {request.aws_request_id} → {'0e4378f8-b7...55b1a1b89152'} == {'0e4378f8-b7...55b1a1b89152'}
L197 str(events[-1].requestId) == worker_request.aws_request_id → '1fd29950-ee9...-0d6c6d02a669' == '1fd29950-ee9...-0d6c6d02a669'
L198 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L209 trace in message → '0e4378f8-b76d-4492-8977-55b1a1b89152' in '障害分類：非同期\n要求ID：1fd29950-ee9d-4b79-b3dc-0d6c6d02a669\n相関ID：0e4378f8-b76d-4492-8977-55b1a1b89152\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
L210 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
期待した例外 ValidationError → 1 validation error for Event
```
