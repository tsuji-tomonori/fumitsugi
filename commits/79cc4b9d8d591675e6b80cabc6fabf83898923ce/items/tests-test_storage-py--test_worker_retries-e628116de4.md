# 索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。

検査項目 `tests/test_storage.py::test_worker_retries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L153 sent == [] and events == [] → ([] == []
L144 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L144 service == "sqs" and kwargs["config"].connect_timeout == 1 → ('sqs' == 'sqs'
L156 [s["MessageBody"] for s in sent] == ["ok", "broken"] → ['ok', 'broken'] == ['ok', 'broken']
L157 sent[0] == {
        "QueueUrl": "synthetic://queue",
        "DelaySeconds": 60,
        "MessageBody": "ok",
        "MessageAttributes": {"trace": {"DataType": "String", "StringValue": "trace-a"}},
    } → {'QueueUrl': ...: 'trace-a'}}} == {'QueueUrl': ...: 'trace-a'}}}
L163 emitted == [(Operation.PUBLICATION, 503, Failure.ASYNC)] → [(<Operation....SYNC: '非同期'>)] == [(<Operation....SYNC: '非同期'>)]
L128 write is True → True is True
L166 events == ["begin", "commit"] and calls == [] → (['begin', 'commit'] == ['begin', 'commit']
L128 write is True → True is True
L176 events[-1] == "commit" → 'commit' == 'commit'
L128 write is True → True is True
L176 events[-1] == "commit" → 'commit' == 'commit'
L128 write is True → True is True
L183 delivered == ["a", "b"] and {row["id"]: row["retry_at"] for row in db.rows("outbox")} == {
        "a": 1300,
        "b": 1300,
        "later": 1100,
    } → (['a', 'b'] == ['a', 'b']
L188 calls == [("put", "outbox", "a"), ("put", "outbox", "b")] → [('put', 'out...outbox', 'b')] == [('put', 'out...outbox', 'b')]
L128 write is True → True is True
L192 events[-1] == "failure" and emitted[-1] == (Operation.PUBLICATION, 503, Failure.ASYNC) → ('failure' == 'failure'
L193 delivered == ["a", "b"] → ['a', 'b'] == ['a', 'b']
L128 write is True → True is True
L231 calls == [] and requests == [] → ([] == []
L128 write is True → True is True
L128 write is True → True is True
L234 calls == [("remove", "outbox", "stale"), ("remove", "outbox", "missing-doc")] → [('remove', '...missing-doc')] == [('remove', '...missing-doc')]
L128 write is True → True is True
L237 calls == [("put", "index", "plain"), ("put", "notice", "plain"), ("remove", "outbox", "plain")] → [('put', 'ind...ox', 'plain')] == [('put', 'ind...ox', 'plain')]
L238 records["index", "plain"] == {
        "id": "plain",
        "sections": bodies["plain"]["sections"],
        "model_embeddings": [[1, 0]],
        "encoder": "合成モデル",
    } → {'id': 'plain...der': '合成モデル'} == {'id': 'plain...der': '合成モデル'}
L244 records["notice", "plain"] == {"id": "plain", "document": "doc-plain"} → {'id': 'plain...: 'doc-plain'} == {'id': 'plain...: 'doc-plain'}
L128 write is True → True is True
L247 calls == [("put", "index", "native"), ("put", "notice", "native"), ("remove", "outbox", "native")] → [('put', 'ind...x', 'native')] == [('put', 'ind...x', 'native')]
L254 indexed["native_source"] == receipt → {'version': 1...7394c8173b6b'} == {'version': 1...7394c8173b6b'}
L255 indexed["native_projection"] == {
        "version": 1,
        "count": len(projected),
        "digest": hashlib.sha256(raw).hexdigest(),
    } → {'version': 1...bf0257309607'} == {'version': 1...bf0257309607'}
L260 requests[-1][1] == "検索文書: " and not any("<!--" in text for text in requests[-1][0]) → ('\u691c\u7d22\u6587\u66f8: ' == '\u691c\u7d22\u6587\u66f8: '
L128 write is True → True is True
L263 records["index", "unverified"]["native_source"] is None → None is None
L264 records["index", "unverified"]["native_projection"] == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    } → {'version': 1...991b7852b855'} == {'version': 1...991b7852b855'}
L128 write is True → True is True
期待した例外 OSError → synthetic encoder failure
L272 events[-1] == "failure" and calls == [] and ("outbox", "failure") in records → ('failure' == 'failure'
L273 ("index", "failure") not in records and ("notice", "failure") not in records → (('index', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'): {'id': ...'id': 'doc-failure', 'published': 'failure'}, ('outbox', 'failure'): {'id': 'failure', 'document': 'doc-failure'}, ...} and ('notice', 'failure') not in {('doc', 'doc-plain'): {'id': 'doc-plain', 'published': 'plain'}, ('doc', 'aaaaaaaaaaaaaaaaaaaaaa
L281 response["batchItemFailures"] == [{"itemIdentifier": "unavailable"}] → [{'itemIdenti...unavailable'}] == [{'itemIdenti...unavailable'}]
```
