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
L240 stored["published"] == revisions[published] → '9070057bc324...718400d6c1fdd' == '9070057bc324...718400d6c1fdd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9070057bc32...18400d6c1fdd'} == {'9070057bc32...18400d6c1fdd'}
L239 stored["draft"] == revisions[draft] → '86228bdfcc54...96cb6946cb280' == '86228bdfcc54...96cb6946cb280'
L240 stored["published"] == revisions[published] → '9070057bc324...718400d6c1fdd' == '9070057bc324...718400d6c1fdd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9070057bc32...18400d6c1fdd'} == {'9070057bc32...18400d6c1fdd'}
L239 stored["draft"] == revisions[draft] → '86228bdfcc54...96cb6946cb280' == '86228bdfcc54...96cb6946cb280'
L240 stored["published"] == revisions[published] → '9070057bc324...718400d6c1fdd' == '9070057bc324...718400d6c1fdd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9070057bc32...18400d6c1fdd'} == {'9070057bc32...18400d6c1fdd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '86228bdfcc54...96cb6946cb280' == '86228bdfcc54...96cb6946cb280'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86228bdfcc5...18400d6c1fdd'} == {'86228bdfcc5...18400d6c1fdd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → '0f2954d38c50...ccc7c689f0d7d' == '0f2954d38c50...ccc7c689f0d7d'
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → '0f2954d38c50...ccc7c689f0d7d' == '0f2954d38c50...ccc7c689f0d7d'
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → '3ab38bff7205...878dfe896243e' == '3ab38bff7205...878dfe896243e'
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → '3ab38bff7205...878dfe896243e' == '3ab38bff7205...878dfe896243e'
L240 stored["published"] == revisions[published] → '3901e6e07880...d5a7c563b3362' == '3901e6e07880...d5a7c563b3362'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...5a7c563b3362'} == {'3901e6e0788...5a7c563b3362'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3ab38bff7205...878dfe896243e' == '3ab38bff7205...878dfe896243e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3901e6e0788...78dfe896243e'} == {'3901e6e0788...78dfe896243e'}
L239 stored["draft"] == revisions[draft] → 'e6c0a2ad6b38...893eca695f1de' == 'e6c0a2ad6b38...893eca695f1de'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e6c0a2ad6b38...893eca695f1de' == 'e6c0a2ad6b38...893eca695f1de'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a465df9fd0ab...d03df39b230d3' == 'a465df9fd0ab...d03df39b230d3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a465df9fd0ab...d03df39b230d3' == 'a465df9fd0ab...d03df39b230d3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
