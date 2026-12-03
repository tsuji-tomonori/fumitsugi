# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'b5c8b07fd710...7fbf86cf6d7d7' == 'b5c8b07fd710...7fbf86cf6d7d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b5c8b07fd71...fbf86cf6d7d7'} == {'b5c8b07fd71...fbf86cf6d7d7'}
L201 stored["draft"] == revisions[draft] → '2941be9f915d...f220b14b81904' == '2941be9f915d...f220b14b81904'
L202 stored["published"] == revisions[published] → 'b5c8b07fd710...7fbf86cf6d7d7' == 'b5c8b07fd710...7fbf86cf6d7d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b5c8b07fd71...fbf86cf6d7d7'} == {'b5c8b07fd71...fbf86cf6d7d7'}
L201 stored["draft"] == revisions[draft] → '2941be9f915d...f220b14b81904' == '2941be9f915d...f220b14b81904'
L202 stored["published"] == revisions[published] → 'b5c8b07fd710...7fbf86cf6d7d7' == 'b5c8b07fd710...7fbf86cf6d7d7'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b5c8b07fd71...fbf86cf6d7d7'} == {'b5c8b07fd71...fbf86cf6d7d7'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '2941be9f915d...f220b14b81904' == '2941be9f915d...f220b14b81904'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2941be9f915...fbf86cf6d7d7'} == {'2941be9f915...fbf86cf6d7d7'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → '44dd601cf04e...5bf6c24ce35a9' == '44dd601cf04e...5bf6c24ce35a9'
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → '44dd601cf04e...5bf6c24ce35a9' == '44dd601cf04e...5bf6c24ce35a9'
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → 'bbc0f8f9e4e6...d9bb1e786b1ab' == 'bbc0f8f9e4e6...d9bb1e786b1ab'
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → 'bbc0f8f9e4e6...d9bb1e786b1ab' == 'bbc0f8f9e4e6...d9bb1e786b1ab'
L202 stored["published"] == revisions[published] → '5b7aa9bb9195...3d6bfbd1b5988' == '5b7aa9bb9195...3d6bfbd1b5988'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...d6bfbd1b5988'} == {'5b7aa9bb919...d6bfbd1b5988'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'bbc0f8f9e4e6...d9bb1e786b1ab' == 'bbc0f8f9e4e6...d9bb1e786b1ab'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b7aa9bb919...9bb1e786b1ab'} == {'5b7aa9bb919...9bb1e786b1ab'}
L201 stored["draft"] == revisions[draft] → '718954764cd9...57f56384b6f04' == '718954764cd9...57f56384b6f04'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '718954764cd9...57f56384b6f04' == '718954764cd9...57f56384b6f04'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '61ec26f96371...56305bbb002b0' == '61ec26f96371...56305bbb002b0'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '61ec26f96371...56305bbb002b0' == '61ec26f96371...56305bbb002b0'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
