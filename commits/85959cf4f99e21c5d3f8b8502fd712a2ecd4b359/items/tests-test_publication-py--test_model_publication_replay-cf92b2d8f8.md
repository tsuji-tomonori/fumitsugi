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
L247 stored["published"] == revisions[published] → 'b255ab4bfa83...7fb73739207e7' == 'b255ab4bfa83...7fb73739207e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b255ab4bfa8...fb73739207e7'} == {'b255ab4bfa8...fb73739207e7'}
L246 stored["draft"] == revisions[draft] → '05cb39500ffc...0802f992ab3a6' == '05cb39500ffc...0802f992ab3a6'
L247 stored["published"] == revisions[published] → 'b255ab4bfa83...7fb73739207e7' == 'b255ab4bfa83...7fb73739207e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b255ab4bfa8...fb73739207e7'} == {'b255ab4bfa8...fb73739207e7'}
L246 stored["draft"] == revisions[draft] → '05cb39500ffc...0802f992ab3a6' == '05cb39500ffc...0802f992ab3a6'
L247 stored["published"] == revisions[published] → 'b255ab4bfa83...7fb73739207e7' == 'b255ab4bfa83...7fb73739207e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b255ab4bfa8...fb73739207e7'} == {'b255ab4bfa8...fb73739207e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '05cb39500ffc...0802f992ab3a6' == '05cb39500ffc...0802f992ab3a6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05cb39500ff...fb73739207e7'} == {'05cb39500ff...fb73739207e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → '4a06f28e1b9a...45d33f994227b' == '4a06f28e1b9a...45d33f994227b'
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → '4a06f28e1b9a...45d33f994227b' == '4a06f28e1b9a...45d33f994227b'
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → 'bdfb358caa5a...f7b0919180ac9' == 'bdfb358caa5a...f7b0919180ac9'
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → 'bdfb358caa5a...f7b0919180ac9' == 'bdfb358caa5a...f7b0919180ac9'
L247 stored["published"] == revisions[published] → '6c0d41f49ce7...a69492243cc96' == '6c0d41f49ce7...a69492243cc96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...69492243cc96'} == {'6c0d41f49ce...69492243cc96'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bdfb358caa5a...f7b0919180ac9' == 'bdfb358caa5a...f7b0919180ac9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c0d41f49ce...7b0919180ac9'} == {'6c0d41f49ce...7b0919180ac9'}
L246 stored["draft"] == revisions[draft] → 'c41909de3657...a7020a60a4b2d' == 'c41909de3657...a7020a60a4b2d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c41909de3657...a7020a60a4b2d' == 'c41909de3657...a7020a60a4b2d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f73b77184628...c34f5d5c6c1b2' == 'f73b77184628...c34f5d5c6c1b2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f73b77184628...c34f5d5c6c1b2' == 'f73b77184628...c34f5d5c6c1b2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
