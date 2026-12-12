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
L240 stored["published"] == revisions[published] → 'ee124aaba0cc...40e8895ffb89c' == 'ee124aaba0cc...40e8895ffb89c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ee124aaba0c...0e8895ffb89c'} == {'ee124aaba0c...0e8895ffb89c'}
L239 stored["draft"] == revisions[draft] → 'e4682e74f9d8...da89a392fd5d1' == 'e4682e74f9d8...da89a392fd5d1'
L240 stored["published"] == revisions[published] → 'ee124aaba0cc...40e8895ffb89c' == 'ee124aaba0cc...40e8895ffb89c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ee124aaba0c...0e8895ffb89c'} == {'ee124aaba0c...0e8895ffb89c'}
L239 stored["draft"] == revisions[draft] → 'e4682e74f9d8...da89a392fd5d1' == 'e4682e74f9d8...da89a392fd5d1'
L240 stored["published"] == revisions[published] → 'ee124aaba0cc...40e8895ffb89c' == 'ee124aaba0cc...40e8895ffb89c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ee124aaba0c...0e8895ffb89c'} == {'ee124aaba0c...0e8895ffb89c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e4682e74f9d8...da89a392fd5d1' == 'e4682e74f9d8...da89a392fd5d1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4682e74f9d...0e8895ffb89c'} == {'e4682e74f9d...0e8895ffb89c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → '058a2198dd96...987b1ec0a478f' == '058a2198dd96...987b1ec0a478f'
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → '058a2198dd96...987b1ec0a478f' == '058a2198dd96...987b1ec0a478f'
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → 'a6bc620324e4...950cfd6a12876' == 'a6bc620324e4...950cfd6a12876'
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → 'a6bc620324e4...950cfd6a12876' == 'a6bc620324e4...950cfd6a12876'
L240 stored["published"] == revisions[published] → 'd3ff0f8e554a...5047c1236fb65' == 'd3ff0f8e554a...5047c1236fb65'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3ff0f8e554...047c1236fb65'} == {'d3ff0f8e554...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a6bc620324e4...950cfd6a12876' == 'a6bc620324e4...950cfd6a12876'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a6bc620324e...047c1236fb65'} == {'a6bc620324e...047c1236fb65'}
L239 stored["draft"] == revisions[draft] → '9ef4f5626c72...5728b7d82f967' == '9ef4f5626c72...5728b7d82f967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9ef4f5626c72...5728b7d82f967' == '9ef4f5626c72...5728b7d82f967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1aa9fd22306c...7a4e06efbbc26' == '1aa9fd22306c...7a4e06efbbc26'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1aa9fd22306c...7a4e06efbbc26' == '1aa9fd22306c...7a4e06efbbc26'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
