# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '88ec913a3f85...3f3d4ff1f2543' == '88ec913a3f85...3f3d4ff1f2543'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88ec913a3f8...f3d4ff1f2543'} == {'88ec913a3f8...f3d4ff1f2543'}
L204 stored["draft"] == revisions[draft] → '225d30b86fbf...49c9ad54d1286' == '225d30b86fbf...49c9ad54d1286'
L205 stored["published"] == revisions[published] → '88ec913a3f85...3f3d4ff1f2543' == '88ec913a3f85...3f3d4ff1f2543'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88ec913a3f8...f3d4ff1f2543'} == {'88ec913a3f8...f3d4ff1f2543'}
L204 stored["draft"] == revisions[draft] → '225d30b86fbf...49c9ad54d1286' == '225d30b86fbf...49c9ad54d1286'
L205 stored["published"] == revisions[published] → '88ec913a3f85...3f3d4ff1f2543' == '88ec913a3f85...3f3d4ff1f2543'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88ec913a3f8...f3d4ff1f2543'} == {'88ec913a3f8...f3d4ff1f2543'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '225d30b86fbf...49c9ad54d1286' == '225d30b86fbf...49c9ad54d1286'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'225d30b86fb...f3d4ff1f2543'} == {'225d30b86fb...f3d4ff1f2543'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → '59711fc83279...199127e6b8fa3' == '59711fc83279...199127e6b8fa3'
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → '59711fc83279...199127e6b8fa3' == '59711fc83279...199127e6b8fa3'
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → 'ead1e13c6552...d0c8c854b0006' == 'ead1e13c6552...d0c8c854b0006'
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → 'ead1e13c6552...d0c8c854b0006' == 'ead1e13c6552...d0c8c854b0006'
L205 stored["published"] == revisions[published] → 'a8ddfed07901...91c93f50393d4' == 'a8ddfed07901...91c93f50393d4'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...1c93f50393d4'} == {'a8ddfed0790...1c93f50393d4'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ead1e13c6552...d0c8c854b0006' == 'ead1e13c6552...d0c8c854b0006'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8ddfed0790...0c8c854b0006'} == {'a8ddfed0790...0c8c854b0006'}
L204 stored["draft"] == revisions[draft] → 'ad4ab9dece97...cfd9ab9f96baf' == 'ad4ab9dece97...cfd9ab9f96baf'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'ad4ab9dece97...cfd9ab9f96baf' == 'ad4ab9dece97...cfd9ab9f96baf'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '92e66373ff2a...cb5fa8ad45475' == '92e66373ff2a...cb5fa8ad45475'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '92e66373ff2a...cb5fa8ad45475' == '92e66373ff2a...cb5fa8ad45475'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
