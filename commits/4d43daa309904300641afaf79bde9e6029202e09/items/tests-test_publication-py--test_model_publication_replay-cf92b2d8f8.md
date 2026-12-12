# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2c0e64bfe184...bef1d53a68c55' == '2c0e64bfe184...bef1d53a68c55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c0e64bfe18...ef1d53a68c55'} == {'2c0e64bfe18...ef1d53a68c55'}
L204 stored["draft"] == revisions[draft] → 'ba01cddc25bd...8b8f875d566b1' == 'ba01cddc25bd...8b8f875d566b1'
L205 stored["published"] == revisions[published] → '2c0e64bfe184...bef1d53a68c55' == '2c0e64bfe184...bef1d53a68c55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c0e64bfe18...ef1d53a68c55'} == {'2c0e64bfe18...ef1d53a68c55'}
L204 stored["draft"] == revisions[draft] → 'ba01cddc25bd...8b8f875d566b1' == 'ba01cddc25bd...8b8f875d566b1'
L205 stored["published"] == revisions[published] → '2c0e64bfe184...bef1d53a68c55' == '2c0e64bfe184...bef1d53a68c55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c0e64bfe18...ef1d53a68c55'} == {'2c0e64bfe18...ef1d53a68c55'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ba01cddc25bd...8b8f875d566b1' == 'ba01cddc25bd...8b8f875d566b1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c0e64bfe18...b8f875d566b1'} == {'2c0e64bfe18...b8f875d566b1'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → 'af959a024285...e3d4f6876fd03' == 'af959a024285...e3d4f6876fd03'
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → 'af959a024285...e3d4f6876fd03' == 'af959a024285...e3d4f6876fd03'
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → '300e1a1fd1a1...15a5490db6ad5' == '300e1a1fd1a1...15a5490db6ad5'
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → '300e1a1fd1a1...15a5490db6ad5' == '300e1a1fd1a1...15a5490db6ad5'
L205 stored["published"] == revisions[published] → '659469405474...876ea417f5d55' == '659469405474...876ea417f5d55'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65946940547...76ea417f5d55'} == {'65946940547...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '300e1a1fd1a1...15a5490db6ad5' == '300e1a1fd1a1...15a5490db6ad5'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'300e1a1fd1a...76ea417f5d55'} == {'300e1a1fd1a...76ea417f5d55'}
L204 stored["draft"] == revisions[draft] → 'fdceb92a5aa5...dd9dea886d979' == 'fdceb92a5aa5...dd9dea886d979'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'fdceb92a5aa5...dd9dea886d979' == 'fdceb92a5aa5...dd9dea886d979'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'b9937df78992...43e83523ecf6a' == 'b9937df78992...43e83523ecf6a'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'b9937df78992...43e83523ecf6a' == 'b9937df78992...43e83523ecf6a'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
