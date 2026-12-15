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
L247 stored["published"] == revisions[published] → 'f8739fe069f1...8e386161d2820' == 'f8739fe069f1...8e386161d2820'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8739fe069f...e386161d2820'} == {'f8739fe069f...e386161d2820'}
L246 stored["draft"] == revisions[draft] → '39869e5320ac...2cb46b01ae1b7' == '39869e5320ac...2cb46b01ae1b7'
L247 stored["published"] == revisions[published] → 'f8739fe069f1...8e386161d2820' == 'f8739fe069f1...8e386161d2820'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8739fe069f...e386161d2820'} == {'f8739fe069f...e386161d2820'}
L246 stored["draft"] == revisions[draft] → '39869e5320ac...2cb46b01ae1b7' == '39869e5320ac...2cb46b01ae1b7'
L247 stored["published"] == revisions[published] → 'f8739fe069f1...8e386161d2820' == 'f8739fe069f1...8e386161d2820'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f8739fe069f...e386161d2820'} == {'f8739fe069f...e386161d2820'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '39869e5320ac...2cb46b01ae1b7' == '39869e5320ac...2cb46b01ae1b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'39869e5320a...e386161d2820'} == {'39869e5320a...e386161d2820'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → 'd1aeefc931be...7d93d15cbe1c3' == 'd1aeefc931be...7d93d15cbe1c3'
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → 'd1aeefc931be...7d93d15cbe1c3' == 'd1aeefc931be...7d93d15cbe1c3'
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → '138d1cd74752...30b5d93e28cb6' == '138d1cd74752...30b5d93e28cb6'
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → '138d1cd74752...30b5d93e28cb6' == '138d1cd74752...30b5d93e28cb6'
L247 stored["published"] == revisions[published] → '6a93a890a0c8...cd3895c29da49' == '6a93a890a0c8...cd3895c29da49'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a93a890a0c...d3895c29da49'} == {'6a93a890a0c...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '138d1cd74752...30b5d93e28cb6' == '138d1cd74752...30b5d93e28cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'138d1cd7475...d3895c29da49'} == {'138d1cd7475...d3895c29da49'}
L246 stored["draft"] == revisions[draft] → '3887a2fac87b...742e08696c188' == '3887a2fac87b...742e08696c188'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3887a2fac87b...742e08696c188' == '3887a2fac87b...742e08696c188'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '42cbb66703c3...a141e3777081f' == '42cbb66703c3...a141e3777081f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '42cbb66703c3...a141e3777081f' == '42cbb66703c3...a141e3777081f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
