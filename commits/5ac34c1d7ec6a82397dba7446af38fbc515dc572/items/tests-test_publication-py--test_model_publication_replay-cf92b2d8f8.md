# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '1637cc4e6700...ce713f10094f5' == '1637cc4e6700...ce713f10094f5'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1637cc4e670...e713f10094f5'} == {'1637cc4e670...e713f10094f5'}
L201 stored["draft"] == revisions[draft] → '1cd8df6a9dcb...ab0ccfab76005' == '1cd8df6a9dcb...ab0ccfab76005'
L202 stored["published"] == revisions[published] → '1637cc4e6700...ce713f10094f5' == '1637cc4e6700...ce713f10094f5'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1637cc4e670...e713f10094f5'} == {'1637cc4e670...e713f10094f5'}
L201 stored["draft"] == revisions[draft] → '1cd8df6a9dcb...ab0ccfab76005' == '1cd8df6a9dcb...ab0ccfab76005'
L202 stored["published"] == revisions[published] → '1637cc4e6700...ce713f10094f5' == '1637cc4e6700...ce713f10094f5'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1637cc4e670...e713f10094f5'} == {'1637cc4e670...e713f10094f5'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '1cd8df6a9dcb...ab0ccfab76005' == '1cd8df6a9dcb...ab0ccfab76005'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1637cc4e670...b0ccfab76005'} == {'1637cc4e670...b0ccfab76005'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → '18443825b6f0...ba911bf71329f' == '18443825b6f0...ba911bf71329f'
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → '18443825b6f0...ba911bf71329f' == '18443825b6f0...ba911bf71329f'
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → 'e48b8a9040bc...ecbc3c80234cf' == 'e48b8a9040bc...ecbc3c80234cf'
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → 'e48b8a9040bc...ecbc3c80234cf' == 'e48b8a9040bc...ecbc3c80234cf'
L202 stored["published"] == revisions[published] → '094f3bd45693...d20ea1d34bf40' == '094f3bd45693...d20ea1d34bf40'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...20ea1d34bf40'} == {'094f3bd4569...20ea1d34bf40'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'e48b8a9040bc...ecbc3c80234cf' == 'e48b8a9040bc...ecbc3c80234cf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'094f3bd4569...cbc3c80234cf'} == {'094f3bd4569...cbc3c80234cf'}
L201 stored["draft"] == revisions[draft] → '6e5255fa5fb2...7b09f75014215' == '6e5255fa5fb2...7b09f75014215'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '6e5255fa5fb2...7b09f75014215' == '6e5255fa5fb2...7b09f75014215'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'a0e28138d37f...66fe6df53a275' == 'a0e28138d37f...66fe6df53a275'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'a0e28138d37f...66fe6df53a275' == 'a0e28138d37f...66fe6df53a275'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
