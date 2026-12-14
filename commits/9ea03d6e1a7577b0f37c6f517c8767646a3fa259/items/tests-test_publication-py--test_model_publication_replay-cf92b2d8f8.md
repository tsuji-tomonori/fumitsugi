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
L247 stored["published"] == revisions[published] → 'bf23b3f1c679...a1b5fc781d229' == 'bf23b3f1c679...a1b5fc781d229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bf23b3f1c67...1b5fc781d229'} == {'bf23b3f1c67...1b5fc781d229'}
L246 stored["draft"] == revisions[draft] → 'ef4e999de837...f2aa7c26c1631' == 'ef4e999de837...f2aa7c26c1631'
L247 stored["published"] == revisions[published] → 'bf23b3f1c679...a1b5fc781d229' == 'bf23b3f1c679...a1b5fc781d229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bf23b3f1c67...1b5fc781d229'} == {'bf23b3f1c67...1b5fc781d229'}
L246 stored["draft"] == revisions[draft] → 'ef4e999de837...f2aa7c26c1631' == 'ef4e999de837...f2aa7c26c1631'
L247 stored["published"] == revisions[published] → 'bf23b3f1c679...a1b5fc781d229' == 'bf23b3f1c679...a1b5fc781d229'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bf23b3f1c67...1b5fc781d229'} == {'bf23b3f1c67...1b5fc781d229'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ef4e999de837...f2aa7c26c1631' == 'ef4e999de837...f2aa7c26c1631'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bf23b3f1c67...2aa7c26c1631'} == {'bf23b3f1c67...2aa7c26c1631'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → '6c6ad168dfcf...69e282eb12b81' == '6c6ad168dfcf...69e282eb12b81'
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → '6c6ad168dfcf...69e282eb12b81' == '6c6ad168dfcf...69e282eb12b81'
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → 'a4b39e755cbb...b1206a1022b98' == 'a4b39e755cbb...b1206a1022b98'
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → 'a4b39e755cbb...b1206a1022b98' == 'a4b39e755cbb...b1206a1022b98'
L247 stored["published"] == revisions[published] → 'd117af5030ff...1c637ca3efa87' == 'd117af5030ff...1c637ca3efa87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d117af5030f...c637ca3efa87'} == {'d117af5030f...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a4b39e755cbb...b1206a1022b98' == 'a4b39e755cbb...b1206a1022b98'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a4b39e755cb...c637ca3efa87'} == {'a4b39e755cb...c637ca3efa87'}
L246 stored["draft"] == revisions[draft] → '63d56d1e4301...b50d5f6269c59' == '63d56d1e4301...b50d5f6269c59'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '63d56d1e4301...b50d5f6269c59' == '63d56d1e4301...b50d5f6269c59'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '0891f0ce677e...1d855b5498d08' == '0891f0ce677e...1d855b5498d08'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '0891f0ce677e...1d855b5498d08' == '0891f0ce677e...1d855b5498d08'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
