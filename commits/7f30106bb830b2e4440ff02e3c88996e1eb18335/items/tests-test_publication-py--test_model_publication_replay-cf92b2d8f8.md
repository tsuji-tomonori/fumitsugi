# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'c6c30a9d0341...57545462a10fe' == 'c6c30a9d0341...57545462a10fe'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6c30a9d034...7545462a10fe'} == {'c6c30a9d034...7545462a10fe'}
L204 stored["draft"] == revisions[draft] → 'b0483ead103d...05787cb50f734' == 'b0483ead103d...05787cb50f734'
L205 stored["published"] == revisions[published] → 'c6c30a9d0341...57545462a10fe' == 'c6c30a9d0341...57545462a10fe'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6c30a9d034...7545462a10fe'} == {'c6c30a9d034...7545462a10fe'}
L204 stored["draft"] == revisions[draft] → 'b0483ead103d...05787cb50f734' == 'b0483ead103d...05787cb50f734'
L205 stored["published"] == revisions[published] → 'c6c30a9d0341...57545462a10fe' == 'c6c30a9d0341...57545462a10fe'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6c30a9d034...7545462a10fe'} == {'c6c30a9d034...7545462a10fe'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'b0483ead103d...05787cb50f734' == 'b0483ead103d...05787cb50f734'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b0483ead103...7545462a10fe'} == {'b0483ead103...7545462a10fe'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → 'e101bedc8a30...570eef65fdf85' == 'e101bedc8a30...570eef65fdf85'
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → 'e101bedc8a30...570eef65fdf85' == 'e101bedc8a30...570eef65fdf85'
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → '5628b4b60cb4...a09ecad0334be' == '5628b4b60cb4...a09ecad0334be'
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → '5628b4b60cb4...a09ecad0334be' == '5628b4b60cb4...a09ecad0334be'
L205 stored["published"] == revisions[published] → 'aa1338761a16...465cd6c7611f9' == 'aa1338761a16...465cd6c7611f9'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa1338761a1...65cd6c7611f9'} == {'aa1338761a1...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '5628b4b60cb4...a09ecad0334be' == '5628b4b60cb4...a09ecad0334be'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5628b4b60cb...65cd6c7611f9'} == {'5628b4b60cb...65cd6c7611f9'}
L204 stored["draft"] == revisions[draft] → '04ac1124d2ab...914e6c04cc8f4' == '04ac1124d2ab...914e6c04cc8f4'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '04ac1124d2ab...914e6c04cc8f4' == '04ac1124d2ab...914e6c04cc8f4'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '247e3a5961d8...c190d18cc8122' == '247e3a5961d8...c190d18cc8122'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '247e3a5961d8...c190d18cc8122' == '247e3a5961d8...c190d18cc8122'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
