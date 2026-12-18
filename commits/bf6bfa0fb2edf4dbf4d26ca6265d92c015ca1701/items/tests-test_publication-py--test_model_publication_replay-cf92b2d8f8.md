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
L247 stored["published"] == revisions[published] → '9970d056711f...72c2637b56893' == '9970d056711f...72c2637b56893'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9970d056711...2c2637b56893'} == {'9970d056711...2c2637b56893'}
L246 stored["draft"] == revisions[draft] → '142ecd55c664...dde2e08a6662c' == '142ecd55c664...dde2e08a6662c'
L247 stored["published"] == revisions[published] → '9970d056711f...72c2637b56893' == '9970d056711f...72c2637b56893'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9970d056711...2c2637b56893'} == {'9970d056711...2c2637b56893'}
L246 stored["draft"] == revisions[draft] → '142ecd55c664...dde2e08a6662c' == '142ecd55c664...dde2e08a6662c'
L247 stored["published"] == revisions[published] → '9970d056711f...72c2637b56893' == '9970d056711f...72c2637b56893'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9970d056711...2c2637b56893'} == {'9970d056711...2c2637b56893'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '142ecd55c664...dde2e08a6662c' == '142ecd55c664...dde2e08a6662c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'142ecd55c66...2c2637b56893'} == {'142ecd55c66...2c2637b56893'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → '6e610503f8e4...3a77c268df42c' == '6e610503f8e4...3a77c268df42c'
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → '6e610503f8e4...3a77c268df42c' == '6e610503f8e4...3a77c268df42c'
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → '0b7592bd75aa...1301375ee5d93' == '0b7592bd75aa...1301375ee5d93'
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → '0b7592bd75aa...1301375ee5d93' == '0b7592bd75aa...1301375ee5d93'
L247 stored["published"] == revisions[published] → '1f14cad009c9...29e1942b1a0c5' == '1f14cad009c9...29e1942b1a0c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f14cad009c...9e1942b1a0c5'} == {'1f14cad009c...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0b7592bd75aa...1301375ee5d93' == '0b7592bd75aa...1301375ee5d93'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b7592bd75a...9e1942b1a0c5'} == {'0b7592bd75a...9e1942b1a0c5'}
L246 stored["draft"] == revisions[draft] → 'a397a21507e3...6fcc279f170b2' == 'a397a21507e3...6fcc279f170b2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a397a21507e3...6fcc279f170b2' == 'a397a21507e3...6fcc279f170b2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '78022b949f0a...b405699db1366' == '78022b949f0a...b405699db1366'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '78022b949f0a...b405699db1366' == '78022b949f0a...b405699db1366'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
