# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'd50abcbbf3c4...cc0367ee729be' == 'd50abcbbf3c4...cc0367ee729be'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d50abcbbf3c...c0367ee729be'} == {'d50abcbbf3c...c0367ee729be'}
L201 stored["draft"] == revisions[draft] → '019c67487a69...268f3e937ee4a' == '019c67487a69...268f3e937ee4a'
L202 stored["published"] == revisions[published] → 'd50abcbbf3c4...cc0367ee729be' == 'd50abcbbf3c4...cc0367ee729be'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d50abcbbf3c...c0367ee729be'} == {'d50abcbbf3c...c0367ee729be'}
L201 stored["draft"] == revisions[draft] → '019c67487a69...268f3e937ee4a' == '019c67487a69...268f3e937ee4a'
L202 stored["published"] == revisions[published] → 'd50abcbbf3c4...cc0367ee729be' == 'd50abcbbf3c4...cc0367ee729be'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d50abcbbf3c...c0367ee729be'} == {'d50abcbbf3c...c0367ee729be'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '019c67487a69...268f3e937ee4a' == '019c67487a69...268f3e937ee4a'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'019c67487a6...c0367ee729be'} == {'019c67487a6...c0367ee729be'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → '2cfbf93eab9d...cacad6d7a0aae' == '2cfbf93eab9d...cacad6d7a0aae'
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → '2cfbf93eab9d...cacad6d7a0aae' == '2cfbf93eab9d...cacad6d7a0aae'
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → '30d248f6d7a4...a83f5bcd25f4c' == '30d248f6d7a4...a83f5bcd25f4c'
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → '30d248f6d7a4...a83f5bcd25f4c' == '30d248f6d7a4...a83f5bcd25f4c'
L202 stored["published"] == revisions[published] → 'f478cedcc39a...034ac1a50652f' == 'f478cedcc39a...034ac1a50652f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f478cedcc39...34ac1a50652f'} == {'f478cedcc39...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '30d248f6d7a4...a83f5bcd25f4c' == '30d248f6d7a4...a83f5bcd25f4c'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'30d248f6d7a...34ac1a50652f'} == {'30d248f6d7a...34ac1a50652f'}
L201 stored["draft"] == revisions[draft] → '625504ca5fee...d0f5af2b79bb6' == '625504ca5fee...d0f5af2b79bb6'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '625504ca5fee...d0f5af2b79bb6' == '625504ca5fee...d0f5af2b79bb6'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'ae9a97f535f6...8e437ecdaeb02' == 'ae9a97f535f6...8e437ecdaeb02'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'ae9a97f535f6...8e437ecdaeb02' == 'ae9a97f535f6...8e437ecdaeb02'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
