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
L247 stored["published"] == revisions[published] → '0e0308f7ab7f...0b8dee6d2d20c' == '0e0308f7ab7f...0b8dee6d2d20c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e0308f7ab7...b8dee6d2d20c'} == {'0e0308f7ab7...b8dee6d2d20c'}
L246 stored["draft"] == revisions[draft] → 'b7f5ad09637b...145239ba87e7d' == 'b7f5ad09637b...145239ba87e7d'
L247 stored["published"] == revisions[published] → '0e0308f7ab7f...0b8dee6d2d20c' == '0e0308f7ab7f...0b8dee6d2d20c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e0308f7ab7...b8dee6d2d20c'} == {'0e0308f7ab7...b8dee6d2d20c'}
L246 stored["draft"] == revisions[draft] → 'b7f5ad09637b...145239ba87e7d' == 'b7f5ad09637b...145239ba87e7d'
L247 stored["published"] == revisions[published] → '0e0308f7ab7f...0b8dee6d2d20c' == '0e0308f7ab7f...0b8dee6d2d20c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e0308f7ab7...b8dee6d2d20c'} == {'0e0308f7ab7...b8dee6d2d20c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b7f5ad09637b...145239ba87e7d' == 'b7f5ad09637b...145239ba87e7d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e0308f7ab7...45239ba87e7d'} == {'0e0308f7ab7...45239ba87e7d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → '6745ab5b93f1...ecc934bf0fa4f' == '6745ab5b93f1...ecc934bf0fa4f'
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → '6745ab5b93f1...ecc934bf0fa4f' == '6745ab5b93f1...ecc934bf0fa4f'
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → '3805fec532eb...3e1468dc38990' == '3805fec532eb...3e1468dc38990'
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → '3805fec532eb...3e1468dc38990' == '3805fec532eb...3e1468dc38990'
L247 stored["published"] == revisions[published] → '81dc7ff9caf9...da873e8a70317' == '81dc7ff9caf9...da873e8a70317'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81dc7ff9caf...a873e8a70317'} == {'81dc7ff9caf...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3805fec532eb...3e1468dc38990' == '3805fec532eb...3e1468dc38990'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3805fec532e...a873e8a70317'} == {'3805fec532e...a873e8a70317'}
L246 stored["draft"] == revisions[draft] → '14a9bf6853af...8d0a346e3d20e' == '14a9bf6853af...8d0a346e3d20e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '14a9bf6853af...8d0a346e3d20e' == '14a9bf6853af...8d0a346e3d20e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '30d0f59600e7...93724677379fe' == '30d0f59600e7...93724677379fe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '30d0f59600e7...93724677379fe' == '30d0f59600e7...93724677379fe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
