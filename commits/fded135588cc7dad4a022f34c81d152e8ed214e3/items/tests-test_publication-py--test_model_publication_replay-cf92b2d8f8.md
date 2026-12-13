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
L240 stored["published"] == revisions[published] → '0e7c0b072759...fe0d8fda80f9b' == '0e7c0b072759...fe0d8fda80f9b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e7c0b07275...e0d8fda80f9b'} == {'0e7c0b07275...e0d8fda80f9b'}
L239 stored["draft"] == revisions[draft] → '07204458c9f6...2c3df71d6c8f7' == '07204458c9f6...2c3df71d6c8f7'
L240 stored["published"] == revisions[published] → '0e7c0b072759...fe0d8fda80f9b' == '0e7c0b072759...fe0d8fda80f9b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e7c0b07275...e0d8fda80f9b'} == {'0e7c0b07275...e0d8fda80f9b'}
L239 stored["draft"] == revisions[draft] → '07204458c9f6...2c3df71d6c8f7' == '07204458c9f6...2c3df71d6c8f7'
L240 stored["published"] == revisions[published] → '0e7c0b072759...fe0d8fda80f9b' == '0e7c0b072759...fe0d8fda80f9b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e7c0b07275...e0d8fda80f9b'} == {'0e7c0b07275...e0d8fda80f9b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '07204458c9f6...2c3df71d6c8f7' == '07204458c9f6...2c3df71d6c8f7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'07204458c9f...e0d8fda80f9b'} == {'07204458c9f...e0d8fda80f9b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → '6fff99b4a7a6...bb53521043f31' == '6fff99b4a7a6...bb53521043f31'
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → '6fff99b4a7a6...bb53521043f31' == '6fff99b4a7a6...bb53521043f31'
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → '70e17e477d59...5954e0f58e2fb' == '70e17e477d59...5954e0f58e2fb'
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → '70e17e477d59...5954e0f58e2fb' == '70e17e477d59...5954e0f58e2fb'
L240 stored["published"] == revisions[published] → 'ae93d16b2963...bfecde5b33b22' == 'ae93d16b2963...bfecde5b33b22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae93d16b296...fecde5b33b22'} == {'ae93d16b296...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '70e17e477d59...5954e0f58e2fb' == '70e17e477d59...5954e0f58e2fb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'70e17e477d5...fecde5b33b22'} == {'70e17e477d5...fecde5b33b22'}
L239 stored["draft"] == revisions[draft] → 'ec56dbd3d7d5...d082a36d4edbf' == 'ec56dbd3d7d5...d082a36d4edbf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ec56dbd3d7d5...d082a36d4edbf' == 'ec56dbd3d7d5...d082a36d4edbf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5959f0f1567b...7070cc284f5f3' == '5959f0f1567b...7070cc284f5f3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5959f0f1567b...7070cc284f5f3' == '5959f0f1567b...7070cc284f5f3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
