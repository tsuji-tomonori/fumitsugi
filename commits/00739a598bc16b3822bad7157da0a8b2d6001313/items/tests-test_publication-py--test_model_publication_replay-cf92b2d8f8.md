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
L240 stored["published"] == revisions[published] → 'fed6c761c51c...412709c51f386' == 'fed6c761c51c...412709c51f386'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fed6c761c51...12709c51f386'} == {'fed6c761c51...12709c51f386'}
L239 stored["draft"] == revisions[draft] → '7b3293110d8f...41f8de39c1351' == '7b3293110d8f...41f8de39c1351'
L240 stored["published"] == revisions[published] → 'fed6c761c51c...412709c51f386' == 'fed6c761c51c...412709c51f386'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fed6c761c51...12709c51f386'} == {'fed6c761c51...12709c51f386'}
L239 stored["draft"] == revisions[draft] → '7b3293110d8f...41f8de39c1351' == '7b3293110d8f...41f8de39c1351'
L240 stored["published"] == revisions[published] → 'fed6c761c51c...412709c51f386' == 'fed6c761c51c...412709c51f386'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fed6c761c51...12709c51f386'} == {'fed6c761c51...12709c51f386'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7b3293110d8f...41f8de39c1351' == '7b3293110d8f...41f8de39c1351'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b3293110d8...12709c51f386'} == {'7b3293110d8...12709c51f386'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → 'ebbb9d692d2b...1dd154a71a8bd' == 'ebbb9d692d2b...1dd154a71a8bd'
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → 'ebbb9d692d2b...1dd154a71a8bd' == 'ebbb9d692d2b...1dd154a71a8bd'
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → 'c9976ffb36e7...523eb7215f406' == 'c9976ffb36e7...523eb7215f406'
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → 'c9976ffb36e7...523eb7215f406' == 'c9976ffb36e7...523eb7215f406'
L240 stored["published"] == revisions[published] → '655bfe52cf8f...1ef233d3cdf3b' == '655bfe52cf8f...1ef233d3cdf3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...ef233d3cdf3b'} == {'655bfe52cf8...ef233d3cdf3b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c9976ffb36e7...523eb7215f406' == 'c9976ffb36e7...523eb7215f406'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655bfe52cf8...23eb7215f406'} == {'655bfe52cf8...23eb7215f406'}
L239 stored["draft"] == revisions[draft] → 'e1adfb86d0d0...fdce2a0a29a75' == 'e1adfb86d0d0...fdce2a0a29a75'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e1adfb86d0d0...fdce2a0a29a75' == 'e1adfb86d0d0...fdce2a0a29a75'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd7ce85e645fd...252b5e1c79878' == 'd7ce85e645fd...252b5e1c79878'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd7ce85e645fd...252b5e1c79878' == 'd7ce85e645fd...252b5e1c79878'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
