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
L247 stored["published"] == revisions[published] → '058965e67e02...cfe44fdbcebde' == '058965e67e02...cfe44fdbcebde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'058965e67e0...fe44fdbcebde'} == {'058965e67e0...fe44fdbcebde'}
L246 stored["draft"] == revisions[draft] → '6dd461b8ba29...2b8afcf3f5b27' == '6dd461b8ba29...2b8afcf3f5b27'
L247 stored["published"] == revisions[published] → '058965e67e02...cfe44fdbcebde' == '058965e67e02...cfe44fdbcebde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'058965e67e0...fe44fdbcebde'} == {'058965e67e0...fe44fdbcebde'}
L246 stored["draft"] == revisions[draft] → '6dd461b8ba29...2b8afcf3f5b27' == '6dd461b8ba29...2b8afcf3f5b27'
L247 stored["published"] == revisions[published] → '058965e67e02...cfe44fdbcebde' == '058965e67e02...cfe44fdbcebde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'058965e67e0...fe44fdbcebde'} == {'058965e67e0...fe44fdbcebde'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6dd461b8ba29...2b8afcf3f5b27' == '6dd461b8ba29...2b8afcf3f5b27'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'058965e67e0...b8afcf3f5b27'} == {'058965e67e0...b8afcf3f5b27'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → '16f6ee8ae53f...6faff8e372104' == '16f6ee8ae53f...6faff8e372104'
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → '16f6ee8ae53f...6faff8e372104' == '16f6ee8ae53f...6faff8e372104'
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → 'b014feaabf35...1ef309b53587d' == 'b014feaabf35...1ef309b53587d'
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → 'b014feaabf35...1ef309b53587d' == 'b014feaabf35...1ef309b53587d'
L247 stored["published"] == revisions[published] → 'f8f2360d39ea...c05ef5444a511' == 'f8f2360d39ea...c05ef5444a511'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8f2360d39e...05ef5444a511'} == {'f8f2360d39e...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b014feaabf35...1ef309b53587d' == 'b014feaabf35...1ef309b53587d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b014feaabf3...05ef5444a511'} == {'b014feaabf3...05ef5444a511'}
L246 stored["draft"] == revisions[draft] → '37ff5c3613d9...22186c47c81d8' == '37ff5c3613d9...22186c47c81d8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '37ff5c3613d9...22186c47c81d8' == '37ff5c3613d9...22186c47c81d8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f121ff486707...0ecab33eee2d0' == 'f121ff486707...0ecab33eee2d0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f121ff486707...0ecab33eee2d0' == 'f121ff486707...0ecab33eee2d0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
