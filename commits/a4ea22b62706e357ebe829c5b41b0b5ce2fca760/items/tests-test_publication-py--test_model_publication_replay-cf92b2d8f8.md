# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '69b6d2776072...73429692fd682' == '69b6d2776072...73429692fd682'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'69b6d277607...3429692fd682'} == {'69b6d277607...3429692fd682'}
L201 stored["draft"] == revisions[draft] → '5a122a7a268f...95c4c29506971' == '5a122a7a268f...95c4c29506971'
L202 stored["published"] == revisions[published] → '69b6d2776072...73429692fd682' == '69b6d2776072...73429692fd682'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'69b6d277607...3429692fd682'} == {'69b6d277607...3429692fd682'}
L201 stored["draft"] == revisions[draft] → '5a122a7a268f...95c4c29506971' == '5a122a7a268f...95c4c29506971'
L202 stored["published"] == revisions[published] → '69b6d2776072...73429692fd682' == '69b6d2776072...73429692fd682'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'69b6d277607...3429692fd682'} == {'69b6d277607...3429692fd682'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5a122a7a268f...95c4c29506971' == '5a122a7a268f...95c4c29506971'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a122a7a268...3429692fd682'} == {'5a122a7a268...3429692fd682'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → 'c0f14e3a523d...0a0165432ea6f' == 'c0f14e3a523d...0a0165432ea6f'
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → 'c0f14e3a523d...0a0165432ea6f' == 'c0f14e3a523d...0a0165432ea6f'
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → '221d3de4d2bd...616df1cca8ac1' == '221d3de4d2bd...616df1cca8ac1'
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → '221d3de4d2bd...616df1cca8ac1' == '221d3de4d2bd...616df1cca8ac1'
L202 stored["published"] == revisions[published] → '612c5717d070...bc1a95dccdbd9' == '612c5717d070...bc1a95dccdbd9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'612c5717d07...c1a95dccdbd9'} == {'612c5717d07...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '221d3de4d2bd...616df1cca8ac1' == '221d3de4d2bd...616df1cca8ac1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'221d3de4d2b...c1a95dccdbd9'} == {'221d3de4d2b...c1a95dccdbd9'}
L201 stored["draft"] == revisions[draft] → '06065351e568...19eb050ae34e6' == '06065351e568...19eb050ae34e6'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '06065351e568...19eb050ae34e6' == '06065351e568...19eb050ae34e6'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'b4c9e27ca849...5aa73b7de476b' == 'b4c9e27ca849...5aa73b7de476b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'b4c9e27ca849...5aa73b7de476b' == 'b4c9e27ca849...5aa73b7de476b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
