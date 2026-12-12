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
L240 stored["published"] == revisions[published] → 'fb63d103db47...a25c9a342c5c8' == 'fb63d103db47...a25c9a342c5c8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fb63d103db4...25c9a342c5c8'} == {'fb63d103db4...25c9a342c5c8'}
L239 stored["draft"] == revisions[draft] → '5aa6c98a924a...a41bba5a04d84' == '5aa6c98a924a...a41bba5a04d84'
L240 stored["published"] == revisions[published] → 'fb63d103db47...a25c9a342c5c8' == 'fb63d103db47...a25c9a342c5c8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fb63d103db4...25c9a342c5c8'} == {'fb63d103db4...25c9a342c5c8'}
L239 stored["draft"] == revisions[draft] → '5aa6c98a924a...a41bba5a04d84' == '5aa6c98a924a...a41bba5a04d84'
L240 stored["published"] == revisions[published] → 'fb63d103db47...a25c9a342c5c8' == 'fb63d103db47...a25c9a342c5c8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fb63d103db4...25c9a342c5c8'} == {'fb63d103db4...25c9a342c5c8'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5aa6c98a924a...a41bba5a04d84' == '5aa6c98a924a...a41bba5a04d84'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5aa6c98a924...25c9a342c5c8'} == {'5aa6c98a924...25c9a342c5c8'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → '8478ca9bbbd2...471a35cbf7210' == '8478ca9bbbd2...471a35cbf7210'
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → '8478ca9bbbd2...471a35cbf7210' == '8478ca9bbbd2...471a35cbf7210'
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → '3f5314051e2e...d36fd594eed39' == '3f5314051e2e...d36fd594eed39'
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → '3f5314051e2e...d36fd594eed39' == '3f5314051e2e...d36fd594eed39'
L240 stored["published"] == revisions[published] → '3eb478974f39...56975a1fe35e9' == '3eb478974f39...56975a1fe35e9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...6975a1fe35e9'} == {'3eb478974f3...6975a1fe35e9'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3f5314051e2e...d36fd594eed39' == '3f5314051e2e...d36fd594eed39'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3eb478974f3...36fd594eed39'} == {'3eb478974f3...36fd594eed39'}
L239 stored["draft"] == revisions[draft] → '41918c1fbc91...54a2b5186699c' == '41918c1fbc91...54a2b5186699c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '41918c1fbc91...54a2b5186699c' == '41918c1fbc91...54a2b5186699c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '198705adce91...0dcee2bfb8d97' == '198705adce91...0dcee2bfb8d97'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '198705adce91...0dcee2bfb8d97' == '198705adce91...0dcee2bfb8d97'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
