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
L240 stored["published"] == revisions[published] → '3fc27eabecb7...5a1466fd074bd' == '3fc27eabecb7...5a1466fd074bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3fc27eabecb...a1466fd074bd'} == {'3fc27eabecb...a1466fd074bd'}
L239 stored["draft"] == revisions[draft] → '0e3c9829a3c8...1808783282756' == '0e3c9829a3c8...1808783282756'
L240 stored["published"] == revisions[published] → '3fc27eabecb7...5a1466fd074bd' == '3fc27eabecb7...5a1466fd074bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3fc27eabecb...a1466fd074bd'} == {'3fc27eabecb...a1466fd074bd'}
L239 stored["draft"] == revisions[draft] → '0e3c9829a3c8...1808783282756' == '0e3c9829a3c8...1808783282756'
L240 stored["published"] == revisions[published] → '3fc27eabecb7...5a1466fd074bd' == '3fc27eabecb7...5a1466fd074bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3fc27eabecb...a1466fd074bd'} == {'3fc27eabecb...a1466fd074bd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0e3c9829a3c8...1808783282756' == '0e3c9829a3c8...1808783282756'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e3c9829a3c...a1466fd074bd'} == {'0e3c9829a3c...a1466fd074bd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → '9a44e7f826f6...4d2b2c5fdc854' == '9a44e7f826f6...4d2b2c5fdc854'
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → '9a44e7f826f6...4d2b2c5fdc854' == '9a44e7f826f6...4d2b2c5fdc854'
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → '07b979de1541...d28859050f5d3' == '07b979de1541...d28859050f5d3'
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → '07b979de1541...d28859050f5d3' == '07b979de1541...d28859050f5d3'
L240 stored["published"] == revisions[published] → '4003092b4b61...d21681b946f92' == '4003092b4b61...d21681b946f92'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4003092b4b6...21681b946f92'} == {'4003092b4b6...21681b946f92'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '07b979de1541...d28859050f5d3' == '07b979de1541...d28859050f5d3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'07b979de154...21681b946f92'} == {'07b979de154...21681b946f92'}
L239 stored["draft"] == revisions[draft] → '9317faf50f1e...88372d2ec3852' == '9317faf50f1e...88372d2ec3852'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9317faf50f1e...88372d2ec3852' == '9317faf50f1e...88372d2ec3852'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '76a8010b5d76...76783089fb4d8' == '76a8010b5d76...76783089fb4d8'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '76a8010b5d76...76783089fb4d8' == '76a8010b5d76...76783089fb4d8'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
