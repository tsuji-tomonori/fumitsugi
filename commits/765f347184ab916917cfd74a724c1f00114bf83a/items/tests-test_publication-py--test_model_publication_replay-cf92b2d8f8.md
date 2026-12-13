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
L240 stored["published"] == revisions[published] → '3bc3f126ca8f...e32d7407ec8f7' == '3bc3f126ca8f...e32d7407ec8f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bc3f126ca8...32d7407ec8f7'} == {'3bc3f126ca8...32d7407ec8f7'}
L239 stored["draft"] == revisions[draft] → '3578959c11fa...b61a9032953ba' == '3578959c11fa...b61a9032953ba'
L240 stored["published"] == revisions[published] → '3bc3f126ca8f...e32d7407ec8f7' == '3bc3f126ca8f...e32d7407ec8f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bc3f126ca8...32d7407ec8f7'} == {'3bc3f126ca8...32d7407ec8f7'}
L239 stored["draft"] == revisions[draft] → '3578959c11fa...b61a9032953ba' == '3578959c11fa...b61a9032953ba'
L240 stored["published"] == revisions[published] → '3bc3f126ca8f...e32d7407ec8f7' == '3bc3f126ca8f...e32d7407ec8f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bc3f126ca8...32d7407ec8f7'} == {'3bc3f126ca8...32d7407ec8f7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3578959c11fa...b61a9032953ba' == '3578959c11fa...b61a9032953ba'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3578959c11f...32d7407ec8f7'} == {'3578959c11f...32d7407ec8f7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → 'cb81336ef6e4...e98d88ee36410' == 'cb81336ef6e4...e98d88ee36410'
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → 'cb81336ef6e4...e98d88ee36410' == 'cb81336ef6e4...e98d88ee36410'
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → 'df389896101e...ea0565fdc438a' == 'df389896101e...ea0565fdc438a'
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → 'df389896101e...ea0565fdc438a' == 'df389896101e...ea0565fdc438a'
L240 stored["published"] == revisions[published] → '08d69d3f5c11...4c10f172ec07d' == '08d69d3f5c11...4c10f172ec07d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...c10f172ec07d'} == {'08d69d3f5c1...c10f172ec07d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'df389896101e...ea0565fdc438a' == 'df389896101e...ea0565fdc438a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d69d3f5c1...a0565fdc438a'} == {'08d69d3f5c1...a0565fdc438a'}
L239 stored["draft"] == revisions[draft] → 'c019c24933aa...728e6eb2125be' == 'c019c24933aa...728e6eb2125be'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c019c24933aa...728e6eb2125be' == 'c019c24933aa...728e6eb2125be'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8f61f04841e4...4555697e90b69' == '8f61f04841e4...4555697e90b69'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8f61f04841e4...4555697e90b69' == '8f61f04841e4...4555697e90b69'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
