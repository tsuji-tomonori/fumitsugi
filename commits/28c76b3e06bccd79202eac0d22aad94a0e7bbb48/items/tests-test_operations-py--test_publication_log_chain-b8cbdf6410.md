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
L188 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → 'bcea16b2-6c3...-972d7cf6fd3f' == 'bcea16b2-6c3...-972d7cf6fd3f'
L195 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'cd01aa6b-95b7-42ca-bf3d-a3d11e7e7c40'}]
L197 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L198 {str(e.trace) for e in events} == {request.aws_request_id} → {'bcea16b2-6c...972d7cf6fd3f'} == {'bcea16b2-6c...972d7cf6fd3f'}
L199 str(events[-1].requestId) == worker_request.aws_request_id → 'f8cd742a-606...-01c64f827a6a' == 'f8cd742a-606...-01c64f827a6a'
L200 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L211 trace in message → 'bcea16b2-6c35-4044-be65-972d7cf6fd3f' in '障害分類：非同期\n要求ID：f8cd742a-6065-4b68-be34-01c64f827a6a\n相関ID：bcea16b2-6c35-4044-be65-972d7cf6fd3f\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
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
