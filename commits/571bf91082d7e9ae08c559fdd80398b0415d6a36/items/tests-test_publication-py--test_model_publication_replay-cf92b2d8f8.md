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
L247 stored["published"] == revisions[published] → 'c324f72b02cb...4cbeee4c68310' == 'c324f72b02cb...4cbeee4c68310'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c324f72b02c...cbeee4c68310'} == {'c324f72b02c...cbeee4c68310'}
L246 stored["draft"] == revisions[draft] → '830b9a529a64...6854f1c53ec24' == '830b9a529a64...6854f1c53ec24'
L247 stored["published"] == revisions[published] → 'c324f72b02cb...4cbeee4c68310' == 'c324f72b02cb...4cbeee4c68310'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c324f72b02c...cbeee4c68310'} == {'c324f72b02c...cbeee4c68310'}
L246 stored["draft"] == revisions[draft] → '830b9a529a64...6854f1c53ec24' == '830b9a529a64...6854f1c53ec24'
L247 stored["published"] == revisions[published] → 'c324f72b02cb...4cbeee4c68310' == 'c324f72b02cb...4cbeee4c68310'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c324f72b02c...cbeee4c68310'} == {'c324f72b02c...cbeee4c68310'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '830b9a529a64...6854f1c53ec24' == '830b9a529a64...6854f1c53ec24'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'830b9a529a6...cbeee4c68310'} == {'830b9a529a6...cbeee4c68310'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → '737938d304a9...b3375af097127' == '737938d304a9...b3375af097127'
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → '737938d304a9...b3375af097127' == '737938d304a9...b3375af097127'
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → '05179dbd7bcf...669ec01777031' == '05179dbd7bcf...669ec01777031'
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → '05179dbd7bcf...669ec01777031' == '05179dbd7bcf...669ec01777031'
L247 stored["published"] == revisions[published] → 'f8da9b888d65...f734d64688913' == 'f8da9b888d65...f734d64688913'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8da9b888d6...734d64688913'} == {'f8da9b888d6...734d64688913'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '05179dbd7bcf...669ec01777031' == '05179dbd7bcf...669ec01777031'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05179dbd7bc...734d64688913'} == {'05179dbd7bc...734d64688913'}
L246 stored["draft"] == revisions[draft] → 'dbba5ad20a0f...4135f432395f1' == 'dbba5ad20a0f...4135f432395f1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'dbba5ad20a0f...4135f432395f1' == 'dbba5ad20a0f...4135f432395f1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '44a4f30b9a0c...3ddd5ee3d4e1e' == '44a4f30b9a0c...3ddd5ee3d4e1e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '44a4f30b9a0c...3ddd5ee3d4e1e' == '44a4f30b9a0c...3ddd5ee3d4e1e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
