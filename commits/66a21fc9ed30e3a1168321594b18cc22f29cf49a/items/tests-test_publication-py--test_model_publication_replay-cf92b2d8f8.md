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
L240 stored["published"] == revisions[published] → '5b87e6fb4b2e...3f8c6f0fd1f3a' == '5b87e6fb4b2e...3f8c6f0fd1f3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b87e6fb4b2...f8c6f0fd1f3a'} == {'5b87e6fb4b2...f8c6f0fd1f3a'}
L239 stored["draft"] == revisions[draft] → '4974a20f9b47...be4da8b33bdce' == '4974a20f9b47...be4da8b33bdce'
L240 stored["published"] == revisions[published] → '5b87e6fb4b2e...3f8c6f0fd1f3a' == '5b87e6fb4b2e...3f8c6f0fd1f3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b87e6fb4b2...f8c6f0fd1f3a'} == {'5b87e6fb4b2...f8c6f0fd1f3a'}
L239 stored["draft"] == revisions[draft] → '4974a20f9b47...be4da8b33bdce' == '4974a20f9b47...be4da8b33bdce'
L240 stored["published"] == revisions[published] → '5b87e6fb4b2e...3f8c6f0fd1f3a' == '5b87e6fb4b2e...3f8c6f0fd1f3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5b87e6fb4b2...f8c6f0fd1f3a'} == {'5b87e6fb4b2...f8c6f0fd1f3a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4974a20f9b47...be4da8b33bdce' == '4974a20f9b47...be4da8b33bdce'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4974a20f9b4...f8c6f0fd1f3a'} == {'4974a20f9b4...f8c6f0fd1f3a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → '86108df46f63...fe2886e9a6fd2' == '86108df46f63...fe2886e9a6fd2'
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → '86108df46f63...fe2886e9a6fd2' == '86108df46f63...fe2886e9a6fd2'
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → '459c0917bf1c...0a10bfe0ef432' == '459c0917bf1c...0a10bfe0ef432'
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → '459c0917bf1c...0a10bfe0ef432' == '459c0917bf1c...0a10bfe0ef432'
L240 stored["published"] == revisions[published] → '333f1571ec00...92e6258e16769' == '333f1571ec00...92e6258e16769'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...2e6258e16769'} == {'333f1571ec0...2e6258e16769'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '459c0917bf1c...0a10bfe0ef432' == '459c0917bf1c...0a10bfe0ef432'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'333f1571ec0...a10bfe0ef432'} == {'333f1571ec0...a10bfe0ef432'}
L239 stored["draft"] == revisions[draft] → 'c6da10d5a357...7495281a216c3' == 'c6da10d5a357...7495281a216c3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c6da10d5a357...7495281a216c3' == 'c6da10d5a357...7495281a216c3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '89634eb179f2...7389d3f8b38d4' == '89634eb179f2...7389d3f8b38d4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '89634eb179f2...7389d3f8b38d4' == '89634eb179f2...7389d3f8b38d4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
