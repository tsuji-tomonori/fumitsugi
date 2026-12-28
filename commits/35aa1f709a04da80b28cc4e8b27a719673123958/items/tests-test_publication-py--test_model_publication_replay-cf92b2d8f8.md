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
L247 stored["published"] == revisions[published] → 'c33e0e9d797f...2e60ce3a74902' == 'c33e0e9d797f...2e60ce3a74902'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c33e0e9d797...e60ce3a74902'} == {'c33e0e9d797...e60ce3a74902'}
L246 stored["draft"] == revisions[draft] → '528d8ee1317b...d42793f8ea255' == '528d8ee1317b...d42793f8ea255'
L247 stored["published"] == revisions[published] → 'c33e0e9d797f...2e60ce3a74902' == 'c33e0e9d797f...2e60ce3a74902'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c33e0e9d797...e60ce3a74902'} == {'c33e0e9d797...e60ce3a74902'}
L246 stored["draft"] == revisions[draft] → '528d8ee1317b...d42793f8ea255' == '528d8ee1317b...d42793f8ea255'
L247 stored["published"] == revisions[published] → 'c33e0e9d797f...2e60ce3a74902' == 'c33e0e9d797f...2e60ce3a74902'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c33e0e9d797...e60ce3a74902'} == {'c33e0e9d797...e60ce3a74902'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '528d8ee1317b...d42793f8ea255' == '528d8ee1317b...d42793f8ea255'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'528d8ee1317...e60ce3a74902'} == {'528d8ee1317...e60ce3a74902'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → '2e3e5f20e524...29ecc534ed738' == '2e3e5f20e524...29ecc534ed738'
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → '2e3e5f20e524...29ecc534ed738' == '2e3e5f20e524...29ecc534ed738'
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → '5999c565de62...b9cc164fba1f5' == '5999c565de62...b9cc164fba1f5'
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → '5999c565de62...b9cc164fba1f5' == '5999c565de62...b9cc164fba1f5'
L247 stored["published"] == revisions[published] → '462ce35c5a40...913627a8f19e4' == '462ce35c5a40...913627a8f19e4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...13627a8f19e4'} == {'462ce35c5a4...13627a8f19e4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5999c565de62...b9cc164fba1f5' == '5999c565de62...b9cc164fba1f5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'462ce35c5a4...9cc164fba1f5'} == {'462ce35c5a4...9cc164fba1f5'}
L246 stored["draft"] == revisions[draft] → 'a84a9285c3a7...3cb3cd8d5b6ae' == 'a84a9285c3a7...3cb3cd8d5b6ae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a84a9285c3a7...3cb3cd8d5b6ae' == 'a84a9285c3a7...3cb3cd8d5b6ae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '52a3c9dd9287...e3d5a2845a607' == '52a3c9dd9287...e3d5a2845a607'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '52a3c9dd9287...e3d5a2845a607' == '52a3c9dd9287...e3d5a2845a607'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
