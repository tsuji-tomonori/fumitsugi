# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ddf2f20dbc30...7e019cb7dc26a' == 'ddf2f20dbc30...7e019cb7dc26a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddf2f20dbc3...e019cb7dc26a'} == {'ddf2f20dbc3...e019cb7dc26a'}
L239 stored["draft"] == revisions[draft] → 'f6b0f54777f3...23d951b0d08e6' == 'f6b0f54777f3...23d951b0d08e6'
L240 stored["published"] == revisions[published] → 'ddf2f20dbc30...7e019cb7dc26a' == 'ddf2f20dbc30...7e019cb7dc26a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddf2f20dbc3...e019cb7dc26a'} == {'ddf2f20dbc3...e019cb7dc26a'}
L239 stored["draft"] == revisions[draft] → 'f6b0f54777f3...23d951b0d08e6' == 'f6b0f54777f3...23d951b0d08e6'
L240 stored["published"] == revisions[published] → 'ddf2f20dbc30...7e019cb7dc26a' == 'ddf2f20dbc30...7e019cb7dc26a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddf2f20dbc3...e019cb7dc26a'} == {'ddf2f20dbc3...e019cb7dc26a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'f6b0f54777f3...23d951b0d08e6' == 'f6b0f54777f3...23d951b0d08e6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddf2f20dbc3...3d951b0d08e6'} == {'ddf2f20dbc3...3d951b0d08e6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → '887f67017193...b13edba64aa1a' == '887f67017193...b13edba64aa1a'
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → '887f67017193...b13edba64aa1a' == '887f67017193...b13edba64aa1a'
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → '2cc2d38b21d6...91a27f1e749b8' == '2cc2d38b21d6...91a27f1e749b8'
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → '2cc2d38b21d6...91a27f1e749b8' == '2cc2d38b21d6...91a27f1e749b8'
L240 stored["published"] == revisions[published] → 'fddd621ef3ef...be81dce616347' == 'fddd621ef3ef...be81dce616347'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fddd621ef3e...e81dce616347'} == {'fddd621ef3e...e81dce616347'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2cc2d38b21d6...91a27f1e749b8' == '2cc2d38b21d6...91a27f1e749b8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cc2d38b21d...e81dce616347'} == {'2cc2d38b21d...e81dce616347'}
L239 stored["draft"] == revisions[draft] → 'b24dfc1c871e...6c0db5ff90101' == 'b24dfc1c871e...6c0db5ff90101'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b24dfc1c871e...6c0db5ff90101' == 'b24dfc1c871e...6c0db5ff90101'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8c221eaea5a1...169a43b054624' == '8c221eaea5a1...169a43b054624'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8c221eaea5a1...169a43b054624' == '8c221eaea5a1...169a43b054624'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
