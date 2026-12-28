# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L262 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L263 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L264 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L271 active.get() is None → None is None
L272 not queue.send_message.called → not False
L276 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → '54c2425f-bc8...-519785ed0a4d' == '54c2425f-bc8...-519785ed0a4d'
L283 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '41b8a94d-0095-4cd4-95c9-a60201313f22'}]
L285 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L286 {str(e.trace) for e in events} == {request.aws_request_id} → {'54c2425f-bc...519785ed0a4d'} == {'54c2425f-bc...519785ed0a4d'}
L287 str(events[-1].requestId) == worker_request.aws_request_id → '109ac071-ab9...-c6c2b75d808f' == '109ac071-ab9...-c6c2b75d808f'
L288 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L299 trace in message → '54c2425f-bc8a-4c07-8219-519785ed0a4d' in '障害分類：非同期\n要求ID：109ac071-ab93-4292-8376-c6c2b75d808f\n相関ID：54c2425f-bc8a-4c07-8219-519785ed0a4d\n障害ログ件数：1（今回の購読配信内・重複行...425f-bc8a-4c07-8219-519785ed0a4d"\n調査時間帯：記録なし\nログの原文は閲覧権限のある運用担当者だけが確認してください。\nログのリンクを生成できません。運用担当者が該当ロググループを確認してください。'
L300 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
L307 caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC → (40 == 40 and <Failure.ASYN...\u540c\u671f'> == <Failure.ASYN...\u540c\u671f'>
L311 worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []} → {'batchItemFailures': []} == {'batchItemFailures': []}
L314 (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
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
