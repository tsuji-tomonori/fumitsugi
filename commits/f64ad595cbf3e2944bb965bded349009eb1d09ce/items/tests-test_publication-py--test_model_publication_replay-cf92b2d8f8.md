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
L247 stored["published"] == revisions[published] → '183361f0d9e5...6ea32db1f6b24' == '183361f0d9e5...6ea32db1f6b24'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'183361f0d9e...ea32db1f6b24'} == {'183361f0d9e...ea32db1f6b24'}
L246 stored["draft"] == revisions[draft] → '898d2c113c60...9c0be5d3b758c' == '898d2c113c60...9c0be5d3b758c'
L247 stored["published"] == revisions[published] → '183361f0d9e5...6ea32db1f6b24' == '183361f0d9e5...6ea32db1f6b24'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'183361f0d9e...ea32db1f6b24'} == {'183361f0d9e...ea32db1f6b24'}
L246 stored["draft"] == revisions[draft] → '898d2c113c60...9c0be5d3b758c' == '898d2c113c60...9c0be5d3b758c'
L247 stored["published"] == revisions[published] → '183361f0d9e5...6ea32db1f6b24' == '183361f0d9e5...6ea32db1f6b24'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'183361f0d9e...ea32db1f6b24'} == {'183361f0d9e...ea32db1f6b24'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '898d2c113c60...9c0be5d3b758c' == '898d2c113c60...9c0be5d3b758c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'183361f0d9e...c0be5d3b758c'} == {'183361f0d9e...c0be5d3b758c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → 'e042954004f1...0f0c2c33c574b' == 'e042954004f1...0f0c2c33c574b'
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → 'e042954004f1...0f0c2c33c574b' == 'e042954004f1...0f0c2c33c574b'
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → '3082d90a21ea...2737609b10023' == '3082d90a21ea...2737609b10023'
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → '3082d90a21ea...2737609b10023' == '3082d90a21ea...2737609b10023'
L247 stored["published"] == revisions[published] → 'f6e46ffcf5cf...c184bdcbbf47c' == 'f6e46ffcf5cf...c184bdcbbf47c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f6e46ffcf5c...184bdcbbf47c'} == {'f6e46ffcf5c...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3082d90a21ea...2737609b10023' == '3082d90a21ea...2737609b10023'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3082d90a21e...184bdcbbf47c'} == {'3082d90a21e...184bdcbbf47c'}
L246 stored["draft"] == revisions[draft] → 'd3f68fb73f39...c532f06badaae' == 'd3f68fb73f39...c532f06badaae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd3f68fb73f39...c532f06badaae' == 'd3f68fb73f39...c532f06badaae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e67676a7f4bd...5d0ad13e07987' == 'e67676a7f4bd...5d0ad13e07987'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e67676a7f4bd...5d0ad13e07987' == 'e67676a7f4bd...5d0ad13e07987'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
