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
L247 stored["published"] == revisions[published] → '214ad4df9de4...4524b1b23fffc' == '214ad4df9de4...4524b1b23fffc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'214ad4df9de...524b1b23fffc'} == {'214ad4df9de...524b1b23fffc'}
L246 stored["draft"] == revisions[draft] → 'd57997aa6e56...8526220f65acb' == 'd57997aa6e56...8526220f65acb'
L247 stored["published"] == revisions[published] → '214ad4df9de4...4524b1b23fffc' == '214ad4df9de4...4524b1b23fffc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'214ad4df9de...524b1b23fffc'} == {'214ad4df9de...524b1b23fffc'}
L246 stored["draft"] == revisions[draft] → 'd57997aa6e56...8526220f65acb' == 'd57997aa6e56...8526220f65acb'
L247 stored["published"] == revisions[published] → '214ad4df9de4...4524b1b23fffc' == '214ad4df9de4...4524b1b23fffc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'214ad4df9de...524b1b23fffc'} == {'214ad4df9de...524b1b23fffc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd57997aa6e56...8526220f65acb' == 'd57997aa6e56...8526220f65acb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'214ad4df9de...526220f65acb'} == {'214ad4df9de...526220f65acb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → '3a8efdfa5450...f3fc400b5109b' == '3a8efdfa5450...f3fc400b5109b'
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → '3a8efdfa5450...f3fc400b5109b' == '3a8efdfa5450...f3fc400b5109b'
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → 'f8d61414b886...d8e5399ebf247' == 'f8d61414b886...d8e5399ebf247'
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → 'f8d61414b886...d8e5399ebf247' == 'f8d61414b886...d8e5399ebf247'
L247 stored["published"] == revisions[published] → '901121ee5dd4...8cabeb6682c2a' == '901121ee5dd4...8cabeb6682c2a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...cabeb6682c2a'} == {'901121ee5dd...cabeb6682c2a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8d61414b886...d8e5399ebf247' == 'f8d61414b886...d8e5399ebf247'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901121ee5dd...8e5399ebf247'} == {'901121ee5dd...8e5399ebf247'}
L246 stored["draft"] == revisions[draft] → 'f6abf17861ae...f2a10374ddd45' == 'f6abf17861ae...f2a10374ddd45'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f6abf17861ae...f2a10374ddd45' == 'f6abf17861ae...f2a10374ddd45'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '51a93e92f195...ee4931b832662' == '51a93e92f195...ee4931b832662'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '51a93e92f195...ee4931b832662' == '51a93e92f195...ee4931b832662'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
