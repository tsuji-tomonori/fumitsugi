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
L247 stored["published"] == revisions[published] → 'df231bbebc58...d6c853e419229' == 'df231bbebc58...d6c853e419229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'df231bbebc5...6c853e419229'} == {'df231bbebc5...6c853e419229'}
L246 stored["draft"] == revisions[draft] → 'd977062a1a78...f97634681aa13' == 'd977062a1a78...f97634681aa13'
L247 stored["published"] == revisions[published] → 'df231bbebc58...d6c853e419229' == 'df231bbebc58...d6c853e419229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'df231bbebc5...6c853e419229'} == {'df231bbebc5...6c853e419229'}
L246 stored["draft"] == revisions[draft] → 'd977062a1a78...f97634681aa13' == 'd977062a1a78...f97634681aa13'
L247 stored["published"] == revisions[published] → 'df231bbebc58...d6c853e419229' == 'df231bbebc58...d6c853e419229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'df231bbebc5...6c853e419229'} == {'df231bbebc5...6c853e419229'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd977062a1a78...f97634681aa13' == 'd977062a1a78...f97634681aa13'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d977062a1a7...6c853e419229'} == {'d977062a1a7...6c853e419229'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → '2876bbbc840d...71104a649a32d' == '2876bbbc840d...71104a649a32d'
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → '2876bbbc840d...71104a649a32d' == '2876bbbc840d...71104a649a32d'
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → '66c467bd6d26...e9ccb491ef54d' == '66c467bd6d26...e9ccb491ef54d'
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → '66c467bd6d26...e9ccb491ef54d' == '66c467bd6d26...e9ccb491ef54d'
L247 stored["published"] == revisions[published] → '9292935f0bea...be318d6d4e5a6' == '9292935f0bea...be318d6d4e5a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9292935f0be...e318d6d4e5a6'} == {'9292935f0be...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '66c467bd6d26...e9ccb491ef54d' == '66c467bd6d26...e9ccb491ef54d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'66c467bd6d2...e318d6d4e5a6'} == {'66c467bd6d2...e318d6d4e5a6'}
L246 stored["draft"] == revisions[draft] → '379ffe2e65c6...01236f1348ea7' == '379ffe2e65c6...01236f1348ea7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '379ffe2e65c6...01236f1348ea7' == '379ffe2e65c6...01236f1348ea7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd3b006b92c5a...d778b0d5808c5' == 'd3b006b92c5a...d778b0d5808c5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd3b006b92c5a...d778b0d5808c5' == 'd3b006b92c5a...d778b0d5808c5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
