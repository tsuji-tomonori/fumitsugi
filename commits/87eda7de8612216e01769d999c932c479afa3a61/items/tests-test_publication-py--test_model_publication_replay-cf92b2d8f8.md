# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '9c74a1a73b84...0152ab57068ce' == '9c74a1a73b84...0152ab57068ce'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9c74a1a73b8...152ab57068ce'} == {'9c74a1a73b8...152ab57068ce'}
L204 stored["draft"] == revisions[draft] → 'ff2110088189...9b811a8f0f954' == 'ff2110088189...9b811a8f0f954'
L205 stored["published"] == revisions[published] → '9c74a1a73b84...0152ab57068ce' == '9c74a1a73b84...0152ab57068ce'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9c74a1a73b8...152ab57068ce'} == {'9c74a1a73b8...152ab57068ce'}
L204 stored["draft"] == revisions[draft] → 'ff2110088189...9b811a8f0f954' == 'ff2110088189...9b811a8f0f954'
L205 stored["published"] == revisions[published] → '9c74a1a73b84...0152ab57068ce' == '9c74a1a73b84...0152ab57068ce'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9c74a1a73b8...152ab57068ce'} == {'9c74a1a73b8...152ab57068ce'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ff2110088189...9b811a8f0f954' == 'ff2110088189...9b811a8f0f954'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9c74a1a73b8...b811a8f0f954'} == {'9c74a1a73b8...b811a8f0f954'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → '1c2538c3b432...0ad7e0433888c' == '1c2538c3b432...0ad7e0433888c'
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → '1c2538c3b432...0ad7e0433888c' == '1c2538c3b432...0ad7e0433888c'
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → '9b0c3f55febc...bbd57e39459ec' == '9b0c3f55febc...bbd57e39459ec'
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → '9b0c3f55febc...bbd57e39459ec' == '9b0c3f55febc...bbd57e39459ec'
L205 stored["published"] == revisions[published] → '0d0080a87296...e104861def861' == '0d0080a87296...e104861def861'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...104861def861'} == {'0d0080a8729...104861def861'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '9b0c3f55febc...bbd57e39459ec' == '9b0c3f55febc...bbd57e39459ec'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d0080a8729...bd57e39459ec'} == {'0d0080a8729...bd57e39459ec'}
L204 stored["draft"] == revisions[draft] → '82eb4ba15789...a40ff5ed05f7b' == '82eb4ba15789...a40ff5ed05f7b'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '82eb4ba15789...a40ff5ed05f7b' == '82eb4ba15789...a40ff5ed05f7b'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'b27293ea5f80...5b036ac122b96' == 'b27293ea5f80...5b036ac122b96'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'b27293ea5f80...5b036ac122b96' == 'b27293ea5f80...5b036ac122b96'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
