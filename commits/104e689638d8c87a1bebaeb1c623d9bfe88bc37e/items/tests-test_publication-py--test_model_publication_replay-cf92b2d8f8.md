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
L240 stored["published"] == revisions[published] → '316c43f26716...04967e6da0f38' == '316c43f26716...04967e6da0f38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'316c43f2671...4967e6da0f38'} == {'316c43f2671...4967e6da0f38'}
L239 stored["draft"] == revisions[draft] → '7bfb41b88ee2...0d97e048ab43b' == '7bfb41b88ee2...0d97e048ab43b'
L240 stored["published"] == revisions[published] → '316c43f26716...04967e6da0f38' == '316c43f26716...04967e6da0f38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'316c43f2671...4967e6da0f38'} == {'316c43f2671...4967e6da0f38'}
L239 stored["draft"] == revisions[draft] → '7bfb41b88ee2...0d97e048ab43b' == '7bfb41b88ee2...0d97e048ab43b'
L240 stored["published"] == revisions[published] → '316c43f26716...04967e6da0f38' == '316c43f26716...04967e6da0f38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'316c43f2671...4967e6da0f38'} == {'316c43f2671...4967e6da0f38'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7bfb41b88ee2...0d97e048ab43b' == '7bfb41b88ee2...0d97e048ab43b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'316c43f2671...d97e048ab43b'} == {'316c43f2671...d97e048ab43b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → '14e243d015ae...4f4b3219d5537' == '14e243d015ae...4f4b3219d5537'
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → '14e243d015ae...4f4b3219d5537' == '14e243d015ae...4f4b3219d5537'
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → 'b1e61048bfe0...3a537548ec6bd' == 'b1e61048bfe0...3a537548ec6bd'
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → 'b1e61048bfe0...3a537548ec6bd' == 'b1e61048bfe0...3a537548ec6bd'
L240 stored["published"] == revisions[published] → '761edd689a79...376dd66f1c070' == '761edd689a79...376dd66f1c070'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...76dd66f1c070'} == {'761edd689a7...76dd66f1c070'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b1e61048bfe0...3a537548ec6bd' == 'b1e61048bfe0...3a537548ec6bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'761edd689a7...a537548ec6bd'} == {'761edd689a7...a537548ec6bd'}
L239 stored["draft"] == revisions[draft] → 'b74e834615e6...f9e4b77d6c1ed' == 'b74e834615e6...f9e4b77d6c1ed'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b74e834615e6...f9e4b77d6c1ed' == 'b74e834615e6...f9e4b77d6c1ed'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fce20f2b88bd...0b7bd4005da21' == 'fce20f2b88bd...0b7bd4005da21'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fce20f2b88bd...0b7bd4005da21' == 'fce20f2b88bd...0b7bd4005da21'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
