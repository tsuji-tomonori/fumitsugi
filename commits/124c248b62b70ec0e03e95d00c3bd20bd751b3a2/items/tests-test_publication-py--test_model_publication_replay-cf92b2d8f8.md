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
L240 stored["published"] == revisions[published] → '2818b439f3cc...79925fea35f52' == '2818b439f3cc...79925fea35f52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2818b439f3c...9925fea35f52'} == {'2818b439f3c...9925fea35f52'}
L239 stored["draft"] == revisions[draft] → '8a9a3b4867c2...624f0866ca911' == '8a9a3b4867c2...624f0866ca911'
L240 stored["published"] == revisions[published] → '2818b439f3cc...79925fea35f52' == '2818b439f3cc...79925fea35f52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2818b439f3c...9925fea35f52'} == {'2818b439f3c...9925fea35f52'}
L239 stored["draft"] == revisions[draft] → '8a9a3b4867c2...624f0866ca911' == '8a9a3b4867c2...624f0866ca911'
L240 stored["published"] == revisions[published] → '2818b439f3cc...79925fea35f52' == '2818b439f3cc...79925fea35f52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2818b439f3c...9925fea35f52'} == {'2818b439f3c...9925fea35f52'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8a9a3b4867c2...624f0866ca911' == '8a9a3b4867c2...624f0866ca911'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2818b439f3c...24f0866ca911'} == {'2818b439f3c...24f0866ca911'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → '3ab2579edd40...c29d87faf84ef' == '3ab2579edd40...c29d87faf84ef'
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → '3ab2579edd40...c29d87faf84ef' == '3ab2579edd40...c29d87faf84ef'
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → 'ce9eb3726944...b5600e2ff3fb4' == 'ce9eb3726944...b5600e2ff3fb4'
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → 'ce9eb3726944...b5600e2ff3fb4' == 'ce9eb3726944...b5600e2ff3fb4'
L240 stored["published"] == revisions[published] → 'c0fbd4da55bb...c84ed0106ff38' == 'c0fbd4da55bb...c84ed0106ff38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...84ed0106ff38'} == {'c0fbd4da55b...84ed0106ff38'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ce9eb3726944...b5600e2ff3fb4' == 'ce9eb3726944...b5600e2ff3fb4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0fbd4da55b...5600e2ff3fb4'} == {'c0fbd4da55b...5600e2ff3fb4'}
L239 stored["draft"] == revisions[draft] → 'fa6a2bf38d2c...41aa4b1e39413' == 'fa6a2bf38d2c...41aa4b1e39413'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fa6a2bf38d2c...41aa4b1e39413' == 'fa6a2bf38d2c...41aa4b1e39413'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '062f3b2438d8...306b596dc17af' == '062f3b2438d8...306b596dc17af'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '062f3b2438d8...306b596dc17af' == '062f3b2438d8...306b596dc17af'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
