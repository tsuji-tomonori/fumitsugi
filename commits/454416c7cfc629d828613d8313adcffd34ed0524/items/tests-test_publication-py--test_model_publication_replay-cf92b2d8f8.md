# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'd71fe8859093...41ad1ddad7b8d' == 'd71fe8859093...41ad1ddad7b8d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d71fe885909...1ad1ddad7b8d'} == {'d71fe885909...1ad1ddad7b8d'}
L204 stored["draft"] == revisions[draft] → 'c3b5e15f8deb...9e1d7d05e0ebf' == 'c3b5e15f8deb...9e1d7d05e0ebf'
L205 stored["published"] == revisions[published] → 'd71fe8859093...41ad1ddad7b8d' == 'd71fe8859093...41ad1ddad7b8d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d71fe885909...1ad1ddad7b8d'} == {'d71fe885909...1ad1ddad7b8d'}
L204 stored["draft"] == revisions[draft] → 'c3b5e15f8deb...9e1d7d05e0ebf' == 'c3b5e15f8deb...9e1d7d05e0ebf'
L205 stored["published"] == revisions[published] → 'd71fe8859093...41ad1ddad7b8d' == 'd71fe8859093...41ad1ddad7b8d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d71fe885909...1ad1ddad7b8d'} == {'d71fe885909...1ad1ddad7b8d'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'c3b5e15f8deb...9e1d7d05e0ebf' == 'c3b5e15f8deb...9e1d7d05e0ebf'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3b5e15f8de...1ad1ddad7b8d'} == {'c3b5e15f8de...1ad1ddad7b8d'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → '85282879ac86...192f752a7f810' == '85282879ac86...192f752a7f810'
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → '85282879ac86...192f752a7f810' == '85282879ac86...192f752a7f810'
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → '2a453951de5a...f2a2164ab2fa0' == '2a453951de5a...f2a2164ab2fa0'
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → '2a453951de5a...f2a2164ab2fa0' == '2a453951de5a...f2a2164ab2fa0'
L205 stored["published"] == revisions[published] → '2c3cd595e0f7...7019aa2e6903e' == '2c3cd595e0f7...7019aa2e6903e'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c3cd595e0f...019aa2e6903e'} == {'2c3cd595e0f...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2a453951de5a...f2a2164ab2fa0' == '2a453951de5a...f2a2164ab2fa0'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2a453951de5...019aa2e6903e'} == {'2a453951de5...019aa2e6903e'}
L204 stored["draft"] == revisions[draft] → 'f1448285ea4e...d9b36c477c0e7' == 'f1448285ea4e...d9b36c477c0e7'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'f1448285ea4e...d9b36c477c0e7' == 'f1448285ea4e...d9b36c477c0e7'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'a23074d48352...a75e0d40f3fa4' == 'a23074d48352...a75e0d40f3fa4'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'a23074d48352...a75e0d40f3fa4' == 'a23074d48352...a75e0d40f3fa4'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
