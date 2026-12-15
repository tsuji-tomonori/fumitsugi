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
L247 stored["published"] == revisions[published] → '4a2cb8d31180...7c527a0110ecb' == '4a2cb8d31180...7c527a0110ecb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a2cb8d3118...c527a0110ecb'} == {'4a2cb8d3118...c527a0110ecb'}
L246 stored["draft"] == revisions[draft] → '637280464001...994d74b5234b4' == '637280464001...994d74b5234b4'
L247 stored["published"] == revisions[published] → '4a2cb8d31180...7c527a0110ecb' == '4a2cb8d31180...7c527a0110ecb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a2cb8d3118...c527a0110ecb'} == {'4a2cb8d3118...c527a0110ecb'}
L246 stored["draft"] == revisions[draft] → '637280464001...994d74b5234b4' == '637280464001...994d74b5234b4'
L247 stored["published"] == revisions[published] → '4a2cb8d31180...7c527a0110ecb' == '4a2cb8d31180...7c527a0110ecb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a2cb8d3118...c527a0110ecb'} == {'4a2cb8d3118...c527a0110ecb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '637280464001...994d74b5234b4' == '637280464001...994d74b5234b4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a2cb8d3118...94d74b5234b4'} == {'4a2cb8d3118...94d74b5234b4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → 'e31aaf56edb9...1e21002ac6691' == 'e31aaf56edb9...1e21002ac6691'
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → 'e31aaf56edb9...1e21002ac6691' == 'e31aaf56edb9...1e21002ac6691'
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → 'e1582a031774...6934c096493a7' == 'e1582a031774...6934c096493a7'
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → 'e1582a031774...6934c096493a7' == 'e1582a031774...6934c096493a7'
L247 stored["published"] == revisions[published] → '4e9e52322f83...9b0b2b57facee' == '4e9e52322f83...9b0b2b57facee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...b0b2b57facee'} == {'4e9e52322f8...b0b2b57facee'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e1582a031774...6934c096493a7' == 'e1582a031774...6934c096493a7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e9e52322f8...934c096493a7'} == {'4e9e52322f8...934c096493a7'}
L246 stored["draft"] == revisions[draft] → 'd836ab237491...998ef0c95eee5' == 'd836ab237491...998ef0c95eee5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd836ab237491...998ef0c95eee5' == 'd836ab237491...998ef0c95eee5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '6831657dd6b7...73042464cff1c' == '6831657dd6b7...73042464cff1c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '6831657dd6b7...73042464cff1c' == '6831657dd6b7...73042464cff1c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
