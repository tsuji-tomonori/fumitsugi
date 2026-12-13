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
L240 stored["published"] == revisions[published] → 'a2b01aacc6cc...f5c3f9a659a10' == 'a2b01aacc6cc...f5c3f9a659a10'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a2b01aacc6c...5c3f9a659a10'} == {'a2b01aacc6c...5c3f9a659a10'}
L239 stored["draft"] == revisions[draft] → 'fa6a375a424f...5a792e86989d9' == 'fa6a375a424f...5a792e86989d9'
L240 stored["published"] == revisions[published] → 'a2b01aacc6cc...f5c3f9a659a10' == 'a2b01aacc6cc...f5c3f9a659a10'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a2b01aacc6c...5c3f9a659a10'} == {'a2b01aacc6c...5c3f9a659a10'}
L239 stored["draft"] == revisions[draft] → 'fa6a375a424f...5a792e86989d9' == 'fa6a375a424f...5a792e86989d9'
L240 stored["published"] == revisions[published] → 'a2b01aacc6cc...f5c3f9a659a10' == 'a2b01aacc6cc...f5c3f9a659a10'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a2b01aacc6c...5c3f9a659a10'} == {'a2b01aacc6c...5c3f9a659a10'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fa6a375a424f...5a792e86989d9' == 'fa6a375a424f...5a792e86989d9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a2b01aacc6c...a792e86989d9'} == {'a2b01aacc6c...a792e86989d9'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → '89601da6799b...949860c3d2a28' == '89601da6799b...949860c3d2a28'
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → '89601da6799b...949860c3d2a28' == '89601da6799b...949860c3d2a28'
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → 'd1f72100fcea...9ae5b95bc4818' == 'd1f72100fcea...9ae5b95bc4818'
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → 'd1f72100fcea...9ae5b95bc4818' == 'd1f72100fcea...9ae5b95bc4818'
L240 stored["published"] == revisions[published] → '99937f40f712...38eeb062d9c29' == '99937f40f712...38eeb062d9c29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...8eeb062d9c29'} == {'99937f40f71...8eeb062d9c29'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd1f72100fcea...9ae5b95bc4818' == 'd1f72100fcea...9ae5b95bc4818'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'99937f40f71...ae5b95bc4818'} == {'99937f40f71...ae5b95bc4818'}
L239 stored["draft"] == revisions[draft] → '75705858f04b...ae864917778da' == '75705858f04b...ae864917778da'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '75705858f04b...ae864917778da' == '75705858f04b...ae864917778da'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd9cfde181134...83f4fe8118a7c' == 'd9cfde181134...83f4fe8118a7c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd9cfde181134...83f4fe8118a7c' == 'd9cfde181134...83f4fe8118a7c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
