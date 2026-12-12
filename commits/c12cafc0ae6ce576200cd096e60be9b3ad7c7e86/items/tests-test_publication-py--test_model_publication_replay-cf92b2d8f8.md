# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'f41d61d5bc98...1bd1db2199a7a' == 'f41d61d5bc98...1bd1db2199a7a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f41d61d5bc9...bd1db2199a7a'} == {'f41d61d5bc9...bd1db2199a7a'}
L204 stored["draft"] == revisions[draft] → '48318bbbf832...236f27ca84f1c' == '48318bbbf832...236f27ca84f1c'
L205 stored["published"] == revisions[published] → 'f41d61d5bc98...1bd1db2199a7a' == 'f41d61d5bc98...1bd1db2199a7a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f41d61d5bc9...bd1db2199a7a'} == {'f41d61d5bc9...bd1db2199a7a'}
L204 stored["draft"] == revisions[draft] → '48318bbbf832...236f27ca84f1c' == '48318bbbf832...236f27ca84f1c'
L205 stored["published"] == revisions[published] → 'f41d61d5bc98...1bd1db2199a7a' == 'f41d61d5bc98...1bd1db2199a7a'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f41d61d5bc9...bd1db2199a7a'} == {'f41d61d5bc9...bd1db2199a7a'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '48318bbbf832...236f27ca84f1c' == '48318bbbf832...236f27ca84f1c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'48318bbbf83...bd1db2199a7a'} == {'48318bbbf83...bd1db2199a7a'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → 'd70cc2aab00c...45a4434270af0' == 'd70cc2aab00c...45a4434270af0'
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → 'd70cc2aab00c...45a4434270af0' == 'd70cc2aab00c...45a4434270af0'
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → 'd5471580ac78...e2b2b112e73d0' == 'd5471580ac78...e2b2b112e73d0'
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → 'd5471580ac78...e2b2b112e73d0' == 'd5471580ac78...e2b2b112e73d0'
L205 stored["published"] == revisions[published] → '68faad55127f...65ed01a4ab894' == '68faad55127f...65ed01a4ab894'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...5ed01a4ab894'} == {'68faad55127...5ed01a4ab894'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'd5471580ac78...e2b2b112e73d0' == 'd5471580ac78...e2b2b112e73d0'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68faad55127...2b2b112e73d0'} == {'68faad55127...2b2b112e73d0'}
L204 stored["draft"] == revisions[draft] → '80a1fd8deb2e...91a8ad8396588' == '80a1fd8deb2e...91a8ad8396588'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '80a1fd8deb2e...91a8ad8396588' == '80a1fd8deb2e...91a8ad8396588'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'c0c934137542...ea8fba00a79c8' == 'c0c934137542...ea8fba00a79c8'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'c0c934137542...ea8fba00a79c8' == 'c0c934137542...ea8fba00a79c8'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
