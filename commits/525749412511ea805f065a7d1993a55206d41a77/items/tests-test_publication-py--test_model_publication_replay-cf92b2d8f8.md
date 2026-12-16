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
L247 stored["published"] == revisions[published] → 'b877729ecba6...e0e229c32e287' == 'b877729ecba6...e0e229c32e287'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b877729ecba...0e229c32e287'} == {'b877729ecba...0e229c32e287'}
L246 stored["draft"] == revisions[draft] → '326050b138f0...2c7c3ced0a131' == '326050b138f0...2c7c3ced0a131'
L247 stored["published"] == revisions[published] → 'b877729ecba6...e0e229c32e287' == 'b877729ecba6...e0e229c32e287'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b877729ecba...0e229c32e287'} == {'b877729ecba...0e229c32e287'}
L246 stored["draft"] == revisions[draft] → '326050b138f0...2c7c3ced0a131' == '326050b138f0...2c7c3ced0a131'
L247 stored["published"] == revisions[published] → 'b877729ecba6...e0e229c32e287' == 'b877729ecba6...e0e229c32e287'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b877729ecba...0e229c32e287'} == {'b877729ecba...0e229c32e287'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '326050b138f0...2c7c3ced0a131' == '326050b138f0...2c7c3ced0a131'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'326050b138f...0e229c32e287'} == {'326050b138f...0e229c32e287'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → '46e82bedd871...247ed1d89ad8f' == '46e82bedd871...247ed1d89ad8f'
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → '46e82bedd871...247ed1d89ad8f' == '46e82bedd871...247ed1d89ad8f'
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → 'e7dc982ceadc...918199631c63c' == 'e7dc982ceadc...918199631c63c'
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → 'e7dc982ceadc...918199631c63c' == 'e7dc982ceadc...918199631c63c'
L247 stored["published"] == revisions[published] → '86c951c8e596...708de3a01f1b6' == '86c951c8e596...708de3a01f1b6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...08de3a01f1b6'} == {'86c951c8e59...08de3a01f1b6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e7dc982ceadc...918199631c63c' == 'e7dc982ceadc...918199631c63c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86c951c8e59...18199631c63c'} == {'86c951c8e59...18199631c63c'}
L246 stored["draft"] == revisions[draft] → '2345734035ec...b0217e98a2af5' == '2345734035ec...b0217e98a2af5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2345734035ec...b0217e98a2af5' == '2345734035ec...b0217e98a2af5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a3c0fd3ecd84...cc7443dc6d04c' == 'a3c0fd3ecd84...cc7443dc6d04c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a3c0fd3ecd84...cc7443dc6d04c' == 'a3c0fd3ecd84...cc7443dc6d04c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
