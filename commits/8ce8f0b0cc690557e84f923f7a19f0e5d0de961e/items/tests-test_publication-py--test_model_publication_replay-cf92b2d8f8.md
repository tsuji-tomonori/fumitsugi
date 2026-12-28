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
L247 stored["published"] == revisions[published] → 'f3b4de0a1914...1afae5f55b940' == 'f3b4de0a1914...1afae5f55b940'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f3b4de0a191...afae5f55b940'} == {'f3b4de0a191...afae5f55b940'}
L246 stored["draft"] == revisions[draft] → '5f5b5f183709...768de82887d0d' == '5f5b5f183709...768de82887d0d'
L247 stored["published"] == revisions[published] → 'f3b4de0a1914...1afae5f55b940' == 'f3b4de0a1914...1afae5f55b940'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f3b4de0a191...afae5f55b940'} == {'f3b4de0a191...afae5f55b940'}
L246 stored["draft"] == revisions[draft] → '5f5b5f183709...768de82887d0d' == '5f5b5f183709...768de82887d0d'
L247 stored["published"] == revisions[published] → 'f3b4de0a1914...1afae5f55b940' == 'f3b4de0a1914...1afae5f55b940'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f3b4de0a191...afae5f55b940'} == {'f3b4de0a191...afae5f55b940'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5f5b5f183709...768de82887d0d' == '5f5b5f183709...768de82887d0d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f5b5f18370...afae5f55b940'} == {'5f5b5f18370...afae5f55b940'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → '1e08854aff3a...fd9636d4ecb62' == '1e08854aff3a...fd9636d4ecb62'
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → '1e08854aff3a...fd9636d4ecb62' == '1e08854aff3a...fd9636d4ecb62'
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → '09dfb9408b08...ebbe0abf5eeb8' == '09dfb9408b08...ebbe0abf5eeb8'
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → '09dfb9408b08...ebbe0abf5eeb8' == '09dfb9408b08...ebbe0abf5eeb8'
L247 stored["published"] == revisions[published] → 'f2551fe0cd3e...21032d7f5e5eb' == 'f2551fe0cd3e...21032d7f5e5eb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f2551fe0cd3...1032d7f5e5eb'} == {'f2551fe0cd3...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '09dfb9408b08...ebbe0abf5eeb8' == '09dfb9408b08...ebbe0abf5eeb8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'09dfb9408b0...1032d7f5e5eb'} == {'09dfb9408b0...1032d7f5e5eb'}
L246 stored["draft"] == revisions[draft] → 'ef95db8554c8...5007e7ad44a7c' == 'ef95db8554c8...5007e7ad44a7c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ef95db8554c8...5007e7ad44a7c' == 'ef95db8554c8...5007e7ad44a7c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '87117792854b...7686f7c4c2189' == '87117792854b...7686f7c4c2189'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '87117792854b...7686f7c4c2189' == '87117792854b...7686f7c4c2189'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
