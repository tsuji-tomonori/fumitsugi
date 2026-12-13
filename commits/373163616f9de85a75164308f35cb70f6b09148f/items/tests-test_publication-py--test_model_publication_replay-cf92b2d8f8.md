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
L240 stored["published"] == revisions[published] → '1abe5a658456...2013efd2c4ec3' == '1abe5a658456...2013efd2c4ec3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1abe5a65845...013efd2c4ec3'} == {'1abe5a65845...013efd2c4ec3'}
L239 stored["draft"] == revisions[draft] → '053f03caf736...45134eed842b9' == '053f03caf736...45134eed842b9'
L240 stored["published"] == revisions[published] → '1abe5a658456...2013efd2c4ec3' == '1abe5a658456...2013efd2c4ec3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1abe5a65845...013efd2c4ec3'} == {'1abe5a65845...013efd2c4ec3'}
L239 stored["draft"] == revisions[draft] → '053f03caf736...45134eed842b9' == '053f03caf736...45134eed842b9'
L240 stored["published"] == revisions[published] → '1abe5a658456...2013efd2c4ec3' == '1abe5a658456...2013efd2c4ec3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1abe5a65845...013efd2c4ec3'} == {'1abe5a65845...013efd2c4ec3'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '053f03caf736...45134eed842b9' == '053f03caf736...45134eed842b9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'053f03caf73...013efd2c4ec3'} == {'053f03caf73...013efd2c4ec3'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → 'f0665662b2ae...ae0481ba80e34' == 'f0665662b2ae...ae0481ba80e34'
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → 'f0665662b2ae...ae0481ba80e34' == 'f0665662b2ae...ae0481ba80e34'
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → '59e1aaf30ebe...aaa58081dc119' == '59e1aaf30ebe...aaa58081dc119'
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → '59e1aaf30ebe...aaa58081dc119' == '59e1aaf30ebe...aaa58081dc119'
L240 stored["published"] == revisions[published] → '8df1140012c1...8116bde0ab73c' == '8df1140012c1...8116bde0ab73c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8df1140012c...116bde0ab73c'} == {'8df1140012c...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '59e1aaf30ebe...aaa58081dc119' == '59e1aaf30ebe...aaa58081dc119'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59e1aaf30eb...116bde0ab73c'} == {'59e1aaf30eb...116bde0ab73c'}
L239 stored["draft"] == revisions[draft] → '54713f577380...d191ac76addc4' == '54713f577380...d191ac76addc4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '54713f577380...d191ac76addc4' == '54713f577380...d191ac76addc4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9908f50be05e...f226ce72f3658' == '9908f50be05e...f226ce72f3658'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9908f50be05e...f226ce72f3658' == '9908f50be05e...f226ce72f3658'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
