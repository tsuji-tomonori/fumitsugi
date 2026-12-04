# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '001368d32c23...45cc92cf025d7' == '001368d32c23...45cc92cf025d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'001368d32c2...5cc92cf025d7'} == {'001368d32c2...5cc92cf025d7'}
L201 stored["draft"] == revisions[draft] → '273d6cc17555...f1cf65134bbbb' == '273d6cc17555...f1cf65134bbbb'
L202 stored["published"] == revisions[published] → '001368d32c23...45cc92cf025d7' == '001368d32c23...45cc92cf025d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'001368d32c2...5cc92cf025d7'} == {'001368d32c2...5cc92cf025d7'}
L201 stored["draft"] == revisions[draft] → '273d6cc17555...f1cf65134bbbb' == '273d6cc17555...f1cf65134bbbb'
L202 stored["published"] == revisions[published] → '001368d32c23...45cc92cf025d7' == '001368d32c23...45cc92cf025d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'001368d32c2...5cc92cf025d7'} == {'001368d32c2...5cc92cf025d7'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '273d6cc17555...f1cf65134bbbb' == '273d6cc17555...f1cf65134bbbb'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'001368d32c2...1cf65134bbbb'} == {'001368d32c2...1cf65134bbbb'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → '74844eb1074c...22cfb57219590' == '74844eb1074c...22cfb57219590'
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → '74844eb1074c...22cfb57219590' == '74844eb1074c...22cfb57219590'
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → 'b19ec96229a3...b7a4c83a4409e' == 'b19ec96229a3...b7a4c83a4409e'
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → 'b19ec96229a3...b7a4c83a4409e' == 'b19ec96229a3...b7a4c83a4409e'
L202 stored["published"] == revisions[published] → 'f587c2e6fa3c...48ec15043cb78' == 'f587c2e6fa3c...48ec15043cb78'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f587c2e6fa3...8ec15043cb78'} == {'f587c2e6fa3...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'b19ec96229a3...b7a4c83a4409e' == 'b19ec96229a3...b7a4c83a4409e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b19ec96229a...8ec15043cb78'} == {'b19ec96229a...8ec15043cb78'}
L201 stored["draft"] == revisions[draft] → '348a25de3238...84c949bf6d8af' == '348a25de3238...84c949bf6d8af'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '348a25de3238...84c949bf6d8af' == '348a25de3238...84c949bf6d8af'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'dd460a3a1be1...6918d1ef637d9' == 'dd460a3a1be1...6918d1ef637d9'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'dd460a3a1be1...6918d1ef637d9' == 'dd460a3a1be1...6918d1ef637d9'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
