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
L247 stored["published"] == revisions[published] → 'a4573018cfca...37cd828ea47b3' == 'a4573018cfca...37cd828ea47b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a4573018cfc...7cd828ea47b3'} == {'a4573018cfc...7cd828ea47b3'}
L246 stored["draft"] == revisions[draft] → 'c027e8f4cb10...373d5d0c5c022' == 'c027e8f4cb10...373d5d0c5c022'
L247 stored["published"] == revisions[published] → 'a4573018cfca...37cd828ea47b3' == 'a4573018cfca...37cd828ea47b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a4573018cfc...7cd828ea47b3'} == {'a4573018cfc...7cd828ea47b3'}
L246 stored["draft"] == revisions[draft] → 'c027e8f4cb10...373d5d0c5c022' == 'c027e8f4cb10...373d5d0c5c022'
L247 stored["published"] == revisions[published] → 'a4573018cfca...37cd828ea47b3' == 'a4573018cfca...37cd828ea47b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a4573018cfc...7cd828ea47b3'} == {'a4573018cfc...7cd828ea47b3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c027e8f4cb10...373d5d0c5c022' == 'c027e8f4cb10...373d5d0c5c022'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a4573018cfc...73d5d0c5c022'} == {'a4573018cfc...73d5d0c5c022'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → '12fc0fc68d41...1198ab2295d9c' == '12fc0fc68d41...1198ab2295d9c'
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → '12fc0fc68d41...1198ab2295d9c' == '12fc0fc68d41...1198ab2295d9c'
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → 'f0ebc08837ce...3be57d8cc751b' == 'f0ebc08837ce...3be57d8cc751b'
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → 'f0ebc08837ce...3be57d8cc751b' == 'f0ebc08837ce...3be57d8cc751b'
L247 stored["published"] == revisions[published] → '11360e916e66...eacd838171938' == '11360e916e66...eacd838171938'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...acd838171938'} == {'11360e916e6...acd838171938'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f0ebc08837ce...3be57d8cc751b' == 'f0ebc08837ce...3be57d8cc751b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'11360e916e6...be57d8cc751b'} == {'11360e916e6...be57d8cc751b'}
L246 stored["draft"] == revisions[draft] → '3de219a0c246...edd57fda3c87b' == '3de219a0c246...edd57fda3c87b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3de219a0c246...edd57fda3c87b' == '3de219a0c246...edd57fda3c87b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '651babfcf084...5fc97b4e28eee' == '651babfcf084...5fc97b4e28eee'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '651babfcf084...5fc97b4e28eee' == '651babfcf084...5fc97b4e28eee'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
