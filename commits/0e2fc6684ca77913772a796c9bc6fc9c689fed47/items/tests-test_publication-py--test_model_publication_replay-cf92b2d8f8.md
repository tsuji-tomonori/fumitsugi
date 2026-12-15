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
L247 stored["published"] == revisions[published] → '13c551acdd7f...e36d170ece843' == '13c551acdd7f...e36d170ece843'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'13c551acdd7...36d170ece843'} == {'13c551acdd7...36d170ece843'}
L246 stored["draft"] == revisions[draft] → 'c992f2347bbb...7a60570c35f7b' == 'c992f2347bbb...7a60570c35f7b'
L247 stored["published"] == revisions[published] → '13c551acdd7f...e36d170ece843' == '13c551acdd7f...e36d170ece843'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'13c551acdd7...36d170ece843'} == {'13c551acdd7...36d170ece843'}
L246 stored["draft"] == revisions[draft] → 'c992f2347bbb...7a60570c35f7b' == 'c992f2347bbb...7a60570c35f7b'
L247 stored["published"] == revisions[published] → '13c551acdd7f...e36d170ece843' == '13c551acdd7f...e36d170ece843'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'13c551acdd7...36d170ece843'} == {'13c551acdd7...36d170ece843'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c992f2347bbb...7a60570c35f7b' == 'c992f2347bbb...7a60570c35f7b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'13c551acdd7...a60570c35f7b'} == {'13c551acdd7...a60570c35f7b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → '6f1797573642...e37899bdefb91' == '6f1797573642...e37899bdefb91'
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → '6f1797573642...e37899bdefb91' == '6f1797573642...e37899bdefb91'
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → '286ad8ed5c77...43261a48c1bbe' == '286ad8ed5c77...43261a48c1bbe'
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → '286ad8ed5c77...43261a48c1bbe' == '286ad8ed5c77...43261a48c1bbe'
L247 stored["published"] == revisions[published] → 'e7c999c70722...5870cedd42daa' == 'e7c999c70722...5870cedd42daa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7c999c7072...870cedd42daa'} == {'e7c999c7072...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '286ad8ed5c77...43261a48c1bbe' == '286ad8ed5c77...43261a48c1bbe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'286ad8ed5c7...870cedd42daa'} == {'286ad8ed5c7...870cedd42daa'}
L246 stored["draft"] == revisions[draft] → '416b71d10d25...e5b3256027af1' == '416b71d10d25...e5b3256027af1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '416b71d10d25...e5b3256027af1' == '416b71d10d25...e5b3256027af1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fa958236bf2e...e9a9e81582c42' == 'fa958236bf2e...e9a9e81582c42'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fa958236bf2e...e9a9e81582c42' == 'fa958236bf2e...e9a9e81582c42'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
