# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '46efb83759f6...cb740ae37d065' == '46efb83759f6...cb740ae37d065'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'46efb83759f...b740ae37d065'} == {'46efb83759f...b740ae37d065'}
L201 stored["draft"] == revisions[draft] → 'c56938c963d7...359aa07fd0e8e' == 'c56938c963d7...359aa07fd0e8e'
L202 stored["published"] == revisions[published] → '46efb83759f6...cb740ae37d065' == '46efb83759f6...cb740ae37d065'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'46efb83759f...b740ae37d065'} == {'46efb83759f...b740ae37d065'}
L201 stored["draft"] == revisions[draft] → 'c56938c963d7...359aa07fd0e8e' == 'c56938c963d7...359aa07fd0e8e'
L202 stored["published"] == revisions[published] → '46efb83759f6...cb740ae37d065' == '46efb83759f6...cb740ae37d065'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'46efb83759f...b740ae37d065'} == {'46efb83759f...b740ae37d065'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'c56938c963d7...359aa07fd0e8e' == 'c56938c963d7...359aa07fd0e8e'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'46efb83759f...59aa07fd0e8e'} == {'46efb83759f...59aa07fd0e8e'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → 'd00fe5e2863f...4431882bc64c6' == 'd00fe5e2863f...4431882bc64c6'
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → 'd00fe5e2863f...4431882bc64c6' == 'd00fe5e2863f...4431882bc64c6'
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → '2334e9759dcd...4f967454ecfc1' == '2334e9759dcd...4f967454ecfc1'
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → '2334e9759dcd...4f967454ecfc1' == '2334e9759dcd...4f967454ecfc1'
L202 stored["published"] == revisions[published] → '0080930b1754...71400512c986f' == '0080930b1754...71400512c986f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...1400512c986f'} == {'0080930b175...1400512c986f'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '2334e9759dcd...4f967454ecfc1' == '2334e9759dcd...4f967454ecfc1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0080930b175...f967454ecfc1'} == {'0080930b175...f967454ecfc1'}
L201 stored["draft"] == revisions[draft] → '896c93780449...95d1b2e3b7020' == '896c93780449...95d1b2e3b7020'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '896c93780449...95d1b2e3b7020' == '896c93780449...95d1b2e3b7020'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'd666d60af3c8...87fa6780188b3' == 'd666d60af3c8...87fa6780188b3'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'd666d60af3c8...87fa6780188b3' == 'd666d60af3c8...87fa6780188b3'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
