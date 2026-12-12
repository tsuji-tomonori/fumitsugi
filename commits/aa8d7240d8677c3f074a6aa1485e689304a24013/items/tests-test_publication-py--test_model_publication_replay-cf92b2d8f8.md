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
L240 stored["published"] == revisions[published] → 'c77993a13c90...f632be95693f7' == 'c77993a13c90...f632be95693f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c77993a13c9...632be95693f7'} == {'c77993a13c9...632be95693f7'}
L239 stored["draft"] == revisions[draft] → '626441d211b8...e9625373e1752' == '626441d211b8...e9625373e1752'
L240 stored["published"] == revisions[published] → 'c77993a13c90...f632be95693f7' == 'c77993a13c90...f632be95693f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c77993a13c9...632be95693f7'} == {'c77993a13c9...632be95693f7'}
L239 stored["draft"] == revisions[draft] → '626441d211b8...e9625373e1752' == '626441d211b8...e9625373e1752'
L240 stored["published"] == revisions[published] → 'c77993a13c90...f632be95693f7' == 'c77993a13c90...f632be95693f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c77993a13c9...632be95693f7'} == {'c77993a13c9...632be95693f7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '626441d211b8...e9625373e1752' == '626441d211b8...e9625373e1752'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'626441d211b...632be95693f7'} == {'626441d211b...632be95693f7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → 'a47e30929837...0ce563d112c4d' == 'a47e30929837...0ce563d112c4d'
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → 'a47e30929837...0ce563d112c4d' == 'a47e30929837...0ce563d112c4d'
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → 'd71e482bb9c1...b53fae294db50' == 'd71e482bb9c1...b53fae294db50'
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → 'd71e482bb9c1...b53fae294db50' == 'd71e482bb9c1...b53fae294db50'
L240 stored["published"] == revisions[published] → 'e84f0e45718d...ed95255055e2c' == 'e84f0e45718d...ed95255055e2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e84f0e45718...d95255055e2c'} == {'e84f0e45718...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd71e482bb9c1...b53fae294db50' == 'd71e482bb9c1...b53fae294db50'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d71e482bb9c...d95255055e2c'} == {'d71e482bb9c...d95255055e2c'}
L239 stored["draft"] == revisions[draft] → '68d59399bfc7...9449b8acd1254' == '68d59399bfc7...9449b8acd1254'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '68d59399bfc7...9449b8acd1254' == '68d59399bfc7...9449b8acd1254'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c9ee2078fa60...b287aa24792d4' == 'c9ee2078fa60...b287aa24792d4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c9ee2078fa60...b287aa24792d4' == 'c9ee2078fa60...b287aa24792d4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
