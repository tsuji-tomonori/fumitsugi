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
L247 stored["published"] == revisions[published] → '59a977d77a15...e653aad348523' == '59a977d77a15...e653aad348523'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59a977d77a1...653aad348523'} == {'59a977d77a1...653aad348523'}
L246 stored["draft"] == revisions[draft] → 'cdf95ca38485...a75efeadfdeeb' == 'cdf95ca38485...a75efeadfdeeb'
L247 stored["published"] == revisions[published] → '59a977d77a15...e653aad348523' == '59a977d77a15...e653aad348523'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59a977d77a1...653aad348523'} == {'59a977d77a1...653aad348523'}
L246 stored["draft"] == revisions[draft] → 'cdf95ca38485...a75efeadfdeeb' == 'cdf95ca38485...a75efeadfdeeb'
L247 stored["published"] == revisions[published] → '59a977d77a15...e653aad348523' == '59a977d77a15...e653aad348523'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59a977d77a1...653aad348523'} == {'59a977d77a1...653aad348523'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cdf95ca38485...a75efeadfdeeb' == 'cdf95ca38485...a75efeadfdeeb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59a977d77a1...75efeadfdeeb'} == {'59a977d77a1...75efeadfdeeb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → 'd388699388ba...e51c6702e4bde' == 'd388699388ba...e51c6702e4bde'
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → 'd388699388ba...e51c6702e4bde' == 'd388699388ba...e51c6702e4bde'
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → '092f2e07c821...ee6270b3909b2' == '092f2e07c821...ee6270b3909b2'
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → '092f2e07c821...ee6270b3909b2' == '092f2e07c821...ee6270b3909b2'
L247 stored["published"] == revisions[published] → '19dd117ce036...49e53a07559b3' == '19dd117ce036...49e53a07559b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'19dd117ce03...9e53a07559b3'} == {'19dd117ce03...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '092f2e07c821...ee6270b3909b2' == '092f2e07c821...ee6270b3909b2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'092f2e07c82...9e53a07559b3'} == {'092f2e07c82...9e53a07559b3'}
L246 stored["draft"] == revisions[draft] → '14e1f8da20af...c7033bc1737c2' == '14e1f8da20af...c7033bc1737c2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '14e1f8da20af...c7033bc1737c2' == '14e1f8da20af...c7033bc1737c2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1a2b804ca70d...e23730b9ecb2f' == '1a2b804ca70d...e23730b9ecb2f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1a2b804ca70d...e23730b9ecb2f' == '1a2b804ca70d...e23730b9ecb2f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
