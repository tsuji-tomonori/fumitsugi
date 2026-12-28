# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '743d817cd1bd...f0ac1c88d7848' == '743d817cd1bd...f0ac1c88d7848'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'743d817cd1b...0ac1c88d7848'} == {'743d817cd1b...0ac1c88d7848'}
L246 stored["draft"] == revisions[draft] → '1ee88bb515ae...6322d700ce670' == '1ee88bb515ae...6322d700ce670'
L247 stored["published"] == revisions[published] → '743d817cd1bd...f0ac1c88d7848' == '743d817cd1bd...f0ac1c88d7848'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'743d817cd1b...0ac1c88d7848'} == {'743d817cd1b...0ac1c88d7848'}
L246 stored["draft"] == revisions[draft] → '1ee88bb515ae...6322d700ce670' == '1ee88bb515ae...6322d700ce670'
L247 stored["published"] == revisions[published] → '743d817cd1bd...f0ac1c88d7848' == '743d817cd1bd...f0ac1c88d7848'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'743d817cd1b...0ac1c88d7848'} == {'743d817cd1b...0ac1c88d7848'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1ee88bb515ae...6322d700ce670' == '1ee88bb515ae...6322d700ce670'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ee88bb515a...0ac1c88d7848'} == {'1ee88bb515a...0ac1c88d7848'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → '68d0204b4728...2f69c67cef05e' == '68d0204b4728...2f69c67cef05e'
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → '68d0204b4728...2f69c67cef05e' == '68d0204b4728...2f69c67cef05e'
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → 'aca839e392f8...d54b3fd69a470' == 'aca839e392f8...d54b3fd69a470'
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → 'aca839e392f8...d54b3fd69a470' == 'aca839e392f8...d54b3fd69a470'
L247 stored["published"] == revisions[published] → '5bf68a0b88ac...38e6b985035e3' == '5bf68a0b88ac...38e6b985035e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...8e6b985035e3'} == {'5bf68a0b88a...8e6b985035e3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'aca839e392f8...d54b3fd69a470' == 'aca839e392f8...d54b3fd69a470'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bf68a0b88a...54b3fd69a470'} == {'5bf68a0b88a...54b3fd69a470'}
L246 stored["draft"] == revisions[draft] → 'b8fc54a6f0a5...4782a9382adab' == 'b8fc54a6f0a5...4782a9382adab'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'b8fc54a6f0a5...4782a9382adab' == 'b8fc54a6f0a5...4782a9382adab'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '74dadad84ece...46d3a98d0445c' == '74dadad84ece...46d3a98d0445c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '74dadad84ece...46d3a98d0445c' == '74dadad84ece...46d3a98d0445c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
