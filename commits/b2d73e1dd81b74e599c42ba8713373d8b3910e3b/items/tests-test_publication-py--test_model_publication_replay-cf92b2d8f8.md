# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0c459105eb28...25d173706c64b' == '0c459105eb28...25d173706c64b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c459105eb2...5d173706c64b'} == {'0c459105eb2...5d173706c64b'}
L201 stored["draft"] == revisions[draft] → 'a970ae630636...53b54dccef134' == 'a970ae630636...53b54dccef134'
L202 stored["published"] == revisions[published] → '0c459105eb28...25d173706c64b' == '0c459105eb28...25d173706c64b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c459105eb2...5d173706c64b'} == {'0c459105eb2...5d173706c64b'}
L201 stored["draft"] == revisions[draft] → 'a970ae630636...53b54dccef134' == 'a970ae630636...53b54dccef134'
L202 stored["published"] == revisions[published] → '0c459105eb28...25d173706c64b' == '0c459105eb28...25d173706c64b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c459105eb2...5d173706c64b'} == {'0c459105eb2...5d173706c64b'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'a970ae630636...53b54dccef134' == 'a970ae630636...53b54dccef134'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c459105eb2...3b54dccef134'} == {'0c459105eb2...3b54dccef134'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → 'a0a4720c30df...52df5999a5cce' == 'a0a4720c30df...52df5999a5cce'
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → 'a0a4720c30df...52df5999a5cce' == 'a0a4720c30df...52df5999a5cce'
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → '18edcbdf4e99...52a3abbe548d6' == '18edcbdf4e99...52a3abbe548d6'
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → '18edcbdf4e99...52a3abbe548d6' == '18edcbdf4e99...52a3abbe548d6'
L202 stored["published"] == revisions[published] → '3727dba54218...ab224d62fd283' == '3727dba54218...ab224d62fd283'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3727dba5421...b224d62fd283'} == {'3727dba5421...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '18edcbdf4e99...52a3abbe548d6' == '18edcbdf4e99...52a3abbe548d6'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'18edcbdf4e9...b224d62fd283'} == {'18edcbdf4e9...b224d62fd283'}
L201 stored["draft"] == revisions[draft] → '5a9c7d2235a9...b15f64278f5cd' == '5a9c7d2235a9...b15f64278f5cd'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '5a9c7d2235a9...b15f64278f5cd' == '5a9c7d2235a9...b15f64278f5cd'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '3b719fcd109f...27e3d74e81047' == '3b719fcd109f...27e3d74e81047'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '3b719fcd109f...27e3d74e81047' == '3b719fcd109f...27e3d74e81047'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
