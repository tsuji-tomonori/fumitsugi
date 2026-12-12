# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd2153f750429...15783f0057302' == 'd2153f750429...15783f0057302'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2153f75042...5783f0057302'} == {'d2153f75042...5783f0057302'}
L239 stored["draft"] == revisions[draft] → 'cc4675bae3fa...c04ede476b831' == 'cc4675bae3fa...c04ede476b831'
L240 stored["published"] == revisions[published] → 'd2153f750429...15783f0057302' == 'd2153f750429...15783f0057302'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2153f75042...5783f0057302'} == {'d2153f75042...5783f0057302'}
L239 stored["draft"] == revisions[draft] → 'cc4675bae3fa...c04ede476b831' == 'cc4675bae3fa...c04ede476b831'
L240 stored["published"] == revisions[published] → 'd2153f750429...15783f0057302' == 'd2153f750429...15783f0057302'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2153f75042...5783f0057302'} == {'d2153f75042...5783f0057302'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'cc4675bae3fa...c04ede476b831' == 'cc4675bae3fa...c04ede476b831'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cc4675bae3f...5783f0057302'} == {'cc4675bae3f...5783f0057302'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → '4570bc621302...c455db095cb51' == '4570bc621302...c455db095cb51'
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → '4570bc621302...c455db095cb51' == '4570bc621302...c455db095cb51'
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → '323826ee0cb2...25a59d4ea52c4' == '323826ee0cb2...25a59d4ea52c4'
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → '323826ee0cb2...25a59d4ea52c4' == '323826ee0cb2...25a59d4ea52c4'
L240 stored["published"] == revisions[published] → '279b8fc0c877...ccaed042ee303' == '279b8fc0c877...ccaed042ee303'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...caed042ee303'} == {'279b8fc0c87...caed042ee303'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '323826ee0cb2...25a59d4ea52c4' == '323826ee0cb2...25a59d4ea52c4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'279b8fc0c87...5a59d4ea52c4'} == {'279b8fc0c87...5a59d4ea52c4'}
L239 stored["draft"] == revisions[draft] → '0a92e2f9eb0c...a393fe8bb458d' == '0a92e2f9eb0c...a393fe8bb458d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0a92e2f9eb0c...a393fe8bb458d' == '0a92e2f9eb0c...a393fe8bb458d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd7b5c3403f7c...2cacc7ae4fd3b' == 'd7b5c3403f7c...2cacc7ae4fd3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd7b5c3403f7c...2cacc7ae4fd3b' == 'd7b5c3403f7c...2cacc7ae4fd3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
