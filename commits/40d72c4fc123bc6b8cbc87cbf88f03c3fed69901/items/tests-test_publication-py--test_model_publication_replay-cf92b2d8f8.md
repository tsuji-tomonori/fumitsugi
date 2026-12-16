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
L247 stored["published"] == revisions[published] → '68dacbd0b906...7454f18663e31' == '68dacbd0b906...7454f18663e31'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68dacbd0b90...454f18663e31'} == {'68dacbd0b90...454f18663e31'}
L246 stored["draft"] == revisions[draft] → '7c03055e5659...0ba227d4f99e7' == '7c03055e5659...0ba227d4f99e7'
L247 stored["published"] == revisions[published] → '68dacbd0b906...7454f18663e31' == '68dacbd0b906...7454f18663e31'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68dacbd0b90...454f18663e31'} == {'68dacbd0b90...454f18663e31'}
L246 stored["draft"] == revisions[draft] → '7c03055e5659...0ba227d4f99e7' == '7c03055e5659...0ba227d4f99e7'
L247 stored["published"] == revisions[published] → '68dacbd0b906...7454f18663e31' == '68dacbd0b906...7454f18663e31'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68dacbd0b90...454f18663e31'} == {'68dacbd0b90...454f18663e31'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7c03055e5659...0ba227d4f99e7' == '7c03055e5659...0ba227d4f99e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68dacbd0b90...ba227d4f99e7'} == {'68dacbd0b90...ba227d4f99e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → '0edb40c29de4...6d70c7190ea36' == '0edb40c29de4...6d70c7190ea36'
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → '0edb40c29de4...6d70c7190ea36' == '0edb40c29de4...6d70c7190ea36'
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → 'b8cb2ff58124...db1ddf5e4d2f9' == 'b8cb2ff58124...db1ddf5e4d2f9'
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → 'b8cb2ff58124...db1ddf5e4d2f9' == 'b8cb2ff58124...db1ddf5e4d2f9'
L247 stored["published"] == revisions[published] → '6696f0d928c0...db542187101ad' == '6696f0d928c0...db542187101ad'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b542187101ad'} == {'6696f0d928c...b542187101ad'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b8cb2ff58124...db1ddf5e4d2f9' == 'b8cb2ff58124...db1ddf5e4d2f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6696f0d928c...b1ddf5e4d2f9'} == {'6696f0d928c...b1ddf5e4d2f9'}
L246 stored["draft"] == revisions[draft] → '810407a0070a...2015d6a4fdd00' == '810407a0070a...2015d6a4fdd00'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '810407a0070a...2015d6a4fdd00' == '810407a0070a...2015d6a4fdd00'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '636fc950c9e4...5b63615189ac6' == '636fc950c9e4...5b63615189ac6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '636fc950c9e4...5b63615189ac6' == '636fc950c9e4...5b63615189ac6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
