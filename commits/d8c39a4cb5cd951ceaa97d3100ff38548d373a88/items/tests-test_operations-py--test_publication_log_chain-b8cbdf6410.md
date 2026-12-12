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
L188 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '2e323e2d-1f9...-480a11df16b1' == '2e323e2d-1f9...-480a11df16b1'
L195 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '39c35ff3-d2b2-407b-b36a-5dd49355c4bb'}]
L197 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L198 {str(e.trace) for e in events} == {request.aws_request_id} → {'2e323e2d-1f...480a11df16b1'} == {'2e323e2d-1f...480a11df16b1'}
L199 str(events[-1].requestId) == worker_request.aws_request_id → '63049dae-52e...-41be8929409c' == '63049dae-52e...-41be8929409c'
L200 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L211 trace in message → '2e323e2d-1f90-4e29-ac22-480a11df16b1' in '障害分類：非同期\n要求ID：63049dae-52ec-451a-8338-41be8929409c\n相関ID：2e323e2d-1f90-4e29-ac22-480a11df16b1\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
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
