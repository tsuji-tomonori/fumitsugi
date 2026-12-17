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
L247 stored["published"] == revisions[published] → 'fa6bc441c48e...0afd53eefe7d7' == 'fa6bc441c48e...0afd53eefe7d7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa6bc441c48...afd53eefe7d7'} == {'fa6bc441c48...afd53eefe7d7'}
L246 stored["draft"] == revisions[draft] → 'a7b08eae2b27...5ac8640afbdc2' == 'a7b08eae2b27...5ac8640afbdc2'
L247 stored["published"] == revisions[published] → 'fa6bc441c48e...0afd53eefe7d7' == 'fa6bc441c48e...0afd53eefe7d7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa6bc441c48...afd53eefe7d7'} == {'fa6bc441c48...afd53eefe7d7'}
L246 stored["draft"] == revisions[draft] → 'a7b08eae2b27...5ac8640afbdc2' == 'a7b08eae2b27...5ac8640afbdc2'
L247 stored["published"] == revisions[published] → 'fa6bc441c48e...0afd53eefe7d7' == 'fa6bc441c48e...0afd53eefe7d7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa6bc441c48...afd53eefe7d7'} == {'fa6bc441c48...afd53eefe7d7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a7b08eae2b27...5ac8640afbdc2' == 'a7b08eae2b27...5ac8640afbdc2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a7b08eae2b2...afd53eefe7d7'} == {'a7b08eae2b2...afd53eefe7d7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → '5b642feed4d6...84f369db11e72' == '5b642feed4d6...84f369db11e72'
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → '5b642feed4d6...84f369db11e72' == '5b642feed4d6...84f369db11e72'
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → 'e136dd6b28d0...2ea8ed561d5a8' == 'e136dd6b28d0...2ea8ed561d5a8'
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → 'e136dd6b28d0...2ea8ed561d5a8' == 'e136dd6b28d0...2ea8ed561d5a8'
L247 stored["published"] == revisions[published] → 'f0f00876f7a5...ae29c17741675' == 'f0f00876f7a5...ae29c17741675'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0f00876f7a...e29c17741675'} == {'f0f00876f7a...e29c17741675'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e136dd6b28d0...2ea8ed561d5a8' == 'e136dd6b28d0...2ea8ed561d5a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e136dd6b28d...e29c17741675'} == {'e136dd6b28d...e29c17741675'}
L246 stored["draft"] == revisions[draft] → 'ae912acc5fd3...ed1c6440b2332' == 'ae912acc5fd3...ed1c6440b2332'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ae912acc5fd3...ed1c6440b2332' == 'ae912acc5fd3...ed1c6440b2332'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e93f1ac2b9fb...6b206652418ed' == 'e93f1ac2b9fb...6b206652418ed'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e93f1ac2b9fb...6b206652418ed' == 'e93f1ac2b9fb...6b206652418ed'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
