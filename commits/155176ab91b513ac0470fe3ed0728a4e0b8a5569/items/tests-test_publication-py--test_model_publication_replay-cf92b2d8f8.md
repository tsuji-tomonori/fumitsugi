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
L247 stored["published"] == revisions[published] → '543a163b4efb...46b825b51799c' == '543a163b4efb...46b825b51799c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543a163b4ef...6b825b51799c'} == {'543a163b4ef...6b825b51799c'}
L246 stored["draft"] == revisions[draft] → 'f124d5fbd4aa...15a6f3af11c14' == 'f124d5fbd4aa...15a6f3af11c14'
L247 stored["published"] == revisions[published] → '543a163b4efb...46b825b51799c' == '543a163b4efb...46b825b51799c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543a163b4ef...6b825b51799c'} == {'543a163b4ef...6b825b51799c'}
L246 stored["draft"] == revisions[draft] → 'f124d5fbd4aa...15a6f3af11c14' == 'f124d5fbd4aa...15a6f3af11c14'
L247 stored["published"] == revisions[published] → '543a163b4efb...46b825b51799c' == '543a163b4efb...46b825b51799c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543a163b4ef...6b825b51799c'} == {'543a163b4ef...6b825b51799c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f124d5fbd4aa...15a6f3af11c14' == 'f124d5fbd4aa...15a6f3af11c14'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543a163b4ef...5a6f3af11c14'} == {'543a163b4ef...5a6f3af11c14'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → '3685367a8990...f5781627379e2' == '3685367a8990...f5781627379e2'
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → '3685367a8990...f5781627379e2' == '3685367a8990...f5781627379e2'
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → '2f502d7c6eb7...f67cc26c68d38' == '2f502d7c6eb7...f67cc26c68d38'
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → '2f502d7c6eb7...f67cc26c68d38' == '2f502d7c6eb7...f67cc26c68d38'
L247 stored["published"] == revisions[published] → '95108b225fbf...84b574f96ef1f' == '95108b225fbf...84b574f96ef1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95108b225fb...4b574f96ef1f'} == {'95108b225fb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2f502d7c6eb7...f67cc26c68d38' == '2f502d7c6eb7...f67cc26c68d38'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2f502d7c6eb...4b574f96ef1f'} == {'2f502d7c6eb...4b574f96ef1f'}
L246 stored["draft"] == revisions[draft] → '102e45c243f4...290791f7be995' == '102e45c243f4...290791f7be995'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '102e45c243f4...290791f7be995' == '102e45c243f4...290791f7be995'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba2a8e5b456f...16e39e85cb979' == 'ba2a8e5b456f...16e39e85cb979'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba2a8e5b456f...16e39e85cb979' == 'ba2a8e5b456f...16e39e85cb979'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
