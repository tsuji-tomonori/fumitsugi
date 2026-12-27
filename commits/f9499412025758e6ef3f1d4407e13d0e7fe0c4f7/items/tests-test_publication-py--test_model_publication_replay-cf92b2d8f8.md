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
L247 stored["published"] == revisions[published] → '6a489bb94d72...cf1878b5e26e3' == '6a489bb94d72...cf1878b5e26e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a489bb94d7...f1878b5e26e3'} == {'6a489bb94d7...f1878b5e26e3'}
L246 stored["draft"] == revisions[draft] → 'f5dbe4470f9f...09531d16ee591' == 'f5dbe4470f9f...09531d16ee591'
L247 stored["published"] == revisions[published] → '6a489bb94d72...cf1878b5e26e3' == '6a489bb94d72...cf1878b5e26e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a489bb94d7...f1878b5e26e3'} == {'6a489bb94d7...f1878b5e26e3'}
L246 stored["draft"] == revisions[draft] → 'f5dbe4470f9f...09531d16ee591' == 'f5dbe4470f9f...09531d16ee591'
L247 stored["published"] == revisions[published] → '6a489bb94d72...cf1878b5e26e3' == '6a489bb94d72...cf1878b5e26e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a489bb94d7...f1878b5e26e3'} == {'6a489bb94d7...f1878b5e26e3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f5dbe4470f9f...09531d16ee591' == 'f5dbe4470f9f...09531d16ee591'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a489bb94d7...9531d16ee591'} == {'6a489bb94d7...9531d16ee591'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → '3ba424371ab3...1d73ea5f41285' == '3ba424371ab3...1d73ea5f41285'
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → '3ba424371ab3...1d73ea5f41285' == '3ba424371ab3...1d73ea5f41285'
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → '6f168079963a...5de81086dd05c' == '6f168079963a...5de81086dd05c'
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → '6f168079963a...5de81086dd05c' == '6f168079963a...5de81086dd05c'
L247 stored["published"] == revisions[published] → '5be02f30ef37...1e3aaaefc01c8' == '5be02f30ef37...1e3aaaefc01c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...e3aaaefc01c8'} == {'5be02f30ef3...e3aaaefc01c8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6f168079963a...5de81086dd05c' == '6f168079963a...5de81086dd05c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5be02f30ef3...de81086dd05c'} == {'5be02f30ef3...de81086dd05c'}
L246 stored["draft"] == revisions[draft] → '65d022cf3cd8...fc79cae88e4a3' == '65d022cf3cd8...fc79cae88e4a3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '65d022cf3cd8...fc79cae88e4a3' == '65d022cf3cd8...fc79cae88e4a3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '55edcd4a5d10...2cf1bc66e4073' == '55edcd4a5d10...2cf1bc66e4073'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '55edcd4a5d10...2cf1bc66e4073' == '55edcd4a5d10...2cf1bc66e4073'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
