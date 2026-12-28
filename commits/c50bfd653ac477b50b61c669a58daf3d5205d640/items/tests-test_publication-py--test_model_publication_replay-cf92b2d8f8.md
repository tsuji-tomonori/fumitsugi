# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5e8d0cd9be79...64ff45db85f40' == '5e8d0cd9be79...64ff45db85f40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e8d0cd9be7...4ff45db85f40'} == {'5e8d0cd9be7...4ff45db85f40'}
L246 stored["draft"] == revisions[draft] → 'c4e5d0266b21...5c9c736d19df6' == 'c4e5d0266b21...5c9c736d19df6'
L247 stored["published"] == revisions[published] → '5e8d0cd9be79...64ff45db85f40' == '5e8d0cd9be79...64ff45db85f40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e8d0cd9be7...4ff45db85f40'} == {'5e8d0cd9be7...4ff45db85f40'}
L246 stored["draft"] == revisions[draft] → 'c4e5d0266b21...5c9c736d19df6' == 'c4e5d0266b21...5c9c736d19df6'
L247 stored["published"] == revisions[published] → '5e8d0cd9be79...64ff45db85f40' == '5e8d0cd9be79...64ff45db85f40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e8d0cd9be7...4ff45db85f40'} == {'5e8d0cd9be7...4ff45db85f40'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c4e5d0266b21...5c9c736d19df6' == 'c4e5d0266b21...5c9c736d19df6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e8d0cd9be7...c9c736d19df6'} == {'5e8d0cd9be7...c9c736d19df6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → '1e30facd5d82...cba134298bf64' == '1e30facd5d82...cba134298bf64'
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → '1e30facd5d82...cba134298bf64' == '1e30facd5d82...cba134298bf64'
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → '5a4feb8b12be...5f1a060bd59cc' == '5a4feb8b12be...5f1a060bd59cc'
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → '5a4feb8b12be...5f1a060bd59cc' == '5a4feb8b12be...5f1a060bd59cc'
L247 stored["published"] == revisions[published] → 'af65aa5ee070...5cb5b93b3a557' == 'af65aa5ee070...5cb5b93b3a557'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af65aa5ee07...cb5b93b3a557'} == {'af65aa5ee07...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5a4feb8b12be...5f1a060bd59cc' == '5a4feb8b12be...5f1a060bd59cc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a4feb8b12b...cb5b93b3a557'} == {'5a4feb8b12b...cb5b93b3a557'}
L246 stored["draft"] == revisions[draft] → 'cf43c1675f30...43c49bff5054c' == 'cf43c1675f30...43c49bff5054c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cf43c1675f30...43c49bff5054c' == 'cf43c1675f30...43c49bff5054c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2155a50aa941...183c551b014eb' == '2155a50aa941...183c551b014eb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2155a50aa941...183c551b014eb' == '2155a50aa941...183c551b014eb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
