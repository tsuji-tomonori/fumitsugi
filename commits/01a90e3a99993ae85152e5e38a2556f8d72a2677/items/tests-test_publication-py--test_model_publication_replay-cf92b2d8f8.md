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
L247 stored["published"] == revisions[published] → '82c912a3b592...5d733e1e04201' == '82c912a3b592...5d733e1e04201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'82c912a3b59...d733e1e04201'} == {'82c912a3b59...d733e1e04201'}
L246 stored["draft"] == revisions[draft] → 'b62aeab656a9...559db6b4d6ae5' == 'b62aeab656a9...559db6b4d6ae5'
L247 stored["published"] == revisions[published] → '82c912a3b592...5d733e1e04201' == '82c912a3b592...5d733e1e04201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'82c912a3b59...d733e1e04201'} == {'82c912a3b59...d733e1e04201'}
L246 stored["draft"] == revisions[draft] → 'b62aeab656a9...559db6b4d6ae5' == 'b62aeab656a9...559db6b4d6ae5'
L247 stored["published"] == revisions[published] → '82c912a3b592...5d733e1e04201' == '82c912a3b592...5d733e1e04201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'82c912a3b59...d733e1e04201'} == {'82c912a3b59...d733e1e04201'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b62aeab656a9...559db6b4d6ae5' == 'b62aeab656a9...559db6b4d6ae5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'82c912a3b59...59db6b4d6ae5'} == {'82c912a3b59...59db6b4d6ae5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → 'adf288267b90...22f3d0759d4cc' == 'adf288267b90...22f3d0759d4cc'
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → 'adf288267b90...22f3d0759d4cc' == 'adf288267b90...22f3d0759d4cc'
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → '39d7a33c7e33...92c4262279741' == '39d7a33c7e33...92c4262279741'
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → '39d7a33c7e33...92c4262279741' == '39d7a33c7e33...92c4262279741'
L247 stored["published"] == revisions[published] → '8fbb057ab0e2...c62249f465b3c' == '8fbb057ab0e2...c62249f465b3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8fbb057ab0e...62249f465b3c'} == {'8fbb057ab0e...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '39d7a33c7e33...92c4262279741' == '39d7a33c7e33...92c4262279741'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'39d7a33c7e3...62249f465b3c'} == {'39d7a33c7e3...62249f465b3c'}
L246 stored["draft"] == revisions[draft] → '56fea454856f...47c69f737097b' == '56fea454856f...47c69f737097b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '56fea454856f...47c69f737097b' == '56fea454856f...47c69f737097b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4d5036726fcf...a7e06ec0a5686' == '4d5036726fcf...a7e06ec0a5686'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4d5036726fcf...a7e06ec0a5686' == '4d5036726fcf...a7e06ec0a5686'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
