# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '2c43c97944bb...feeae4fc3a8e6' == '2c43c97944bb...feeae4fc3a8e6'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c43c97944b...eeae4fc3a8e6'} == {'2c43c97944b...eeae4fc3a8e6'}
L201 stored["draft"] == revisions[draft] → 'a8dd2a3be90a...eb0f781bf8283' == 'a8dd2a3be90a...eb0f781bf8283'
L202 stored["published"] == revisions[published] → '2c43c97944bb...feeae4fc3a8e6' == '2c43c97944bb...feeae4fc3a8e6'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c43c97944b...eeae4fc3a8e6'} == {'2c43c97944b...eeae4fc3a8e6'}
L201 stored["draft"] == revisions[draft] → 'a8dd2a3be90a...eb0f781bf8283' == 'a8dd2a3be90a...eb0f781bf8283'
L202 stored["published"] == revisions[published] → '2c43c97944bb...feeae4fc3a8e6' == '2c43c97944bb...feeae4fc3a8e6'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c43c97944b...eeae4fc3a8e6'} == {'2c43c97944b...eeae4fc3a8e6'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'a8dd2a3be90a...eb0f781bf8283' == 'a8dd2a3be90a...eb0f781bf8283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c43c97944b...b0f781bf8283'} == {'2c43c97944b...b0f781bf8283'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → 'e05146457881...dfebe461eb40e' == 'e05146457881...dfebe461eb40e'
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → 'e05146457881...dfebe461eb40e' == 'e05146457881...dfebe461eb40e'
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → '52bcdc538922...48c9083fb93de' == '52bcdc538922...48c9083fb93de'
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → '52bcdc538922...48c9083fb93de' == '52bcdc538922...48c9083fb93de'
L202 stored["published"] == revisions[published] → '0af1c6a6f207...2091729fbfeb2' == '0af1c6a6f207...2091729fbfeb2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...091729fbfeb2'} == {'0af1c6a6f20...091729fbfeb2'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '52bcdc538922...48c9083fb93de' == '52bcdc538922...48c9083fb93de'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0af1c6a6f20...8c9083fb93de'} == {'0af1c6a6f20...8c9083fb93de'}
L201 stored["draft"] == revisions[draft] → '4fdc5d4b62eb...86cc9bab51901' == '4fdc5d4b62eb...86cc9bab51901'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '4fdc5d4b62eb...86cc9bab51901' == '4fdc5d4b62eb...86cc9bab51901'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '9091d8027aab...01599ccd8ed89' == '9091d8027aab...01599ccd8ed89'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '9091d8027aab...01599ccd8ed89' == '9091d8027aab...01599ccd8ed89'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
