# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd5ea6d8ab367...952ad94ac619b' == 'd5ea6d8ab367...952ad94ac619b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d5ea6d8ab36...52ad94ac619b'} == {'d5ea6d8ab36...52ad94ac619b'}
L246 stored["draft"] == revisions[draft] → '804b9c34aa09...c2e251c4589b7' == '804b9c34aa09...c2e251c4589b7'
L247 stored["published"] == revisions[published] → 'd5ea6d8ab367...952ad94ac619b' == 'd5ea6d8ab367...952ad94ac619b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d5ea6d8ab36...52ad94ac619b'} == {'d5ea6d8ab36...52ad94ac619b'}
L246 stored["draft"] == revisions[draft] → '804b9c34aa09...c2e251c4589b7' == '804b9c34aa09...c2e251c4589b7'
L247 stored["published"] == revisions[published] → 'd5ea6d8ab367...952ad94ac619b' == 'd5ea6d8ab367...952ad94ac619b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d5ea6d8ab36...52ad94ac619b'} == {'d5ea6d8ab36...52ad94ac619b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '804b9c34aa09...c2e251c4589b7' == '804b9c34aa09...c2e251c4589b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'804b9c34aa0...52ad94ac619b'} == {'804b9c34aa0...52ad94ac619b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → '39cd08b66524...2ed935a04716e' == '39cd08b66524...2ed935a04716e'
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → '39cd08b66524...2ed935a04716e' == '39cd08b66524...2ed935a04716e'
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → 'a7827a046c9e...3976fdfdbbc25' == 'a7827a046c9e...3976fdfdbbc25'
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → 'a7827a046c9e...3976fdfdbbc25' == 'a7827a046c9e...3976fdfdbbc25'
L247 stored["published"] == revisions[published] → 'db6002fb00f5...39d2fd8434a39' == 'db6002fb00f5...39d2fd8434a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db6002fb00f...9d2fd8434a39'} == {'db6002fb00f...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a7827a046c9e...3976fdfdbbc25' == 'a7827a046c9e...3976fdfdbbc25'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a7827a046c9...9d2fd8434a39'} == {'a7827a046c9...9d2fd8434a39'}
L246 stored["draft"] == revisions[draft] → '41136be85f9a...1a8a64189e885' == '41136be85f9a...1a8a64189e885'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '41136be85f9a...1a8a64189e885' == '41136be85f9a...1a8a64189e885'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '9d5bea961905...12f3878c7250a' == '9d5bea961905...12f3878c7250a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '9d5bea961905...12f3878c7250a' == '9d5bea961905...12f3878c7250a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
