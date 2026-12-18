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
L247 stored["published"] == revisions[published] → '66c4ce0f1b20...e45267a78fb0d' == '66c4ce0f1b20...e45267a78fb0d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'66c4ce0f1b2...45267a78fb0d'} == {'66c4ce0f1b2...45267a78fb0d'}
L246 stored["draft"] == revisions[draft] → '52b128f0c829...b3d53dc09cef2' == '52b128f0c829...b3d53dc09cef2'
L247 stored["published"] == revisions[published] → '66c4ce0f1b20...e45267a78fb0d' == '66c4ce0f1b20...e45267a78fb0d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'66c4ce0f1b2...45267a78fb0d'} == {'66c4ce0f1b2...45267a78fb0d'}
L246 stored["draft"] == revisions[draft] → '52b128f0c829...b3d53dc09cef2' == '52b128f0c829...b3d53dc09cef2'
L247 stored["published"] == revisions[published] → '66c4ce0f1b20...e45267a78fb0d' == '66c4ce0f1b20...e45267a78fb0d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'66c4ce0f1b2...45267a78fb0d'} == {'66c4ce0f1b2...45267a78fb0d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '52b128f0c829...b3d53dc09cef2' == '52b128f0c829...b3d53dc09cef2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52b128f0c82...45267a78fb0d'} == {'52b128f0c82...45267a78fb0d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → 'f3d76bc58d10...5374fcc75f9d8' == 'f3d76bc58d10...5374fcc75f9d8'
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → 'f3d76bc58d10...5374fcc75f9d8' == 'f3d76bc58d10...5374fcc75f9d8'
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → '196176615d2f...f0e369b046df9' == '196176615d2f...f0e369b046df9'
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → '196176615d2f...f0e369b046df9' == '196176615d2f...f0e369b046df9'
L247 stored["published"] == revisions[published] → '27be5c1799f1...38dd0d51f5b59' == '27be5c1799f1...38dd0d51f5b59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27be5c1799f...8dd0d51f5b59'} == {'27be5c1799f...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '196176615d2f...f0e369b046df9' == '196176615d2f...f0e369b046df9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'196176615d2...8dd0d51f5b59'} == {'196176615d2...8dd0d51f5b59'}
L246 stored["draft"] == revisions[draft] → '17791444948c...cb7cb24668335' == '17791444948c...cb7cb24668335'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '17791444948c...cb7cb24668335' == '17791444948c...cb7cb24668335'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '99c02c0036b9...b05acc0861264' == '99c02c0036b9...b05acc0861264'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '99c02c0036b9...b05acc0861264' == '99c02c0036b9...b05acc0861264'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
