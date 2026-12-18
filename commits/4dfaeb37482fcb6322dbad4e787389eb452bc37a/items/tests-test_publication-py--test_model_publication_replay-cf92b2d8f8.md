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
L247 stored["published"] == revisions[published] → 'ba015bca3d57...d3eb303ee9cb5' == 'ba015bca3d57...d3eb303ee9cb5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba015bca3d5...3eb303ee9cb5'} == {'ba015bca3d5...3eb303ee9cb5'}
L246 stored["draft"] == revisions[draft] → 'f2c8165b5668...244fa35b4b796' == 'f2c8165b5668...244fa35b4b796'
L247 stored["published"] == revisions[published] → 'ba015bca3d57...d3eb303ee9cb5' == 'ba015bca3d57...d3eb303ee9cb5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba015bca3d5...3eb303ee9cb5'} == {'ba015bca3d5...3eb303ee9cb5'}
L246 stored["draft"] == revisions[draft] → 'f2c8165b5668...244fa35b4b796' == 'f2c8165b5668...244fa35b4b796'
L247 stored["published"] == revisions[published] → 'ba015bca3d57...d3eb303ee9cb5' == 'ba015bca3d57...d3eb303ee9cb5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba015bca3d5...3eb303ee9cb5'} == {'ba015bca3d5...3eb303ee9cb5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f2c8165b5668...244fa35b4b796' == 'f2c8165b5668...244fa35b4b796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba015bca3d5...44fa35b4b796'} == {'ba015bca3d5...44fa35b4b796'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → 'e2d724ea95ee...b2d7887d6d246' == 'e2d724ea95ee...b2d7887d6d246'
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → 'e2d724ea95ee...b2d7887d6d246' == 'e2d724ea95ee...b2d7887d6d246'
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → '905229e71b1a...e3b49e3cd7918' == '905229e71b1a...e3b49e3cd7918'
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → '905229e71b1a...e3b49e3cd7918' == '905229e71b1a...e3b49e3cd7918'
L247 stored["published"] == revisions[published] → 'a1e0f5200d6b...839bd1280136e' == 'a1e0f5200d6b...839bd1280136e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1e0f5200d6...39bd1280136e'} == {'a1e0f5200d6...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '905229e71b1a...e3b49e3cd7918' == '905229e71b1a...e3b49e3cd7918'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'905229e71b1...39bd1280136e'} == {'905229e71b1...39bd1280136e'}
L246 stored["draft"] == revisions[draft] → 'a32e2492ea9a...5c2ebccec5a6e' == 'a32e2492ea9a...5c2ebccec5a6e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a32e2492ea9a...5c2ebccec5a6e' == 'a32e2492ea9a...5c2ebccec5a6e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'aa564a039b02...6cec92ccc0e5d' == 'aa564a039b02...6cec92ccc0e5d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'aa564a039b02...6cec92ccc0e5d' == 'aa564a039b02...6cec92ccc0e5d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
