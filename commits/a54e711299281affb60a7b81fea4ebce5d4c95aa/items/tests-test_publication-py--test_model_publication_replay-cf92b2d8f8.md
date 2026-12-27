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
L247 stored["published"] == revisions[published] → '3e6c4d220cf6...7e730164e093d' == '3e6c4d220cf6...7e730164e093d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e6c4d220cf...e730164e093d'} == {'3e6c4d220cf...e730164e093d'}
L246 stored["draft"] == revisions[draft] → '2b516637ef44...d8857a440916a' == '2b516637ef44...d8857a440916a'
L247 stored["published"] == revisions[published] → '3e6c4d220cf6...7e730164e093d' == '3e6c4d220cf6...7e730164e093d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e6c4d220cf...e730164e093d'} == {'3e6c4d220cf...e730164e093d'}
L246 stored["draft"] == revisions[draft] → '2b516637ef44...d8857a440916a' == '2b516637ef44...d8857a440916a'
L247 stored["published"] == revisions[published] → '3e6c4d220cf6...7e730164e093d' == '3e6c4d220cf6...7e730164e093d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e6c4d220cf...e730164e093d'} == {'3e6c4d220cf...e730164e093d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2b516637ef44...d8857a440916a' == '2b516637ef44...d8857a440916a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2b516637ef4...e730164e093d'} == {'2b516637ef4...e730164e093d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → 'c63e35ce918e...360d8a9ba41d5' == 'c63e35ce918e...360d8a9ba41d5'
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → 'c63e35ce918e...360d8a9ba41d5' == 'c63e35ce918e...360d8a9ba41d5'
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → '673e2ad967fa...a793564d8e51d' == '673e2ad967fa...a793564d8e51d'
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → '673e2ad967fa...a793564d8e51d' == '673e2ad967fa...a793564d8e51d'
L247 stored["published"] == revisions[published] → '650fc613d66a...e5ab701753056' == '650fc613d66a...e5ab701753056'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...5ab701753056'} == {'650fc613d66...5ab701753056'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '673e2ad967fa...a793564d8e51d' == '673e2ad967fa...a793564d8e51d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'650fc613d66...793564d8e51d'} == {'650fc613d66...793564d8e51d'}
L246 stored["draft"] == revisions[draft] → '73320878ad27...31f3cb50bdb51' == '73320878ad27...31f3cb50bdb51'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '73320878ad27...31f3cb50bdb51' == '73320878ad27...31f3cb50bdb51'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '02683d464830...62c6c039c4894' == '02683d464830...62c6c039c4894'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '02683d464830...62c6c039c4894' == '02683d464830...62c6c039c4894'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
