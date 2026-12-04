# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'd8cd3612b5b2...b7297a848c2b4' == 'd8cd3612b5b2...b7297a848c2b4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d8cd3612b5b...7297a848c2b4'} == {'d8cd3612b5b...7297a848c2b4'}
L201 stored["draft"] == revisions[draft] → 'a14071ee9b7f...dacb3b9a754fc' == 'a14071ee9b7f...dacb3b9a754fc'
L202 stored["published"] == revisions[published] → 'd8cd3612b5b2...b7297a848c2b4' == 'd8cd3612b5b2...b7297a848c2b4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d8cd3612b5b...7297a848c2b4'} == {'d8cd3612b5b...7297a848c2b4'}
L201 stored["draft"] == revisions[draft] → 'a14071ee9b7f...dacb3b9a754fc' == 'a14071ee9b7f...dacb3b9a754fc'
L202 stored["published"] == revisions[published] → 'd8cd3612b5b2...b7297a848c2b4' == 'd8cd3612b5b2...b7297a848c2b4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d8cd3612b5b...7297a848c2b4'} == {'d8cd3612b5b...7297a848c2b4'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'a14071ee9b7f...dacb3b9a754fc' == 'a14071ee9b7f...dacb3b9a754fc'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a14071ee9b7...7297a848c2b4'} == {'a14071ee9b7...7297a848c2b4'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → '0e7541350682...b9da681aaf87d' == '0e7541350682...b9da681aaf87d'
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → '0e7541350682...b9da681aaf87d' == '0e7541350682...b9da681aaf87d'
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → '29a128da8cf3...b10818f24f8c2' == '29a128da8cf3...b10818f24f8c2'
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → '29a128da8cf3...b10818f24f8c2' == '29a128da8cf3...b10818f24f8c2'
L202 stored["published"] == revisions[published] → 'fa3bafa17c73...be033bd57cacf' == 'fa3bafa17c73...be033bd57cacf'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa3bafa17c7...e033bd57cacf'} == {'fa3bafa17c7...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '29a128da8cf3...b10818f24f8c2' == '29a128da8cf3...b10818f24f8c2'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29a128da8cf...e033bd57cacf'} == {'29a128da8cf...e033bd57cacf'}
L201 stored["draft"] == revisions[draft] → 'ea162fbe770b...b587f608702ec' == 'ea162fbe770b...b587f608702ec'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'ea162fbe770b...b587f608702ec' == 'ea162fbe770b...b587f608702ec'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '73586cb617db...1333f56a75954' == '73586cb617db...1333f56a75954'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '73586cb617db...1333f56a75954' == '73586cb617db...1333f56a75954'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
