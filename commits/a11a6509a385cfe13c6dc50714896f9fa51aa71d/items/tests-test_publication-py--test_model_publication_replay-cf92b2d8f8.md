# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f6cc00e873e9...b2500132b5185' == 'f6cc00e873e9...b2500132b5185'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6cc00e873e...2500132b5185'} == {'f6cc00e873e...2500132b5185'}
L201 stored["draft"] == revisions[draft] → 'b56c75027d77...47f140b86a16c' == 'b56c75027d77...47f140b86a16c'
L202 stored["published"] == revisions[published] → 'f6cc00e873e9...b2500132b5185' == 'f6cc00e873e9...b2500132b5185'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6cc00e873e...2500132b5185'} == {'f6cc00e873e...2500132b5185'}
L201 stored["draft"] == revisions[draft] → 'b56c75027d77...47f140b86a16c' == 'b56c75027d77...47f140b86a16c'
L202 stored["published"] == revisions[published] → 'f6cc00e873e9...b2500132b5185' == 'f6cc00e873e9...b2500132b5185'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6cc00e873e...2500132b5185'} == {'f6cc00e873e...2500132b5185'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'b56c75027d77...47f140b86a16c' == 'b56c75027d77...47f140b86a16c'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b56c75027d7...2500132b5185'} == {'b56c75027d7...2500132b5185'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → 'bf43a0799b39...5c632812e547e' == 'bf43a0799b39...5c632812e547e'
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → 'bf43a0799b39...5c632812e547e' == 'bf43a0799b39...5c632812e547e'
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → '82d5bcf0172e...08bb0b138f4cf' == '82d5bcf0172e...08bb0b138f4cf'
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → '82d5bcf0172e...08bb0b138f4cf' == '82d5bcf0172e...08bb0b138f4cf'
L202 stored["published"] == revisions[published] → 'f6d1496c9464...ae9a2b0258d7e' == 'f6d1496c9464...ae9a2b0258d7e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6d1496c946...e9a2b0258d7e'} == {'f6d1496c946...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '82d5bcf0172e...08bb0b138f4cf' == '82d5bcf0172e...08bb0b138f4cf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'82d5bcf0172...e9a2b0258d7e'} == {'82d5bcf0172...e9a2b0258d7e'}
L201 stored["draft"] == revisions[draft] → 'f9810339a99f...73e703126ba37' == 'f9810339a99f...73e703126ba37'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'f9810339a99f...73e703126ba37' == 'f9810339a99f...73e703126ba37'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'fbd5bddd85c8...c08e708f12575' == 'fbd5bddd85c8...c08e708f12575'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'fbd5bddd85c8...c08e708f12575' == 'fbd5bddd85c8...c08e708f12575'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
