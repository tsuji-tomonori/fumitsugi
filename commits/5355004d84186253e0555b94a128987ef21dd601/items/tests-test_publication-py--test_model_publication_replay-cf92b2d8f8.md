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
L247 stored["published"] == revisions[published] → 'b0f47145b0a7...be104af31e86d' == 'b0f47145b0a7...be104af31e86d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b0f47145b0a...e104af31e86d'} == {'b0f47145b0a...e104af31e86d'}
L246 stored["draft"] == revisions[draft] → 'a290da896d7d...9963922fa12cb' == 'a290da896d7d...9963922fa12cb'
L247 stored["published"] == revisions[published] → 'b0f47145b0a7...be104af31e86d' == 'b0f47145b0a7...be104af31e86d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b0f47145b0a...e104af31e86d'} == {'b0f47145b0a...e104af31e86d'}
L246 stored["draft"] == revisions[draft] → 'a290da896d7d...9963922fa12cb' == 'a290da896d7d...9963922fa12cb'
L247 stored["published"] == revisions[published] → 'b0f47145b0a7...be104af31e86d' == 'b0f47145b0a7...be104af31e86d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b0f47145b0a...e104af31e86d'} == {'b0f47145b0a...e104af31e86d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a290da896d7d...9963922fa12cb' == 'a290da896d7d...9963922fa12cb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a290da896d7...e104af31e86d'} == {'a290da896d7...e104af31e86d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → 'afe88fff00b5...fa3ca1c74c93b' == 'afe88fff00b5...fa3ca1c74c93b'
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → 'afe88fff00b5...fa3ca1c74c93b' == 'afe88fff00b5...fa3ca1c74c93b'
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → 'cc1b0841ea28...ea332979b51ea' == 'cc1b0841ea28...ea332979b51ea'
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → 'cc1b0841ea28...ea332979b51ea' == 'cc1b0841ea28...ea332979b51ea'
L247 stored["published"] == revisions[published] → '7e398559927f...ece603d37ac45' == '7e398559927f...ece603d37ac45'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...ce603d37ac45'} == {'7e398559927...ce603d37ac45'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cc1b0841ea28...ea332979b51ea' == 'cc1b0841ea28...ea332979b51ea'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e398559927...a332979b51ea'} == {'7e398559927...a332979b51ea'}
L246 stored["draft"] == revisions[draft] → '15ae1ae476e1...0d2b11add5c72' == '15ae1ae476e1...0d2b11add5c72'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '15ae1ae476e1...0d2b11add5c72' == '15ae1ae476e1...0d2b11add5c72'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cb2030e19348...20bc917103da1' == 'cb2030e19348...20bc917103da1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cb2030e19348...20bc917103da1' == 'cb2030e19348...20bc917103da1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
