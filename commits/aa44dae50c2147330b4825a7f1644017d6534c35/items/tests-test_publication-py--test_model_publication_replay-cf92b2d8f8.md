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
L240 stored["published"] == revisions[published] → 'b884c906627a...b042a3adedc2b' == 'b884c906627a...b042a3adedc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b884c906627...042a3adedc2b'} == {'b884c906627...042a3adedc2b'}
L239 stored["draft"] == revisions[draft] → '69d9be69979a...1bbe022f76b12' == '69d9be69979a...1bbe022f76b12'
L240 stored["published"] == revisions[published] → 'b884c906627a...b042a3adedc2b' == 'b884c906627a...b042a3adedc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b884c906627...042a3adedc2b'} == {'b884c906627...042a3adedc2b'}
L239 stored["draft"] == revisions[draft] → '69d9be69979a...1bbe022f76b12' == '69d9be69979a...1bbe022f76b12'
L240 stored["published"] == revisions[published] → 'b884c906627a...b042a3adedc2b' == 'b884c906627a...b042a3adedc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b884c906627...042a3adedc2b'} == {'b884c906627...042a3adedc2b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '69d9be69979a...1bbe022f76b12' == '69d9be69979a...1bbe022f76b12'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'69d9be69979...042a3adedc2b'} == {'69d9be69979...042a3adedc2b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → 'b88d6d0b0967...dbd065c2f095d' == 'b88d6d0b0967...dbd065c2f095d'
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → 'b88d6d0b0967...dbd065c2f095d' == 'b88d6d0b0967...dbd065c2f095d'
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → 'e1e69216e9f3...3337e4e836d45' == 'e1e69216e9f3...3337e4e836d45'
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → 'e1e69216e9f3...3337e4e836d45' == 'e1e69216e9f3...3337e4e836d45'
L240 stored["published"] == revisions[published] → 'd2dd05ae8508...fa31f95fcf406' == 'd2dd05ae8508...fa31f95fcf406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...a31f95fcf406'} == {'d2dd05ae850...a31f95fcf406'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e1e69216e9f3...3337e4e836d45' == 'e1e69216e9f3...3337e4e836d45'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2dd05ae850...337e4e836d45'} == {'d2dd05ae850...337e4e836d45'}
L239 stored["draft"] == revisions[draft] → '991bad7727fd...c3ebecff41a5f' == '991bad7727fd...c3ebecff41a5f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '991bad7727fd...c3ebecff41a5f' == '991bad7727fd...c3ebecff41a5f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c7266c1726e0...5f866f6e7999b' == 'c7266c1726e0...5f866f6e7999b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c7266c1726e0...5f866f6e7999b' == 'c7266c1726e0...5f866f6e7999b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
