# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '005e533a5261...6d9df3b0f0232' == '005e533a5261...6d9df3b0f0232'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'005e533a526...d9df3b0f0232'} == {'005e533a526...d9df3b0f0232'}
L201 stored["draft"] == revisions[draft] → '34dd32d1f401...e229ca3122a95' == '34dd32d1f401...e229ca3122a95'
L202 stored["published"] == revisions[published] → '005e533a5261...6d9df3b0f0232' == '005e533a5261...6d9df3b0f0232'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'005e533a526...d9df3b0f0232'} == {'005e533a526...d9df3b0f0232'}
L201 stored["draft"] == revisions[draft] → '34dd32d1f401...e229ca3122a95' == '34dd32d1f401...e229ca3122a95'
L202 stored["published"] == revisions[published] → '005e533a5261...6d9df3b0f0232' == '005e533a5261...6d9df3b0f0232'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'005e533a526...d9df3b0f0232'} == {'005e533a526...d9df3b0f0232'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '34dd32d1f401...e229ca3122a95' == '34dd32d1f401...e229ca3122a95'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'005e533a526...229ca3122a95'} == {'005e533a526...229ca3122a95'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → 'c5b3f18492de...eeef5eda12f6e' == 'c5b3f18492de...eeef5eda12f6e'
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → 'c5b3f18492de...eeef5eda12f6e' == 'c5b3f18492de...eeef5eda12f6e'
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → '52bdc7b44a77...8b740bfe2db0a' == '52bdc7b44a77...8b740bfe2db0a'
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → '52bdc7b44a77...8b740bfe2db0a' == '52bdc7b44a77...8b740bfe2db0a'
L202 stored["published"] == revisions[published] → '558a60c5fb84...dff1ae3fc7fde' == '558a60c5fb84...dff1ae3fc7fde'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'558a60c5fb8...ff1ae3fc7fde'} == {'558a60c5fb8...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '52bdc7b44a77...8b740bfe2db0a' == '52bdc7b44a77...8b740bfe2db0a'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52bdc7b44a7...ff1ae3fc7fde'} == {'52bdc7b44a7...ff1ae3fc7fde'}
L201 stored["draft"] == revisions[draft] → '26afbcbb6b37...72012306930e2' == '26afbcbb6b37...72012306930e2'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '26afbcbb6b37...72012306930e2' == '26afbcbb6b37...72012306930e2'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '650158da5476...7b1544a620bc4' == '650158da5476...7b1544a620bc4'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '650158da5476...7b1544a620bc4' == '650158da5476...7b1544a620bc4'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
