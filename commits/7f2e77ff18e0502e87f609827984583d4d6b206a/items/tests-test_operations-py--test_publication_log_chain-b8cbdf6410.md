# 同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

検査項目 `tests/test_operations.py::test_publication_log_chain`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L263 session and session_id(event(jti="renewed-token")) == session → ('daccf3500dd44e406edd68ea' and 'daccf3500dd44e406edd68ea' == 'daccf3500dd44e406edd68ea'
L264 session_id(event(sub="second-person")) != session → 'b412a2472c7f72170b9deb72' != 'daccf3500dd44e406edd68ea'
L265 session_id(event(origin_jti="new-login")) != session → 'd9d27d5ca67c15fbd513ad42' != 'daccf3500dd44e406edd68ea'
L272 active.get() is None → None is None
L273 not queue.send_message.called → not False
L277 wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id → 'dee8fbba-609...-de8d746de288' == 'dee8fbba-609...-de8d746de288'
L284 worker.consume({"Records": [record]}, worker_request)["batchItemFailures"] → [{'itemIdentifier': '7b1e008c-badf-44ba-b8fd-a863984977d3'}]
L286 [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX] → [<Operation.P...DEX: 'index'>] == [<Operation.P...DEX: 'index'>]
L287 {str(e.trace) for e in events} == {request.aws_request_id} → {'dee8fbba-60...de8d746de288'} == {'dee8fbba-60...de8d746de288'}
L288 str(events[-1].requestId) == worker_request.aws_request_id → '81b7f5de-dc8...-c81ffa185728' == '81b7f5de-dc8...-c81ffa185728'
L289 events[-1].session is None and events[-1].status == 500 → (None is None and 500 == 500)
L300 trace in message → 'dee8fbba-6094-4c47-a2d8-de8d746de288' in '障害分類：非同期\n要求ID：81b7f5de-dc80-47ca-ad80-c81ffa185728\n相関ID：dee8fbba-6094-4c47-a2d8-de8d746de288\n障害ログ件数：1（今回の購読配信内・重複行...fbba-6094-4c47-a2d8-de8d746de288"\n調査時間帯：記録なし\nログの原文は閲覧権限のある運用担当者だけが確認してください。\nログのリンクを生成できません。運用担当者が該当ロググループを確認してください。'
L301 not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    ) → not False
L308 caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC → (40 == 40 and <Failure.ASYN...\u540c\u671f'> == <Failure.ASYN...\u540c\u671f'>
L312 worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []} → {'batchItemFailures': []} == {'batchItemFailures': []}
L315 (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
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
