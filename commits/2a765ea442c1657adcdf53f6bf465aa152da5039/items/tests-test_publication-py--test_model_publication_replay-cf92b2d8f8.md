# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7f0c3ce53802...e367dc88a5cdc' == '7f0c3ce53802...e367dc88a5cdc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f0c3ce5380...367dc88a5cdc'} == {'7f0c3ce5380...367dc88a5cdc'}
L246 stored["draft"] == revisions[draft] → '661b1d4ca379...c8919c0e8056b' == '661b1d4ca379...c8919c0e8056b'
L247 stored["published"] == revisions[published] → '7f0c3ce53802...e367dc88a5cdc' == '7f0c3ce53802...e367dc88a5cdc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f0c3ce5380...367dc88a5cdc'} == {'7f0c3ce5380...367dc88a5cdc'}
L246 stored["draft"] == revisions[draft] → '661b1d4ca379...c8919c0e8056b' == '661b1d4ca379...c8919c0e8056b'
L247 stored["published"] == revisions[published] → '7f0c3ce53802...e367dc88a5cdc' == '7f0c3ce53802...e367dc88a5cdc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f0c3ce5380...367dc88a5cdc'} == {'7f0c3ce5380...367dc88a5cdc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '661b1d4ca379...c8919c0e8056b' == '661b1d4ca379...c8919c0e8056b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'661b1d4ca37...367dc88a5cdc'} == {'661b1d4ca37...367dc88a5cdc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → '8211c6164f8c...e210f65553238' == '8211c6164f8c...e210f65553238'
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → '8211c6164f8c...e210f65553238' == '8211c6164f8c...e210f65553238'
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → 'a9b1bb60affd...db177448567b2' == 'a9b1bb60affd...db177448567b2'
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → 'a9b1bb60affd...db177448567b2' == 'a9b1bb60affd...db177448567b2'
L247 stored["published"] == revisions[published] → '9f33de19b193...f051a9c926299' == '9f33de19b193...f051a9c926299'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...051a9c926299'} == {'9f33de19b19...051a9c926299'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a9b1bb60affd...db177448567b2' == 'a9b1bb60affd...db177448567b2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f33de19b19...b177448567b2'} == {'9f33de19b19...b177448567b2'}
L246 stored["draft"] == revisions[draft] → 'b9194ee79c36...dbda50d8b427e' == 'b9194ee79c36...dbda50d8b427e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'b9194ee79c36...dbda50d8b427e' == 'b9194ee79c36...dbda50d8b427e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ebf8cf062e10...62cac16efb0d7' == 'ebf8cf062e10...62cac16efb0d7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ebf8cf062e10...62cac16efb0d7' == 'ebf8cf062e10...62cac16efb0d7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
