# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ca4c3c93bce9...5c8145405a596' == 'ca4c3c93bce9...5c8145405a596'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ca4c3c93bce...c8145405a596'} == {'ca4c3c93bce...c8145405a596'}
L204 stored["draft"] == revisions[draft] → '7433b7f2fe09...f8facc24a8ec3' == '7433b7f2fe09...f8facc24a8ec3'
L205 stored["published"] == revisions[published] → 'ca4c3c93bce9...5c8145405a596' == 'ca4c3c93bce9...5c8145405a596'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ca4c3c93bce...c8145405a596'} == {'ca4c3c93bce...c8145405a596'}
L204 stored["draft"] == revisions[draft] → '7433b7f2fe09...f8facc24a8ec3' == '7433b7f2fe09...f8facc24a8ec3'
L205 stored["published"] == revisions[published] → 'ca4c3c93bce9...5c8145405a596' == 'ca4c3c93bce9...5c8145405a596'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ca4c3c93bce...c8145405a596'} == {'ca4c3c93bce...c8145405a596'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '7433b7f2fe09...f8facc24a8ec3' == '7433b7f2fe09...f8facc24a8ec3'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7433b7f2fe0...c8145405a596'} == {'7433b7f2fe0...c8145405a596'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → '221f7fe5f4e9...a58b4f1727b18' == '221f7fe5f4e9...a58b4f1727b18'
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → '221f7fe5f4e9...a58b4f1727b18' == '221f7fe5f4e9...a58b4f1727b18'
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → '2e3c6179f97a...c5da655d625de' == '2e3c6179f97a...c5da655d625de'
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → '2e3c6179f97a...c5da655d625de' == '2e3c6179f97a...c5da655d625de'
L205 stored["published"] == revisions[published] → '1b421973b6ee...4912c1e51acef' == '1b421973b6ee...4912c1e51acef'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...912c1e51acef'} == {'1b421973b6e...912c1e51acef'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2e3c6179f97a...c5da655d625de' == '2e3c6179f97a...c5da655d625de'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b421973b6e...5da655d625de'} == {'1b421973b6e...5da655d625de'}
L204 stored["draft"] == revisions[draft] → '96bd39a9a3de...93d193a49837a' == '96bd39a9a3de...93d193a49837a'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '96bd39a9a3de...93d193a49837a' == '96bd39a9a3de...93d193a49837a'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'a4980d8e0146...e2c60b3c9a1d1' == 'a4980d8e0146...e2c60b3c9a1d1'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'a4980d8e0146...e2c60b3c9a1d1' == 'a4980d8e0146...e2c60b3c9a1d1'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
