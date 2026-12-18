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
L247 stored["published"] == revisions[published] → '4a252bd16343...c1364fe3d0527' == '4a252bd16343...c1364fe3d0527'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a252bd1634...1364fe3d0527'} == {'4a252bd1634...1364fe3d0527'}
L246 stored["draft"] == revisions[draft] → 'b469d7e02e15...f8766501e9b2d' == 'b469d7e02e15...f8766501e9b2d'
L247 stored["published"] == revisions[published] → '4a252bd16343...c1364fe3d0527' == '4a252bd16343...c1364fe3d0527'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a252bd1634...1364fe3d0527'} == {'4a252bd1634...1364fe3d0527'}
L246 stored["draft"] == revisions[draft] → 'b469d7e02e15...f8766501e9b2d' == 'b469d7e02e15...f8766501e9b2d'
L247 stored["published"] == revisions[published] → '4a252bd16343...c1364fe3d0527' == '4a252bd16343...c1364fe3d0527'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a252bd1634...1364fe3d0527'} == {'4a252bd1634...1364fe3d0527'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b469d7e02e15...f8766501e9b2d' == 'b469d7e02e15...f8766501e9b2d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a252bd1634...8766501e9b2d'} == {'4a252bd1634...8766501e9b2d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → 'f372cbd7541c...f3ba0f654431d' == 'f372cbd7541c...f3ba0f654431d'
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → 'f372cbd7541c...f3ba0f654431d' == 'f372cbd7541c...f3ba0f654431d'
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → '57b47f4eb0e5...0ac1b9578c06a' == '57b47f4eb0e5...0ac1b9578c06a'
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → '57b47f4eb0e5...0ac1b9578c06a' == '57b47f4eb0e5...0ac1b9578c06a'
L247 stored["published"] == revisions[published] → '7c586ba993cc...519dfb0afd17c' == '7c586ba993cc...519dfb0afd17c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c586ba993c...19dfb0afd17c'} == {'7c586ba993c...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '57b47f4eb0e5...0ac1b9578c06a' == '57b47f4eb0e5...0ac1b9578c06a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'57b47f4eb0e...19dfb0afd17c'} == {'57b47f4eb0e...19dfb0afd17c'}
L246 stored["draft"] == revisions[draft] → '226b9397883d...fbd89a2324a56' == '226b9397883d...fbd89a2324a56'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '226b9397883d...fbd89a2324a56' == '226b9397883d...fbd89a2324a56'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '95a2794808d5...741da42c1c3e8' == '95a2794808d5...741da42c1c3e8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '95a2794808d5...741da42c1c3e8' == '95a2794808d5...741da42c1c3e8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
