# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'f5a3f455234c...a056cfc6903e2' == 'f5a3f455234c...a056cfc6903e2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f5a3f455234...056cfc6903e2'} == {'f5a3f455234...056cfc6903e2'}
L201 stored["draft"] == revisions[draft] → '86374033aa14...27793c154e00f' == '86374033aa14...27793c154e00f'
L202 stored["published"] == revisions[published] → 'f5a3f455234c...a056cfc6903e2' == 'f5a3f455234c...a056cfc6903e2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f5a3f455234...056cfc6903e2'} == {'f5a3f455234...056cfc6903e2'}
L201 stored["draft"] == revisions[draft] → '86374033aa14...27793c154e00f' == '86374033aa14...27793c154e00f'
L202 stored["published"] == revisions[published] → 'f5a3f455234c...a056cfc6903e2' == 'f5a3f455234c...a056cfc6903e2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f5a3f455234...056cfc6903e2'} == {'f5a3f455234...056cfc6903e2'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '86374033aa14...27793c154e00f' == '86374033aa14...27793c154e00f'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86374033aa1...056cfc6903e2'} == {'86374033aa1...056cfc6903e2'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → '469ced490dda...e952132448d7d' == '469ced490dda...e952132448d7d'
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → '469ced490dda...e952132448d7d' == '469ced490dda...e952132448d7d'
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → 'dd344caee82a...8094463a9a644' == 'dd344caee82a...8094463a9a644'
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → 'dd344caee82a...8094463a9a644' == 'dd344caee82a...8094463a9a644'
L202 stored["published"] == revisions[published] → '5c13224dd7ad...44090e0ed23c4' == '5c13224dd7ad...44090e0ed23c4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...4090e0ed23c4'} == {'5c13224dd7a...4090e0ed23c4'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'dd344caee82a...8094463a9a644' == 'dd344caee82a...8094463a9a644'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c13224dd7a...094463a9a644'} == {'5c13224dd7a...094463a9a644'}
L201 stored["draft"] == revisions[draft] → 'dca776b88a56...9904e597a9b1f' == 'dca776b88a56...9904e597a9b1f'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'dca776b88a56...9904e597a9b1f' == 'dca776b88a56...9904e597a9b1f'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'fce9db322b36...ef0ced22a5c88' == 'fce9db322b36...ef0ced22a5c88'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'fce9db322b36...ef0ced22a5c88' == 'fce9db322b36...ef0ced22a5c88'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
