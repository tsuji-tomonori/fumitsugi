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
L247 stored["published"] == revisions[published] → 'e8a5606948cd...246711e2388bc' == 'e8a5606948cd...246711e2388bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8a5606948c...46711e2388bc'} == {'e8a5606948c...46711e2388bc'}
L246 stored["draft"] == revisions[draft] → 'efd58e2a88b2...f1311f996e2b4' == 'efd58e2a88b2...f1311f996e2b4'
L247 stored["published"] == revisions[published] → 'e8a5606948cd...246711e2388bc' == 'e8a5606948cd...246711e2388bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8a5606948c...46711e2388bc'} == {'e8a5606948c...46711e2388bc'}
L246 stored["draft"] == revisions[draft] → 'efd58e2a88b2...f1311f996e2b4' == 'efd58e2a88b2...f1311f996e2b4'
L247 stored["published"] == revisions[published] → 'e8a5606948cd...246711e2388bc' == 'e8a5606948cd...246711e2388bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8a5606948c...46711e2388bc'} == {'e8a5606948c...46711e2388bc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'efd58e2a88b2...f1311f996e2b4' == 'efd58e2a88b2...f1311f996e2b4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8a5606948c...1311f996e2b4'} == {'e8a5606948c...1311f996e2b4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → '444fa8e1fd2a...f46cba77f3abc' == '444fa8e1fd2a...f46cba77f3abc'
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → '444fa8e1fd2a...f46cba77f3abc' == '444fa8e1fd2a...f46cba77f3abc'
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → '4aef44510c45...53d224eb0194e' == '4aef44510c45...53d224eb0194e'
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → '4aef44510c45...53d224eb0194e' == '4aef44510c45...53d224eb0194e'
L247 stored["published"] == revisions[published] → '0ca86745750b...01b7ecf4e8cf5' == '0ca86745750b...01b7ecf4e8cf5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...1b7ecf4e8cf5'} == {'0ca86745750...1b7ecf4e8cf5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4aef44510c45...53d224eb0194e' == '4aef44510c45...53d224eb0194e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ca86745750...3d224eb0194e'} == {'0ca86745750...3d224eb0194e'}
L246 stored["draft"] == revisions[draft] → '3e2ab454690a...b78624135ce03' == '3e2ab454690a...b78624135ce03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3e2ab454690a...b78624135ce03' == '3e2ab454690a...b78624135ce03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f9b852406e77...a722b20067291' == 'f9b852406e77...a722b20067291'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f9b852406e77...a722b20067291' == 'f9b852406e77...a722b20067291'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
