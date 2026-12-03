# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'b32c4fb9b69a...cdd9701e95bbe' == 'b32c4fb9b69a...cdd9701e95bbe'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b32c4fb9b69...dd9701e95bbe'} == {'b32c4fb9b69...dd9701e95bbe'}
L201 stored["draft"] == revisions[draft] → '2c3b9787834f...77659caf572d5' == '2c3b9787834f...77659caf572d5'
L202 stored["published"] == revisions[published] → 'b32c4fb9b69a...cdd9701e95bbe' == 'b32c4fb9b69a...cdd9701e95bbe'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b32c4fb9b69...dd9701e95bbe'} == {'b32c4fb9b69...dd9701e95bbe'}
L201 stored["draft"] == revisions[draft] → '2c3b9787834f...77659caf572d5' == '2c3b9787834f...77659caf572d5'
L202 stored["published"] == revisions[published] → 'b32c4fb9b69a...cdd9701e95bbe' == 'b32c4fb9b69a...cdd9701e95bbe'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b32c4fb9b69...dd9701e95bbe'} == {'b32c4fb9b69...dd9701e95bbe'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '2c3b9787834f...77659caf572d5' == '2c3b9787834f...77659caf572d5'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3b9787834...dd9701e95bbe'} == {'2c3b9787834...dd9701e95bbe'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → '4163308b2738...715b11c30e6f5' == '4163308b2738...715b11c30e6f5'
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → '4163308b2738...715b11c30e6f5' == '4163308b2738...715b11c30e6f5'
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → 'a30cb134104c...ae1aa0c01a527' == 'a30cb134104c...ae1aa0c01a527'
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → 'a30cb134104c...ae1aa0c01a527' == 'a30cb134104c...ae1aa0c01a527'
L202 stored["published"] == revisions[published] → '33afcf2a82e2...5f4855763c3d3' == '33afcf2a82e2...5f4855763c3d3'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...f4855763c3d3'} == {'33afcf2a82e...f4855763c3d3'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'a30cb134104c...ae1aa0c01a527' == 'a30cb134104c...ae1aa0c01a527'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33afcf2a82e...e1aa0c01a527'} == {'33afcf2a82e...e1aa0c01a527'}
L201 stored["draft"] == revisions[draft] → '4055c5dc4ca4...ae4cd758afd48' == '4055c5dc4ca4...ae4cd758afd48'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '4055c5dc4ca4...ae4cd758afd48' == '4055c5dc4ca4...ae4cd758afd48'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '705412b3b717...3894b01df9d31' == '705412b3b717...3894b01df9d31'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '705412b3b717...3894b01df9d31' == '705412b3b717...3894b01df9d31'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
