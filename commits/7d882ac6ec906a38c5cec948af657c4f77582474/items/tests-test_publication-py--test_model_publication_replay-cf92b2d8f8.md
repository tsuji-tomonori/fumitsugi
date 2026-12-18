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
L247 stored["published"] == revisions[published] → '74afc52af262...a9ee56dbf32fe' == '74afc52af262...a9ee56dbf32fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'74afc52af26...9ee56dbf32fe'} == {'74afc52af26...9ee56dbf32fe'}
L246 stored["draft"] == revisions[draft] → 'c3d84c1bac86...21bdcccd39861' == 'c3d84c1bac86...21bdcccd39861'
L247 stored["published"] == revisions[published] → '74afc52af262...a9ee56dbf32fe' == '74afc52af262...a9ee56dbf32fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'74afc52af26...9ee56dbf32fe'} == {'74afc52af26...9ee56dbf32fe'}
L246 stored["draft"] == revisions[draft] → 'c3d84c1bac86...21bdcccd39861' == 'c3d84c1bac86...21bdcccd39861'
L247 stored["published"] == revisions[published] → '74afc52af262...a9ee56dbf32fe' == '74afc52af262...a9ee56dbf32fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'74afc52af26...9ee56dbf32fe'} == {'74afc52af26...9ee56dbf32fe'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c3d84c1bac86...21bdcccd39861' == 'c3d84c1bac86...21bdcccd39861'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'74afc52af26...1bdcccd39861'} == {'74afc52af26...1bdcccd39861'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → '02fc7e0bd77e...4bda858efb6c8' == '02fc7e0bd77e...4bda858efb6c8'
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → '02fc7e0bd77e...4bda858efb6c8' == '02fc7e0bd77e...4bda858efb6c8'
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → '9793ea799fb3...2f5f93c411f6d' == '9793ea799fb3...2f5f93c411f6d'
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → '9793ea799fb3...2f5f93c411f6d' == '9793ea799fb3...2f5f93c411f6d'
L247 stored["published"] == revisions[published] → 'ec7b41535951...7d96bfa1368f4' == 'ec7b41535951...7d96bfa1368f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec7b4153595...d96bfa1368f4'} == {'ec7b4153595...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9793ea799fb3...2f5f93c411f6d' == '9793ea799fb3...2f5f93c411f6d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9793ea799fb...d96bfa1368f4'} == {'9793ea799fb...d96bfa1368f4'}
L246 stored["draft"] == revisions[draft] → 'f989f57eb64a...fe71961349fb1' == 'f989f57eb64a...fe71961349fb1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f989f57eb64a...fe71961349fb1' == 'f989f57eb64a...fe71961349fb1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '03aa2750a8d0...47fb14ea510fb' == '03aa2750a8d0...47fb14ea510fb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '03aa2750a8d0...47fb14ea510fb' == '03aa2750a8d0...47fb14ea510fb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
