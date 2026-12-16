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
L247 stored["published"] == revisions[published] → '0b376eabc59f...26b37387edbe6' == '0b376eabc59f...26b37387edbe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b376eabc59...6b37387edbe6'} == {'0b376eabc59...6b37387edbe6'}
L246 stored["draft"] == revisions[draft] → 'ba025ef4272f...1b66e3bbde5a2' == 'ba025ef4272f...1b66e3bbde5a2'
L247 stored["published"] == revisions[published] → '0b376eabc59f...26b37387edbe6' == '0b376eabc59f...26b37387edbe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b376eabc59...6b37387edbe6'} == {'0b376eabc59...6b37387edbe6'}
L246 stored["draft"] == revisions[draft] → 'ba025ef4272f...1b66e3bbde5a2' == 'ba025ef4272f...1b66e3bbde5a2'
L247 stored["published"] == revisions[published] → '0b376eabc59f...26b37387edbe6' == '0b376eabc59f...26b37387edbe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b376eabc59...6b37387edbe6'} == {'0b376eabc59...6b37387edbe6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ba025ef4272f...1b66e3bbde5a2' == 'ba025ef4272f...1b66e3bbde5a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b376eabc59...b66e3bbde5a2'} == {'0b376eabc59...b66e3bbde5a2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → '5d4b2a5788cf...73211ec24d094' == '5d4b2a5788cf...73211ec24d094'
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → '5d4b2a5788cf...73211ec24d094' == '5d4b2a5788cf...73211ec24d094'
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → '50b0a90cd8a1...0b0ee92b58a0e' == '50b0a90cd8a1...0b0ee92b58a0e'
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → '50b0a90cd8a1...0b0ee92b58a0e' == '50b0a90cd8a1...0b0ee92b58a0e'
L247 stored["published"] == revisions[published] → 'e3260fd33e5a...1682d3de465e9' == 'e3260fd33e5a...1682d3de465e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3260fd33e5...682d3de465e9'} == {'e3260fd33e5...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '50b0a90cd8a1...0b0ee92b58a0e' == '50b0a90cd8a1...0b0ee92b58a0e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50b0a90cd8a...682d3de465e9'} == {'50b0a90cd8a...682d3de465e9'}
L246 stored["draft"] == revisions[draft] → '5bcbad1b3f33...6ca0248bef301' == '5bcbad1b3f33...6ca0248bef301'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5bcbad1b3f33...6ca0248bef301' == '5bcbad1b3f33...6ca0248bef301'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7a4e36abd7c7...5fb2d3ec2d100' == '7a4e36abd7c7...5fb2d3ec2d100'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7a4e36abd7c7...5fb2d3ec2d100' == '7a4e36abd7c7...5fb2d3ec2d100'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
