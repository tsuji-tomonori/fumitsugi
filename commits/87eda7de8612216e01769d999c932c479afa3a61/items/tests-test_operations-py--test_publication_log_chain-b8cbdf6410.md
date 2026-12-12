# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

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
L186 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '6760016c-ca1...-648986d2912b' == '6760016c-ca1...-648986d2912b'
L193 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '9e3af206-70d6-4477-b981-765d6abb1d02'}]
L195 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L196 {str(e.trace) for e in events} == {request.aws_request_id} → {'6760016c-ca...648986d2912b'} == {'6760016c-ca...648986d2912b'}
L197 str(events[-1].requestId) == worker_request.aws_request_id → '53de3cec-2df...-635c3939a30c' == '53de3cec-2df...-635c3939a30c'
L198 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L209 trace in message → '6760016c-ca1e-4eef-910f-648986d2912b' in '障害分類：非同期\n要求ID：53de3cec-2df7-4bf8-8dea-635c3939a30c\n相関ID：6760016c-ca1e-4eef-910f-648986d2912b\nhttps://test.console.aws.amazon.com/cloudwatch/home?region=test#logsV2:log-groups/log-group/$2Flog/log-events/worker'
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
