# 索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。

検査項目 `tests/test_storage.py::test_worker_retries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L156 sent == [] and events == [] → ([] == []
L147 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L147 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L159 [s["MessageBody"] for s in sent] == ["ok", "broken"] → ['ok', 'broken'] == ['ok', 'broken']
L160 sent[0] == {
        "QueueUrl": "synthetic://queue",
        "DelaySeconds": 60,
        "MessageBody": "ok",
        "MessageAttributes": {"trace": {"DataType": "String", "StringValue": "trace-a"}},
    } → {'QueueUrl': ...: 'trace-a'}}} == {'QueueUrl': ...: 'trace-a'}}}
L166 emitted == [(Operation.PUBLICATION, 503, Failure.ASYNC)] → [(<Operation....SYNC: '非同期'>)] == [(<Operation....SYNC: '非同期'>)]
L131 write is True → True is True
L169 events == ["begin", "commit"] and calls == [] → (['begin', 'commit'] == ['begin', 'commit']
L131 write is True → True is True
L179 events[-1] == "commit" → 'commit' == 'commit'
L131 write is True → True is True
L179 events[-1] == "commit" → 'commit' == 'commit'
L131 write is True → True is True
L186 delivered == ["a", "b"] and {row["id"]: row["retry_at"] for row in db.rows("outbox")} == {
        "a": 1300,
        "b": 1300,
        "later": 1100,
    } → (['a', 'b'] == ['a', 'b']
L191 calls == [("put", "outbox", "a"), ("put", "outbox", "b")] → [('put', 'out...outbox', 'b')] == [('put', 'out...outbox', 'b')]
L131 write is True → True is True
L195 events[-1] == "failure" and emitted[-1] == (Operation.PUBLICATION, 503, Failure.ASYNC) → ('failure' == 'failure'
L196 delivered == ["a", "b"] → ['a', 'b'] == ['a', 'b']
L131 write is True → True is True
L236 calls == [] and requests == [] → ([] == []
L131 write is True → True is True
L131 write is True → True is True
L239 calls == [("remove", "outbox", "stale"), ("remove", "outbox", "missing-doc")] → [('remove', '...missing-doc')] == [('remove', '...missing-doc')]
L131 write is True → True is True
L242 calls == [("put", "index", "plain"), ("put", "notice", "plain"), ("remove", "outbox", "plain")] → [('put', 'ind...ox', 'plain')] == [('put', 'ind...ox', 'plain')]
L243 records["index", "plain"] == {
        "id": "plain",
        "sections": bodies["plain"]["sections"],
        "model_embeddings": [[1, 0]],
        "encoder": "合成モデル",
    } → {'id': 'plain...der': '合成モデル'} == {'id': 'plain...der': '合成モデル'}
L249 records["notice", "plain"] == {"id": "plain", "document": "doc-plain"} → {'id': 'plain...: 'doc-plain'} == {'id': 'plain...: 'doc-plain'}
L131 write is True → True is True
L252 calls == [("put", "index", "native"), ("put", "notice", "native"), ("remove", "outbox", "native")] → [('put', 'ind...x', 'native')] == [('put', 'ind...x', 'native')]
L259 indexed["native_source"] == receipt → {'version': 2...0886f832a124'} == {'version': 2...0886f832a124'}
L260 indexed["native_projection"] == {
        "version": 1,
        "count": len(projected),
        "digest": hashlib.sha256(raw).hexdigest(),
    } → {'version': 1...2140d1c709a9'} == {'version': 1...2140d1c709a9'}
L265 requests[-1][1] == "検索文書: " and not any("<!--" in text for text in requests[-1][0]) → ('\u691c\u7d22\u6587\u66f8: ' == '\u691c\u7d22\u6587\u66f8: '
L131 write is True → True is True
L268 records["index", "unverified"]["native_source"] is None → None is None
L269 records["index", "unverified"]["native_projection"] == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    } → {'version': 1...991b7852b855'} == {'version': 1...991b7852b855'}
L131 write is True → True is True
期待した例外 OSError → synthetic encoder failure
L277 events[-1] == "failure" and calls == [] and ("outbox", "failure") in records → ('failure' == 'failure'
L278 ("index", "failure") not in records and ("notice", "failure") not in records → (('index', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'): {'id': ...'id': 'doc-failure', 'published': 'failure'}, ('outbox', 'failure'): {'id': 'failure', 'document': 'doc-failure'}, ...} and ('notice', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaa
L286 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
