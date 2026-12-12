# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '3a8fded157d6...d87b0b560cd9a' == '3a8fded157d6...d87b0b560cd9a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a8fded157d...87b0b560cd9a'} == {'3a8fded157d...87b0b560cd9a'}
L204 stored["draft"] == revisions[draft] → 'a6eae8a55496...d51b66c4996d3' == 'a6eae8a55496...d51b66c4996d3'
L205 stored["published"] == revisions[published] → '3a8fded157d6...d87b0b560cd9a' == '3a8fded157d6...d87b0b560cd9a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a8fded157d...87b0b560cd9a'} == {'3a8fded157d...87b0b560cd9a'}
L204 stored["draft"] == revisions[draft] → 'a6eae8a55496...d51b66c4996d3' == 'a6eae8a55496...d51b66c4996d3'
L205 stored["published"] == revisions[published] → '3a8fded157d6...d87b0b560cd9a' == '3a8fded157d6...d87b0b560cd9a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a8fded157d...87b0b560cd9a'} == {'3a8fded157d...87b0b560cd9a'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'a6eae8a55496...d51b66c4996d3' == 'a6eae8a55496...d51b66c4996d3'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a8fded157d...51b66c4996d3'} == {'3a8fded157d...51b66c4996d3'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → '69b0c6d78a7d...5a34311c0d231' == '69b0c6d78a7d...5a34311c0d231'
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → '69b0c6d78a7d...5a34311c0d231' == '69b0c6d78a7d...5a34311c0d231'
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → '1c6372849fbd...f923e0c7f067c' == '1c6372849fbd...f923e0c7f067c'
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → '1c6372849fbd...f923e0c7f067c' == '1c6372849fbd...f923e0c7f067c'
L205 stored["published"] == revisions[published] → '63871c0cc8f6...cf9614e1e9cb8' == '63871c0cc8f6...cf9614e1e9cb8'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63871c0cc8f...f9614e1e9cb8'} == {'63871c0cc8f...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '1c6372849fbd...f923e0c7f067c' == '1c6372849fbd...f923e0c7f067c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1c6372849fb...f9614e1e9cb8'} == {'1c6372849fb...f9614e1e9cb8'}
L204 stored["draft"] == revisions[draft] → '4d2dfa9fd740...2edb5342b3679' == '4d2dfa9fd740...2edb5342b3679'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '4d2dfa9fd740...2edb5342b3679' == '4d2dfa9fd740...2edb5342b3679'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'df184c347319...5c35baf30b109' == 'df184c347319...5c35baf30b109'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'df184c347319...5c35baf30b109' == 'df184c347319...5c35baf30b109'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
