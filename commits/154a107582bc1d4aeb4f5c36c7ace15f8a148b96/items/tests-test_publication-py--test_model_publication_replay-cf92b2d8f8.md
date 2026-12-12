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
L240 stored["published"] == revisions[published] → '8d5b193045c5...3c6fa284682aa' == '8d5b193045c5...3c6fa284682aa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d5b193045c...c6fa284682aa'} == {'8d5b193045c...c6fa284682aa'}
L239 stored["draft"] == revisions[draft] → 'a348b1c9538b...eeaf925301a4f' == 'a348b1c9538b...eeaf925301a4f'
L240 stored["published"] == revisions[published] → '8d5b193045c5...3c6fa284682aa' == '8d5b193045c5...3c6fa284682aa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d5b193045c...c6fa284682aa'} == {'8d5b193045c...c6fa284682aa'}
L239 stored["draft"] == revisions[draft] → 'a348b1c9538b...eeaf925301a4f' == 'a348b1c9538b...eeaf925301a4f'
L240 stored["published"] == revisions[published] → '8d5b193045c5...3c6fa284682aa' == '8d5b193045c5...3c6fa284682aa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d5b193045c...c6fa284682aa'} == {'8d5b193045c...c6fa284682aa'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a348b1c9538b...eeaf925301a4f' == 'a348b1c9538b...eeaf925301a4f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d5b193045c...eaf925301a4f'} == {'8d5b193045c...eaf925301a4f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → 'f9a2e579b0e6...0e341912b4ef8' == 'f9a2e579b0e6...0e341912b4ef8'
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → 'f9a2e579b0e6...0e341912b4ef8' == 'f9a2e579b0e6...0e341912b4ef8'
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → '655b0b8f1a45...f8beeaacd67f6' == '655b0b8f1a45...f8beeaacd67f6'
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → '655b0b8f1a45...f8beeaacd67f6' == '655b0b8f1a45...f8beeaacd67f6'
L240 stored["published"] == revisions[published] → '6b354dcafda0...3ba45e2a3108a' == '6b354dcafda0...3ba45e2a3108a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b354dcafda...ba45e2a3108a'} == {'6b354dcafda...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '655b0b8f1a45...f8beeaacd67f6' == '655b0b8f1a45...f8beeaacd67f6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655b0b8f1a4...ba45e2a3108a'} == {'655b0b8f1a4...ba45e2a3108a'}
L239 stored["draft"] == revisions[draft] → 'fcf007d8ee4e...eb902a7a40e37' == 'fcf007d8ee4e...eb902a7a40e37'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fcf007d8ee4e...eb902a7a40e37' == 'fcf007d8ee4e...eb902a7a40e37'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '2aa2d7c08fa5...4d75289814f04' == '2aa2d7c08fa5...4d75289814f04'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '2aa2d7c08fa5...4d75289814f04' == '2aa2d7c08fa5...4d75289814f04'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
