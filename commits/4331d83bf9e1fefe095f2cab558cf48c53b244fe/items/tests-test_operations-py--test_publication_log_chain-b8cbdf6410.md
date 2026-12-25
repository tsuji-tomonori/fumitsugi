# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L253 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L254 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L255 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L262 active.get() is None → None is None
L263 not queue.send_message.called → not False
L267 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '073cb996-a69...-3e9779827c4e' == '073cb996-a69...-3e9779827c4e'
L274 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': 'e50ca128-a5bf-4cd0-91c3-24b423bc29fd'}]
L276 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L277 {str(e.trace) for e in events} == {request.aws_request_id} → {'073cb996-a6...3e9779827c4e'} == {'073cb996-a6...3e9779827c4e'}
L278 str(events[-1].requestId) == worker_request.aws_request_id → 'fc4e0d6c-405...-546d5e46bddc' == 'fc4e0d6c-405...-546d5e46bddc'
L279 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L290 trace in message → '073cb996-a69d-4348-a2c4-3e9779827c4e' in '障害分類：非同期\n要求ID：fc4e0d6c-405a-4d11-b31b-546d5e46bddc\n相関ID：073cb996-a69d-4348-a2c4-3e9779827c4e\n障害ログ件数：1（今回の購読配信内・重複行...b996-a69d-4348-a2c4-3e9779827c4e"\n調査時間帯：記録なし\nログの原文は閲覧権限のある運用担当者だけが確認してください。\nログのリンクを生成できません。運用担当者が該当ロググループを確認してください。'
L291 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
L298 caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC → (40 == 40 and <Failure.ASYN...\u540c\u671f'> == <Failure.ASYN...\u540c\u671f'>
L302 worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []} → {'batchItemFailures': []} == {'batchItemFailures': []}
L305 (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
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
