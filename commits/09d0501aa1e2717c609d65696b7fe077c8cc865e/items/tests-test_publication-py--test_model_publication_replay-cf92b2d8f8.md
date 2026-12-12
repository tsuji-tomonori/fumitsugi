# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '31bb31dd2fe9...a50b9cc33dfc0' == '31bb31dd2fe9...a50b9cc33dfc0'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'31bb31dd2fe...50b9cc33dfc0'} == {'31bb31dd2fe...50b9cc33dfc0'}
L204 stored["draft"] == revisions[draft] → '85ec654f32e0...ffc6fc73da5bf' == '85ec654f32e0...ffc6fc73da5bf'
L205 stored["published"] == revisions[published] → '31bb31dd2fe9...a50b9cc33dfc0' == '31bb31dd2fe9...a50b9cc33dfc0'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'31bb31dd2fe...50b9cc33dfc0'} == {'31bb31dd2fe...50b9cc33dfc0'}
L204 stored["draft"] == revisions[draft] → '85ec654f32e0...ffc6fc73da5bf' == '85ec654f32e0...ffc6fc73da5bf'
L205 stored["published"] == revisions[published] → '31bb31dd2fe9...a50b9cc33dfc0' == '31bb31dd2fe9...a50b9cc33dfc0'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'31bb31dd2fe...50b9cc33dfc0'} == {'31bb31dd2fe...50b9cc33dfc0'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '85ec654f32e0...ffc6fc73da5bf' == '85ec654f32e0...ffc6fc73da5bf'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'31bb31dd2fe...fc6fc73da5bf'} == {'31bb31dd2fe...fc6fc73da5bf'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → '1de89039f8d1...e32bfca0762db' == '1de89039f8d1...e32bfca0762db'
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → '1de89039f8d1...e32bfca0762db' == '1de89039f8d1...e32bfca0762db'
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → 'b1f45acdb615...1c24cca4ac0f2' == 'b1f45acdb615...1c24cca4ac0f2'
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → 'b1f45acdb615...1c24cca4ac0f2' == 'b1f45acdb615...1c24cca4ac0f2'
L205 stored["published"] == revisions[published] → 'd30668ab4c7d...b036a9b183589' == 'd30668ab4c7d...b036a9b183589'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d30668ab4c7...036a9b183589'} == {'d30668ab4c7...036a9b183589'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'b1f45acdb615...1c24cca4ac0f2' == 'b1f45acdb615...1c24cca4ac0f2'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b1f45acdb61...036a9b183589'} == {'b1f45acdb61...036a9b183589'}
L204 stored["draft"] == revisions[draft] → '402c350bd8e0...9468096ce6207' == '402c350bd8e0...9468096ce6207'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '402c350bd8e0...9468096ce6207' == '402c350bd8e0...9468096ce6207'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '276391b9ccf9...bbd0a09d9c282' == '276391b9ccf9...bbd0a09d9c282'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '276391b9ccf9...bbd0a09d9c282' == '276391b9ccf9...bbd0a09d9c282'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
