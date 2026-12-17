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
L247 stored["published"] == revisions[published] → '71534be9eef7...299102b10fab6' == '71534be9eef7...299102b10fab6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'71534be9eef...99102b10fab6'} == {'71534be9eef...99102b10fab6'}
L246 stored["draft"] == revisions[draft] → '4167eb9857c9...b8e2fe44a9f51' == '4167eb9857c9...b8e2fe44a9f51'
L247 stored["published"] == revisions[published] → '71534be9eef7...299102b10fab6' == '71534be9eef7...299102b10fab6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'71534be9eef...99102b10fab6'} == {'71534be9eef...99102b10fab6'}
L246 stored["draft"] == revisions[draft] → '4167eb9857c9...b8e2fe44a9f51' == '4167eb9857c9...b8e2fe44a9f51'
L247 stored["published"] == revisions[published] → '71534be9eef7...299102b10fab6' == '71534be9eef7...299102b10fab6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'71534be9eef...99102b10fab6'} == {'71534be9eef...99102b10fab6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4167eb9857c9...b8e2fe44a9f51' == '4167eb9857c9...b8e2fe44a9f51'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4167eb9857c...99102b10fab6'} == {'4167eb9857c...99102b10fab6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → '679f50b598e6...f7d4482eea90e' == '679f50b598e6...f7d4482eea90e'
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → '679f50b598e6...f7d4482eea90e' == '679f50b598e6...f7d4482eea90e'
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → 'defb5ab1346a...cb53386d1a073' == 'defb5ab1346a...cb53386d1a073'
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → 'defb5ab1346a...cb53386d1a073' == 'defb5ab1346a...cb53386d1a073'
L247 stored["published"] == revisions[published] → 'fdd5f1f6b5c5...7d119d83c7798' == 'fdd5f1f6b5c5...7d119d83c7798'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fdd5f1f6b5c...d119d83c7798'} == {'fdd5f1f6b5c...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'defb5ab1346a...cb53386d1a073' == 'defb5ab1346a...cb53386d1a073'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'defb5ab1346...d119d83c7798'} == {'defb5ab1346...d119d83c7798'}
L246 stored["draft"] == revisions[draft] → 'f9c89811984d...47b6821728ac8' == 'f9c89811984d...47b6821728ac8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f9c89811984d...47b6821728ac8' == 'f9c89811984d...47b6821728ac8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7bdf1a66c42b...f7e5813a05496' == '7bdf1a66c42b...f7e5813a05496'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7bdf1a66c42b...f7e5813a05496' == '7bdf1a66c42b...f7e5813a05496'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
