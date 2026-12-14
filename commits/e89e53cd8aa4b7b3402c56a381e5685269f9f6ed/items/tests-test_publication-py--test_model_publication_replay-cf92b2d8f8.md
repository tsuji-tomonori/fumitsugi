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
L240 stored["published"] == revisions[published] → '3484d05e82d0...04876489958d2' == '3484d05e82d0...04876489958d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3484d05e82d...4876489958d2'} == {'3484d05e82d...4876489958d2'}
L239 stored["draft"] == revisions[draft] → '518494d7dc6b...ce7cc41526bfa' == '518494d7dc6b...ce7cc41526bfa'
L240 stored["published"] == revisions[published] → '3484d05e82d0...04876489958d2' == '3484d05e82d0...04876489958d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3484d05e82d...4876489958d2'} == {'3484d05e82d...4876489958d2'}
L239 stored["draft"] == revisions[draft] → '518494d7dc6b...ce7cc41526bfa' == '518494d7dc6b...ce7cc41526bfa'
L240 stored["published"] == revisions[published] → '3484d05e82d0...04876489958d2' == '3484d05e82d0...04876489958d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3484d05e82d...4876489958d2'} == {'3484d05e82d...4876489958d2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '518494d7dc6b...ce7cc41526bfa' == '518494d7dc6b...ce7cc41526bfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3484d05e82d...e7cc41526bfa'} == {'3484d05e82d...e7cc41526bfa'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → 'c94601f25ec4...385878e851219' == 'c94601f25ec4...385878e851219'
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → 'c94601f25ec4...385878e851219' == 'c94601f25ec4...385878e851219'
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → 'fc29a9e06095...d39b8f6fa9f13' == 'fc29a9e06095...d39b8f6fa9f13'
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → 'fc29a9e06095...d39b8f6fa9f13' == 'fc29a9e06095...d39b8f6fa9f13'
L240 stored["published"] == revisions[published] → '8e7d0ea1b896...f6718fe8d86a4' == '8e7d0ea1b896...f6718fe8d86a4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...6718fe8d86a4'} == {'8e7d0ea1b89...6718fe8d86a4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fc29a9e06095...d39b8f6fa9f13' == 'fc29a9e06095...d39b8f6fa9f13'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8e7d0ea1b89...39b8f6fa9f13'} == {'8e7d0ea1b89...39b8f6fa9f13'}
L239 stored["draft"] == revisions[draft] → '0e423bd4b8be...451f835d4d876' == '0e423bd4b8be...451f835d4d876'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0e423bd4b8be...451f835d4d876' == '0e423bd4b8be...451f835d4d876'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bfff84aebb1e...5aa1957b71fd3' == 'bfff84aebb1e...5aa1957b71fd3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bfff84aebb1e...5aa1957b71fd3' == 'bfff84aebb1e...5aa1957b71fd3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
