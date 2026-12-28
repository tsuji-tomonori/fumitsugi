# 索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。

検査項目 `tests/test_storage.py::test_worker_retries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L155 sent == [] and events == [] → ([] == []
L146 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L146 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L158 [s["MessageBody"] for s in sent] == ["ok", "broken"] → ['ok', 'broken'] == ['ok', 'broken']
L159 sent[0] == {
        "QueueUrl": "synthetic://queue",
        "DelaySeconds": 60,
        "MessageBody": "ok",
        "MessageAttributes": {"trace": {"DataType": "String", "StringValue": "trace-a"}},
    } → {'QueueUrl': ...: 'trace-a'}}} == {'QueueUrl': ...: 'trace-a'}}}
L165 emitted == [(Operation.PUBLICATION, 503, Failure.ASYNC)] → [(<Operation....SYNC: '非同期'>)] == [(<Operation....SYNC: '非同期'>)]
L130 write is True → True is True
L168 events == ["begin", "commit"] and calls == [] → (['begin', 'commit'] == ['begin', 'commit']
L130 write is True → True is True
L178 events[-1] == "commit" → 'commit' == 'commit'
L130 write is True → True is True
L178 events[-1] == "commit" → 'commit' == 'commit'
L130 write is True → True is True
L185 delivered == ["a", "b"] and {row["id"]: row["retry_at"] for row in db.rows("outbox")} == {
        "a": 1300,
        "b": 1300,
        "later": 1100,
    } → (['a', 'b'] == ['a', 'b']
L190 calls == [("put", "outbox", "a"), ("put", "outbox", "b")] → [('put', 'out...outbox', 'b')] == [('put', 'out...outbox', 'b')]
L130 write is True → True is True
L194 events[-1] == "failure" and emitted[-1] == (Operation.PUBLICATION, 503, Failure.ASYNC) → ('failure' == 'failure'
L195 delivered == ["a", "b"] → ['a', 'b'] == ['a', 'b']
L130 write is True → True is True
L235 calls == [] and requests == [] → ([] == []
L130 write is True → True is True
L130 write is True → True is True
L238 calls == [("remove", "outbox", "stale"), ("remove", "outbox", "missing-doc")] → [('remove', '...missing-doc')] == [('remove', '...missing-doc')]
L130 write is True → True is True
L241 calls == [("put", "index", "plain"), ("put", "notice", "plain"), ("remove", "outbox", "plain")] → [('put', 'ind...ox', 'plain')] == [('put', 'ind...ox', 'plain')]
L242 records["index", "plain"] == {
        "id": "plain",
        "sections": bodies["plain"]["sections"],
        "model_embeddings": [[1, 0]],
        "encoder": "合成モデル",
    } → {'id': 'plain...der': '合成モデル'} == {'id': 'plain...der': '合成モデル'}
L248 records["notice", "plain"] == {"id": "plain", "document": "doc-plain"} → {'id': 'plain...: 'doc-plain'} == {'id': 'plain...: 'doc-plain'}
L130 write is True → True is True
L251 calls == [("put", "index", "native"), ("put", "notice", "native"), ("remove", "outbox", "native")] → [('put', 'ind...x', 'native')] == [('put', 'ind...x', 'native')]
L258 indexed["native_source"] == receipt → {'version': 2...0886f832a124'} == {'version': 2...0886f832a124'}
L259 indexed["native_projection"] == {
        "version": 1,
        "count": len(projected),
        "digest": hashlib.sha256(raw).hexdigest(),
    } → {'version': 1...2140d1c709a9'} == {'version': 1...2140d1c709a9'}
L264 requests[-1][1] == "検索文書: " and not any("<!--" in text for text in requests[-1][0]) → ('\u691c\u7d22\u6587\u66f8: ' == '\u691c\u7d22\u6587\u66f8: '
L130 write is True → True is True
L267 records["index", "unverified"]["native_source"] is None → None is None
L268 records["index", "unverified"]["native_projection"] == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    } → {'version': 1...991b7852b855'} == {'version': 1...991b7852b855'}
L130 write is True → True is True
期待した例外 OSError → synthetic encoder failure
L276 events[-1] == "failure" and calls == [] and ("outbox", "failure") in records → ('failure' == 'failure'
L277 ("index", "failure") not in records and ("notice", "failure") not in records → (('index', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'): {'id': ...'id': 'doc-failure', 'published': 'failure'}, ('outbox', 'failure'): {'id': 'failure', 'document': 'doc-failure'}, ...} and ('notice', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaa
L285 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
