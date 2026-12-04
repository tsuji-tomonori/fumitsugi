# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '92c1ddea6209...ee34d936e775d' == '92c1ddea6209...ee34d936e775d'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'92c1ddea620...e34d936e775d'} == {'92c1ddea620...e34d936e775d'}
L201 stored["draft"] == revisions[draft] → '1793a81428b3...c3ee19c94307c' == '1793a81428b3...c3ee19c94307c'
L202 stored["published"] == revisions[published] → '92c1ddea6209...ee34d936e775d' == '92c1ddea6209...ee34d936e775d'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'92c1ddea620...e34d936e775d'} == {'92c1ddea620...e34d936e775d'}
L201 stored["draft"] == revisions[draft] → '1793a81428b3...c3ee19c94307c' == '1793a81428b3...c3ee19c94307c'
L202 stored["published"] == revisions[published] → '92c1ddea6209...ee34d936e775d' == '92c1ddea6209...ee34d936e775d'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'92c1ddea620...e34d936e775d'} == {'92c1ddea620...e34d936e775d'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '1793a81428b3...c3ee19c94307c' == '1793a81428b3...c3ee19c94307c'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1793a81428b...e34d936e775d'} == {'1793a81428b...e34d936e775d'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → '14430e11625d...add137fa16683' == '14430e11625d...add137fa16683'
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → '14430e11625d...add137fa16683' == '14430e11625d...add137fa16683'
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → 'c33bfdea9f6c...7c4c743df5253' == 'c33bfdea9f6c...7c4c743df5253'
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → 'c33bfdea9f6c...7c4c743df5253' == 'c33bfdea9f6c...7c4c743df5253'
L202 stored["published"] == revisions[published] → 'c698389629d0...038630e21c4cc' == 'c698389629d0...038630e21c4cc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c698389629d...38630e21c4cc'} == {'c698389629d...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'c33bfdea9f6c...7c4c743df5253' == 'c33bfdea9f6c...7c4c743df5253'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c33bfdea9f6...38630e21c4cc'} == {'c33bfdea9f6...38630e21c4cc'}
L201 stored["draft"] == revisions[draft] → 'b772dc07f429...e01e4339aa96f' == 'b772dc07f429...e01e4339aa96f'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'b772dc07f429...e01e4339aa96f' == 'b772dc07f429...e01e4339aa96f'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'afeed45083cb...7c8f41c937c38' == 'afeed45083cb...7c8f41c937c38'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'afeed45083cb...7c8f41c937c38' == 'afeed45083cb...7c8f41c937c38'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
