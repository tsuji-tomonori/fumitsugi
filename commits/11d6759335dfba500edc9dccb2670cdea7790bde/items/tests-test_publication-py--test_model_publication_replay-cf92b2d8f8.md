# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'c48b4d380ffc...8d9616978d562' == 'c48b4d380ffc...8d9616978d562'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c48b4d380ff...d9616978d562'} == {'c48b4d380ff...d9616978d562'}
L201 stored["draft"] == revisions[draft] → '003568ac5601...4c6a5c6a5a78b' == '003568ac5601...4c6a5c6a5a78b'
L202 stored["published"] == revisions[published] → 'c48b4d380ffc...8d9616978d562' == 'c48b4d380ffc...8d9616978d562'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c48b4d380ff...d9616978d562'} == {'c48b4d380ff...d9616978d562'}
L201 stored["draft"] == revisions[draft] → '003568ac5601...4c6a5c6a5a78b' == '003568ac5601...4c6a5c6a5a78b'
L202 stored["published"] == revisions[published] → 'c48b4d380ffc...8d9616978d562' == 'c48b4d380ffc...8d9616978d562'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c48b4d380ff...d9616978d562'} == {'c48b4d380ff...d9616978d562'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '003568ac5601...4c6a5c6a5a78b' == '003568ac5601...4c6a5c6a5a78b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'003568ac560...d9616978d562'} == {'003568ac560...d9616978d562'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → 'e83ad58f8be9...1a4ce6eb86113' == 'e83ad58f8be9...1a4ce6eb86113'
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → 'e83ad58f8be9...1a4ce6eb86113' == 'e83ad58f8be9...1a4ce6eb86113'
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → '1b507b131257...2da81fac8d629' == '1b507b131257...2da81fac8d629'
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → '1b507b131257...2da81fac8d629' == '1b507b131257...2da81fac8d629'
L202 stored["published"] == revisions[published] → 'f9ad8a62ab97...52893309a344e' == 'f9ad8a62ab97...52893309a344e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f9ad8a62ab9...2893309a344e'} == {'f9ad8a62ab9...2893309a344e'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '1b507b131257...2da81fac8d629' == '1b507b131257...2da81fac8d629'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b507b13125...2893309a344e'} == {'1b507b13125...2893309a344e'}
L201 stored["draft"] == revisions[draft] → '9282a59b54bc...20cb29da44a82' == '9282a59b54bc...20cb29da44a82'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '9282a59b54bc...20cb29da44a82' == '9282a59b54bc...20cb29da44a82'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'c5f6c9612e7d...88758b341658e' == 'c5f6c9612e7d...88758b341658e'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'c5f6c9612e7d...88758b341658e' == 'c5f6c9612e7d...88758b341658e'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
