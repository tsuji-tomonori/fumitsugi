# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'd588b70f6deb...45bf38a5e7000' == 'd588b70f6deb...45bf38a5e7000'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d588b70f6de...5bf38a5e7000'} == {'d588b70f6de...5bf38a5e7000'}
L201 stored["draft"] == revisions[draft] → 'a257e53a06d9...edbbd360cb9f9' == 'a257e53a06d9...edbbd360cb9f9'
L202 stored["published"] == revisions[published] → 'd588b70f6deb...45bf38a5e7000' == 'd588b70f6deb...45bf38a5e7000'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d588b70f6de...5bf38a5e7000'} == {'d588b70f6de...5bf38a5e7000'}
L201 stored["draft"] == revisions[draft] → 'a257e53a06d9...edbbd360cb9f9' == 'a257e53a06d9...edbbd360cb9f9'
L202 stored["published"] == revisions[published] → 'd588b70f6deb...45bf38a5e7000' == 'd588b70f6deb...45bf38a5e7000'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d588b70f6de...5bf38a5e7000'} == {'d588b70f6de...5bf38a5e7000'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'a257e53a06d9...edbbd360cb9f9' == 'a257e53a06d9...edbbd360cb9f9'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a257e53a06d...5bf38a5e7000'} == {'a257e53a06d...5bf38a5e7000'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → '9bab86c269e2...cf343b4b4daab' == '9bab86c269e2...cf343b4b4daab'
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → '9bab86c269e2...cf343b4b4daab' == '9bab86c269e2...cf343b4b4daab'
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → '0efb3d99dca0...a117568d2819c' == '0efb3d99dca0...a117568d2819c'
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → '0efb3d99dca0...a117568d2819c' == '0efb3d99dca0...a117568d2819c'
L202 stored["published"] == revisions[published] → '7b7d9e94b190...dfe37632678bf' == '7b7d9e94b190...dfe37632678bf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7b7d9e94b19...fe37632678bf'} == {'7b7d9e94b19...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '0efb3d99dca0...a117568d2819c' == '0efb3d99dca0...a117568d2819c'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0efb3d99dca...fe37632678bf'} == {'0efb3d99dca...fe37632678bf'}
L201 stored["draft"] == revisions[draft] → 'efa13aaa66b2...49bb8685d019b' == 'efa13aaa66b2...49bb8685d019b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'efa13aaa66b2...49bb8685d019b' == 'efa13aaa66b2...49bb8685d019b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '322340c0aaf2...1a5d2e5482daf' == '322340c0aaf2...1a5d2e5482daf'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '322340c0aaf2...1a5d2e5482daf' == '322340c0aaf2...1a5d2e5482daf'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
