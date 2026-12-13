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
L240 stored["published"] == revisions[published] → '16f5d6cf9634...0166f32badbe5' == '16f5d6cf9634...0166f32badbe5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16f5d6cf963...166f32badbe5'} == {'16f5d6cf963...166f32badbe5'}
L239 stored["draft"] == revisions[draft] → '7b58b8dd032a...c1cea40cac947' == '7b58b8dd032a...c1cea40cac947'
L240 stored["published"] == revisions[published] → '16f5d6cf9634...0166f32badbe5' == '16f5d6cf9634...0166f32badbe5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16f5d6cf963...166f32badbe5'} == {'16f5d6cf963...166f32badbe5'}
L239 stored["draft"] == revisions[draft] → '7b58b8dd032a...c1cea40cac947' == '7b58b8dd032a...c1cea40cac947'
L240 stored["published"] == revisions[published] → '16f5d6cf9634...0166f32badbe5' == '16f5d6cf9634...0166f32badbe5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16f5d6cf963...166f32badbe5'} == {'16f5d6cf963...166f32badbe5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7b58b8dd032a...c1cea40cac947' == '7b58b8dd032a...c1cea40cac947'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16f5d6cf963...1cea40cac947'} == {'16f5d6cf963...1cea40cac947'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → '3ef1bd42f2e1...f37428c8b5ef3' == '3ef1bd42f2e1...f37428c8b5ef3'
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → '3ef1bd42f2e1...f37428c8b5ef3' == '3ef1bd42f2e1...f37428c8b5ef3'
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → 'ea57995beadc...b1b87539c8b90' == 'ea57995beadc...b1b87539c8b90'
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → 'ea57995beadc...b1b87539c8b90' == 'ea57995beadc...b1b87539c8b90'
L240 stored["published"] == revisions[published] → '05df18936d4b...413ffaf71f461' == '05df18936d4b...413ffaf71f461'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...13ffaf71f461'} == {'05df18936d4...13ffaf71f461'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ea57995beadc...b1b87539c8b90' == 'ea57995beadc...b1b87539c8b90'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05df18936d4...1b87539c8b90'} == {'05df18936d4...1b87539c8b90'}
L239 stored["draft"] == revisions[draft] → '78155d1c882a...d821ffea74b89' == '78155d1c882a...d821ffea74b89'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '78155d1c882a...d821ffea74b89' == '78155d1c882a...d821ffea74b89'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '750e5e1a716d...270fd307befde' == '750e5e1a716d...270fd307befde'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '750e5e1a716d...270fd307befde' == '750e5e1a716d...270fd307befde'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
