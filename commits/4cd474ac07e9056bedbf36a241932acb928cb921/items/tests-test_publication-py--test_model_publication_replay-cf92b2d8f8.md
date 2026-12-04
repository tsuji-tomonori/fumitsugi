# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'bce7d9e0e987...9510f4b190c83' == 'bce7d9e0e987...9510f4b190c83'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bce7d9e0e98...510f4b190c83'} == {'bce7d9e0e98...510f4b190c83'}
L201 stored["draft"] == revisions[draft] → 'd98e7cffac2a...4df57a98a9dbc' == 'd98e7cffac2a...4df57a98a9dbc'
L202 stored["published"] == revisions[published] → 'bce7d9e0e987...9510f4b190c83' == 'bce7d9e0e987...9510f4b190c83'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bce7d9e0e98...510f4b190c83'} == {'bce7d9e0e98...510f4b190c83'}
L201 stored["draft"] == revisions[draft] → 'd98e7cffac2a...4df57a98a9dbc' == 'd98e7cffac2a...4df57a98a9dbc'
L202 stored["published"] == revisions[published] → 'bce7d9e0e987...9510f4b190c83' == 'bce7d9e0e987...9510f4b190c83'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bce7d9e0e98...510f4b190c83'} == {'bce7d9e0e98...510f4b190c83'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'd98e7cffac2a...4df57a98a9dbc' == 'd98e7cffac2a...4df57a98a9dbc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bce7d9e0e98...df57a98a9dbc'} == {'bce7d9e0e98...df57a98a9dbc'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → '1dd5a42c7efa...e20f610abd423' == '1dd5a42c7efa...e20f610abd423'
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → '1dd5a42c7efa...e20f610abd423' == '1dd5a42c7efa...e20f610abd423'
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → 'f987f2255cb8...baebec411a1b4' == 'f987f2255cb8...baebec411a1b4'
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → 'f987f2255cb8...baebec411a1b4' == 'f987f2255cb8...baebec411a1b4'
L202 stored["published"] == revisions[published] → '89d4b6c026e2...2bbce9d3c77c7' == '89d4b6c026e2...2bbce9d3c77c7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...bbce9d3c77c7'} == {'89d4b6c026e...bbce9d3c77c7'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f987f2255cb8...baebec411a1b4' == 'f987f2255cb8...baebec411a1b4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'89d4b6c026e...aebec411a1b4'} == {'89d4b6c026e...aebec411a1b4'}
L201 stored["draft"] == revisions[draft] → 'eea33b8f47af...46ff3339e2667' == 'eea33b8f47af...46ff3339e2667'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'eea33b8f47af...46ff3339e2667' == 'eea33b8f47af...46ff3339e2667'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '0a22c56d2646...8d1e98ad35bbf' == '0a22c56d2646...8d1e98ad35bbf'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '0a22c56d2646...8d1e98ad35bbf' == '0a22c56d2646...8d1e98ad35bbf'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
