# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '84580a13ce55...e65ee74f501f5' == '84580a13ce55...e65ee74f501f5'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84580a13ce5...65ee74f501f5'} == {'84580a13ce5...65ee74f501f5'}
L204 stored["draft"] == revisions[draft] → '3ab9dc6266e5...30df5a779c932' == '3ab9dc6266e5...30df5a779c932'
L205 stored["published"] == revisions[published] → '84580a13ce55...e65ee74f501f5' == '84580a13ce55...e65ee74f501f5'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84580a13ce5...65ee74f501f5'} == {'84580a13ce5...65ee74f501f5'}
L204 stored["draft"] == revisions[draft] → '3ab9dc6266e5...30df5a779c932' == '3ab9dc6266e5...30df5a779c932'
L205 stored["published"] == revisions[published] → '84580a13ce55...e65ee74f501f5' == '84580a13ce55...e65ee74f501f5'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84580a13ce5...65ee74f501f5'} == {'84580a13ce5...65ee74f501f5'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '3ab9dc6266e5...30df5a779c932' == '3ab9dc6266e5...30df5a779c932'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3ab9dc6266e...65ee74f501f5'} == {'3ab9dc6266e...65ee74f501f5'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → 'd8dca1bda7f3...7fc4482a51b20' == 'd8dca1bda7f3...7fc4482a51b20'
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → 'd8dca1bda7f3...7fc4482a51b20' == 'd8dca1bda7f3...7fc4482a51b20'
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → '06906a2eb68f...5c90c34ab706e' == '06906a2eb68f...5c90c34ab706e'
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → '06906a2eb68f...5c90c34ab706e' == '06906a2eb68f...5c90c34ab706e'
L205 stored["published"] == revisions[published] → '7119e3682b41...4761552c6a5ae' == '7119e3682b41...4761552c6a5ae'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7119e3682b4...761552c6a5ae'} == {'7119e3682b4...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '06906a2eb68f...5c90c34ab706e' == '06906a2eb68f...5c90c34ab706e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06906a2eb68...761552c6a5ae'} == {'06906a2eb68...761552c6a5ae'}
L204 stored["draft"] == revisions[draft] → '1a0baa0f2405...b8c144ca71e1e' == '1a0baa0f2405...b8c144ca71e1e'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '1a0baa0f2405...b8c144ca71e1e' == '1a0baa0f2405...b8c144ca71e1e'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'eaa082f364b9...c9f82e5b62237' == 'eaa082f364b9...c9f82e5b62237'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'eaa082f364b9...c9f82e5b62237' == 'eaa082f364b9...c9f82e5b62237'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
