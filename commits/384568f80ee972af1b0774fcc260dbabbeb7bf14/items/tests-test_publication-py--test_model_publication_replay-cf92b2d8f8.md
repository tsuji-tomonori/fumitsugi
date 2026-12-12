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
L240 stored["published"] == revisions[published] → 'b1d21fb097e8...e8637e60ce81d' == 'b1d21fb097e8...e8637e60ce81d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b1d21fb097e...8637e60ce81d'} == {'b1d21fb097e...8637e60ce81d'}
L239 stored["draft"] == revisions[draft] → '1512eae61184...1316e00816db7' == '1512eae61184...1316e00816db7'
L240 stored["published"] == revisions[published] → 'b1d21fb097e8...e8637e60ce81d' == 'b1d21fb097e8...e8637e60ce81d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b1d21fb097e...8637e60ce81d'} == {'b1d21fb097e...8637e60ce81d'}
L239 stored["draft"] == revisions[draft] → '1512eae61184...1316e00816db7' == '1512eae61184...1316e00816db7'
L240 stored["published"] == revisions[published] → 'b1d21fb097e8...e8637e60ce81d' == 'b1d21fb097e8...e8637e60ce81d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b1d21fb097e...8637e60ce81d'} == {'b1d21fb097e...8637e60ce81d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1512eae61184...1316e00816db7' == '1512eae61184...1316e00816db7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1512eae6118...8637e60ce81d'} == {'1512eae6118...8637e60ce81d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → '50d91dfaf450...984a029b3c32f' == '50d91dfaf450...984a029b3c32f'
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → '50d91dfaf450...984a029b3c32f' == '50d91dfaf450...984a029b3c32f'
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → '47d4896aade4...abd3fd5010d7a' == '47d4896aade4...abd3fd5010d7a'
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → '47d4896aade4...abd3fd5010d7a' == '47d4896aade4...abd3fd5010d7a'
L240 stored["published"] == revisions[published] → '3a4fd03e11a5...2624a57d4228e' == '3a4fd03e11a5...2624a57d4228e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...624a57d4228e'} == {'3a4fd03e11a...624a57d4228e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '47d4896aade4...abd3fd5010d7a' == '47d4896aade4...abd3fd5010d7a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a4fd03e11a...bd3fd5010d7a'} == {'3a4fd03e11a...bd3fd5010d7a'}
L239 stored["draft"] == revisions[draft] → '5364bc8ae5e1...21da900049f02' == '5364bc8ae5e1...21da900049f02'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5364bc8ae5e1...21da900049f02' == '5364bc8ae5e1...21da900049f02'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1c58a333984d...0be3f066cd164' == '1c58a333984d...0be3f066cd164'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1c58a333984d...0be3f066cd164' == '1c58a333984d...0be3f066cd164'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
