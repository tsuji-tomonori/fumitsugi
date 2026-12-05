# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '43bad21bdf4d...2cd251adcd93d' == '43bad21bdf4d...2cd251adcd93d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43bad21bdf4...cd251adcd93d'} == {'43bad21bdf4...cd251adcd93d'}
L204 stored["draft"] == revisions[draft] → '42db1459638e...9a983e9cb839c' == '42db1459638e...9a983e9cb839c'
L205 stored["published"] == revisions[published] → '43bad21bdf4d...2cd251adcd93d' == '43bad21bdf4d...2cd251adcd93d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43bad21bdf4...cd251adcd93d'} == {'43bad21bdf4...cd251adcd93d'}
L204 stored["draft"] == revisions[draft] → '42db1459638e...9a983e9cb839c' == '42db1459638e...9a983e9cb839c'
L205 stored["published"] == revisions[published] → '43bad21bdf4d...2cd251adcd93d' == '43bad21bdf4d...2cd251adcd93d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43bad21bdf4...cd251adcd93d'} == {'43bad21bdf4...cd251adcd93d'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '42db1459638e...9a983e9cb839c' == '42db1459638e...9a983e9cb839c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42db1459638...cd251adcd93d'} == {'42db1459638...cd251adcd93d'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → '7e3e7fdafaa4...8c4519d6e7e88' == '7e3e7fdafaa4...8c4519d6e7e88'
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → '7e3e7fdafaa4...8c4519d6e7e88' == '7e3e7fdafaa4...8c4519d6e7e88'
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → '87fcc6429e71...3241dacabf607' == '87fcc6429e71...3241dacabf607'
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → '87fcc6429e71...3241dacabf607' == '87fcc6429e71...3241dacabf607'
L205 stored["published"] == revisions[published] → 'e89d5fa09f8d...2017a59a4b02c' == 'e89d5fa09f8d...2017a59a4b02c'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e89d5fa09f8...017a59a4b02c'} == {'e89d5fa09f8...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '87fcc6429e71...3241dacabf607' == '87fcc6429e71...3241dacabf607'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'87fcc6429e7...017a59a4b02c'} == {'87fcc6429e7...017a59a4b02c'}
L204 stored["draft"] == revisions[draft] → 'dc96af0344ad...ba16393248ac8' == 'dc96af0344ad...ba16393248ac8'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'dc96af0344ad...ba16393248ac8' == 'dc96af0344ad...ba16393248ac8'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '47280e45cc78...568ecf5188ca9' == '47280e45cc78...568ecf5188ca9'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '47280e45cc78...568ecf5188ca9' == '47280e45cc78...568ecf5188ca9'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
