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
L240 stored["published"] == revisions[published] → '6d33806ac440...25cf4f4f41a99' == '6d33806ac440...25cf4f4f41a99'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d33806ac44...5cf4f4f41a99'} == {'6d33806ac44...5cf4f4f41a99'}
L239 stored["draft"] == revisions[draft] → '2d6957bd9da7...6ecda0696c3cb' == '2d6957bd9da7...6ecda0696c3cb'
L240 stored["published"] == revisions[published] → '6d33806ac440...25cf4f4f41a99' == '6d33806ac440...25cf4f4f41a99'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d33806ac44...5cf4f4f41a99'} == {'6d33806ac44...5cf4f4f41a99'}
L239 stored["draft"] == revisions[draft] → '2d6957bd9da7...6ecda0696c3cb' == '2d6957bd9da7...6ecda0696c3cb'
L240 stored["published"] == revisions[published] → '6d33806ac440...25cf4f4f41a99' == '6d33806ac440...25cf4f4f41a99'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d33806ac44...5cf4f4f41a99'} == {'6d33806ac44...5cf4f4f41a99'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2d6957bd9da7...6ecda0696c3cb' == '2d6957bd9da7...6ecda0696c3cb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2d6957bd9da...5cf4f4f41a99'} == {'2d6957bd9da...5cf4f4f41a99'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → '6fb3e59d3657...9b9da9838fc6c' == '6fb3e59d3657...9b9da9838fc6c'
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → '6fb3e59d3657...9b9da9838fc6c' == '6fb3e59d3657...9b9da9838fc6c'
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → '975c951c29b8...efbefbaac92e1' == '975c951c29b8...efbefbaac92e1'
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → '975c951c29b8...efbefbaac92e1' == '975c951c29b8...efbefbaac92e1'
L240 stored["published"] == revisions[published] → '8c33767dbcbf...5ab2f9931538f' == '8c33767dbcbf...5ab2f9931538f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...ab2f9931538f'} == {'8c33767dbcb...ab2f9931538f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '975c951c29b8...efbefbaac92e1' == '975c951c29b8...efbefbaac92e1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8c33767dbcb...fbefbaac92e1'} == {'8c33767dbcb...fbefbaac92e1'}
L239 stored["draft"] == revisions[draft] → 'ac589add380b...f56afa11e0982' == 'ac589add380b...f56afa11e0982'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ac589add380b...f56afa11e0982' == 'ac589add380b...f56afa11e0982'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e35affc52d6c...a4020356be537' == 'e35affc52d6c...a4020356be537'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e35affc52d6c...a4020356be537' == 'e35affc52d6c...a4020356be537'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
