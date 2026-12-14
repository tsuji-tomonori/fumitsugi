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
L240 stored["published"] == revisions[published] → '78ef5b0dd220...2f7f4ffd0b8cd' == '78ef5b0dd220...2f7f4ffd0b8cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78ef5b0dd22...f7f4ffd0b8cd'} == {'78ef5b0dd22...f7f4ffd0b8cd'}
L239 stored["draft"] == revisions[draft] → '32d19e67cbee...0221ed7088ea4' == '32d19e67cbee...0221ed7088ea4'
L240 stored["published"] == revisions[published] → '78ef5b0dd220...2f7f4ffd0b8cd' == '78ef5b0dd220...2f7f4ffd0b8cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78ef5b0dd22...f7f4ffd0b8cd'} == {'78ef5b0dd22...f7f4ffd0b8cd'}
L239 stored["draft"] == revisions[draft] → '32d19e67cbee...0221ed7088ea4' == '32d19e67cbee...0221ed7088ea4'
L240 stored["published"] == revisions[published] → '78ef5b0dd220...2f7f4ffd0b8cd' == '78ef5b0dd220...2f7f4ffd0b8cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78ef5b0dd22...f7f4ffd0b8cd'} == {'78ef5b0dd22...f7f4ffd0b8cd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '32d19e67cbee...0221ed7088ea4' == '32d19e67cbee...0221ed7088ea4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32d19e67cbe...f7f4ffd0b8cd'} == {'32d19e67cbe...f7f4ffd0b8cd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → '6081a43fac70...b983e897535f8' == '6081a43fac70...b983e897535f8'
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → '6081a43fac70...b983e897535f8' == '6081a43fac70...b983e897535f8'
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → 'd51917cae4cf...3b8362ff97b5c' == 'd51917cae4cf...3b8362ff97b5c'
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → 'd51917cae4cf...3b8362ff97b5c' == 'd51917cae4cf...3b8362ff97b5c'
L240 stored["published"] == revisions[published] → '8251f3d8cd26...229e640f7a4cc' == '8251f3d8cd26...229e640f7a4cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...29e640f7a4cc'} == {'8251f3d8cd2...29e640f7a4cc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd51917cae4cf...3b8362ff97b5c' == 'd51917cae4cf...3b8362ff97b5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8251f3d8cd2...b8362ff97b5c'} == {'8251f3d8cd2...b8362ff97b5c'}
L239 stored["draft"] == revisions[draft] → '0322606ec524...ee3e253748a62' == '0322606ec524...ee3e253748a62'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0322606ec524...ee3e253748a62' == '0322606ec524...ee3e253748a62'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '74aba5889cc8...e35d072671f92' == '74aba5889cc8...e35d072671f92'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '74aba5889cc8...e35d072671f92' == '74aba5889cc8...e35d072671f92'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
