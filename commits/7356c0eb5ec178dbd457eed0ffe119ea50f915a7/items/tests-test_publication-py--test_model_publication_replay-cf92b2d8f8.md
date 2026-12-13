# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5151f9362234...35c39eeffaead' == '5151f9362234...35c39eeffaead'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5151f936223...5c39eeffaead'} == {'5151f936223...5c39eeffaead'}
L239 stored["draft"] == revisions[draft] → '9dcd8ce2f5e7...63922aeff46af' == '9dcd8ce2f5e7...63922aeff46af'
L240 stored["published"] == revisions[published] → '5151f9362234...35c39eeffaead' == '5151f9362234...35c39eeffaead'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5151f936223...5c39eeffaead'} == {'5151f936223...5c39eeffaead'}
L239 stored["draft"] == revisions[draft] → '9dcd8ce2f5e7...63922aeff46af' == '9dcd8ce2f5e7...63922aeff46af'
L240 stored["published"] == revisions[published] → '5151f9362234...35c39eeffaead' == '5151f9362234...35c39eeffaead'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5151f936223...5c39eeffaead'} == {'5151f936223...5c39eeffaead'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9dcd8ce2f5e7...63922aeff46af' == '9dcd8ce2f5e7...63922aeff46af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5151f936223...3922aeff46af'} == {'5151f936223...3922aeff46af'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → '869369c25d90...7793a5c7f81d6' == '869369c25d90...7793a5c7f81d6'
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → '869369c25d90...7793a5c7f81d6' == '869369c25d90...7793a5c7f81d6'
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → 'fffa95ce87f5...bd10124d7358f' == 'fffa95ce87f5...bd10124d7358f'
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → 'fffa95ce87f5...bd10124d7358f' == 'fffa95ce87f5...bd10124d7358f'
L240 stored["published"] == revisions[published] → '23ebb20459f6...1300b6121686d' == '23ebb20459f6...1300b6121686d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...300b6121686d'} == {'23ebb20459f...300b6121686d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fffa95ce87f5...bd10124d7358f' == 'fffa95ce87f5...bd10124d7358f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'23ebb20459f...d10124d7358f'} == {'23ebb20459f...d10124d7358f'}
L239 stored["draft"] == revisions[draft] → 'db2c7a57b60c...92da34c54f788' == 'db2c7a57b60c...92da34c54f788'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'db2c7a57b60c...92da34c54f788' == 'db2c7a57b60c...92da34c54f788'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'faba4c8510e0...e068ced003b4d' == 'faba4c8510e0...e068ced003b4d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'faba4c8510e0...e068ced003b4d' == 'faba4c8510e0...e068ced003b4d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
