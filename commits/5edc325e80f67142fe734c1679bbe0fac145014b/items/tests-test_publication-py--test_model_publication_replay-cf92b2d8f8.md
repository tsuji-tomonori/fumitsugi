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
L240 stored["published"] == revisions[published] → 'aa310f4e9c2a...6c1d8df19693d' == 'aa310f4e9c2a...6c1d8df19693d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa310f4e9c2...c1d8df19693d'} == {'aa310f4e9c2...c1d8df19693d'}
L239 stored["draft"] == revisions[draft] → '380266f7bac7...24f632767770b' == '380266f7bac7...24f632767770b'
L240 stored["published"] == revisions[published] → 'aa310f4e9c2a...6c1d8df19693d' == 'aa310f4e9c2a...6c1d8df19693d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa310f4e9c2...c1d8df19693d'} == {'aa310f4e9c2...c1d8df19693d'}
L239 stored["draft"] == revisions[draft] → '380266f7bac7...24f632767770b' == '380266f7bac7...24f632767770b'
L240 stored["published"] == revisions[published] → 'aa310f4e9c2a...6c1d8df19693d' == 'aa310f4e9c2a...6c1d8df19693d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa310f4e9c2...c1d8df19693d'} == {'aa310f4e9c2...c1d8df19693d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '380266f7bac7...24f632767770b' == '380266f7bac7...24f632767770b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'380266f7bac...c1d8df19693d'} == {'380266f7bac...c1d8df19693d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → '156aca7e5ad8...d30ce4b27c158' == '156aca7e5ad8...d30ce4b27c158'
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → '156aca7e5ad8...d30ce4b27c158' == '156aca7e5ad8...d30ce4b27c158'
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → 'b40f52043746...3085a5769284b' == 'b40f52043746...3085a5769284b'
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → 'b40f52043746...3085a5769284b' == 'b40f52043746...3085a5769284b'
L240 stored["published"] == revisions[published] → '9bfaf7ee2d1b...2c90b91be810b' == '9bfaf7ee2d1b...2c90b91be810b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...c90b91be810b'} == {'9bfaf7ee2d1...c90b91be810b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b40f52043746...3085a5769284b' == 'b40f52043746...3085a5769284b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9bfaf7ee2d1...085a5769284b'} == {'9bfaf7ee2d1...085a5769284b'}
L239 stored["draft"] == revisions[draft] → '370e4f65d9c1...5a0c791526f91' == '370e4f65d9c1...5a0c791526f91'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '370e4f65d9c1...5a0c791526f91' == '370e4f65d9c1...5a0c791526f91'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e16ed187b2a0...a8859061538de' == 'e16ed187b2a0...a8859061538de'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e16ed187b2a0...a8859061538de' == 'e16ed187b2a0...a8859061538de'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
