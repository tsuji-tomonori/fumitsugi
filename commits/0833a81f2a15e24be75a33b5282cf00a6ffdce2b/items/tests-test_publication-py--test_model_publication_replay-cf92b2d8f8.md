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
L240 stored["published"] == revisions[published] → 'ce1ed6448a4d...e2cf20877a00c' == 'ce1ed6448a4d...e2cf20877a00c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce1ed6448a4...2cf20877a00c'} == {'ce1ed6448a4...2cf20877a00c'}
L239 stored["draft"] == revisions[draft] → '38f08ed3d12f...8b7627d1b00d9' == '38f08ed3d12f...8b7627d1b00d9'
L240 stored["published"] == revisions[published] → 'ce1ed6448a4d...e2cf20877a00c' == 'ce1ed6448a4d...e2cf20877a00c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce1ed6448a4...2cf20877a00c'} == {'ce1ed6448a4...2cf20877a00c'}
L239 stored["draft"] == revisions[draft] → '38f08ed3d12f...8b7627d1b00d9' == '38f08ed3d12f...8b7627d1b00d9'
L240 stored["published"] == revisions[published] → 'ce1ed6448a4d...e2cf20877a00c' == 'ce1ed6448a4d...e2cf20877a00c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce1ed6448a4...2cf20877a00c'} == {'ce1ed6448a4...2cf20877a00c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '38f08ed3d12f...8b7627d1b00d9' == '38f08ed3d12f...8b7627d1b00d9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'38f08ed3d12...2cf20877a00c'} == {'38f08ed3d12...2cf20877a00c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → '11eb169c336e...733e299b2492b' == '11eb169c336e...733e299b2492b'
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → '11eb169c336e...733e299b2492b' == '11eb169c336e...733e299b2492b'
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → '63f8454202e8...0f0f9c7e85108' == '63f8454202e8...0f0f9c7e85108'
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → '63f8454202e8...0f0f9c7e85108' == '63f8454202e8...0f0f9c7e85108'
L240 stored["published"] == revisions[published] → 'a45fbf9c8f69...51c0226428beb' == 'a45fbf9c8f69...51c0226428beb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a45fbf9c8f6...1c0226428beb'} == {'a45fbf9c8f6...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '63f8454202e8...0f0f9c7e85108' == '63f8454202e8...0f0f9c7e85108'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63f8454202e...1c0226428beb'} == {'63f8454202e...1c0226428beb'}
L239 stored["draft"] == revisions[draft] → '12d44b384c10...d9b38fc05c992' == '12d44b384c10...d9b38fc05c992'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '12d44b384c10...d9b38fc05c992' == '12d44b384c10...d9b38fc05c992'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e432522689f7...1be725fde5ebf' == 'e432522689f7...1be725fde5ebf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e432522689f7...1be725fde5ebf' == 'e432522689f7...1be725fde5ebf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
