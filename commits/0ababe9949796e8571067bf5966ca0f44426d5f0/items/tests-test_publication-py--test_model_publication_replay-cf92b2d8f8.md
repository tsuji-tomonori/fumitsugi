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
L247 stored["published"] == revisions[published] → '3e963482ec5c...57905cdb3d8c5' == '3e963482ec5c...57905cdb3d8c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e963482ec5...7905cdb3d8c5'} == {'3e963482ec5...7905cdb3d8c5'}
L246 stored["draft"] == revisions[draft] → '5b1d36f84249...42d9c0a50fd70' == '5b1d36f84249...42d9c0a50fd70'
L247 stored["published"] == revisions[published] → '3e963482ec5c...57905cdb3d8c5' == '3e963482ec5c...57905cdb3d8c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e963482ec5...7905cdb3d8c5'} == {'3e963482ec5...7905cdb3d8c5'}
L246 stored["draft"] == revisions[draft] → '5b1d36f84249...42d9c0a50fd70' == '5b1d36f84249...42d9c0a50fd70'
L247 stored["published"] == revisions[published] → '3e963482ec5c...57905cdb3d8c5' == '3e963482ec5c...57905cdb3d8c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e963482ec5...7905cdb3d8c5'} == {'3e963482ec5...7905cdb3d8c5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5b1d36f84249...42d9c0a50fd70' == '5b1d36f84249...42d9c0a50fd70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e963482ec5...2d9c0a50fd70'} == {'3e963482ec5...2d9c0a50fd70'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → 'dfd2526197b8...31dc1cfa643ae' == 'dfd2526197b8...31dc1cfa643ae'
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → 'dfd2526197b8...31dc1cfa643ae' == 'dfd2526197b8...31dc1cfa643ae'
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → 'd30f7873e74d...28c0bcb7e81d0' == 'd30f7873e74d...28c0bcb7e81d0'
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → 'd30f7873e74d...28c0bcb7e81d0' == 'd30f7873e74d...28c0bcb7e81d0'
L247 stored["published"] == revisions[published] → '32c00b1d1ecf...5748f12c4f65b' == '32c00b1d1ecf...5748f12c4f65b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...748f12c4f65b'} == {'32c00b1d1ec...748f12c4f65b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd30f7873e74d...28c0bcb7e81d0' == 'd30f7873e74d...28c0bcb7e81d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'32c00b1d1ec...8c0bcb7e81d0'} == {'32c00b1d1ec...8c0bcb7e81d0'}
L246 stored["draft"] == revisions[draft] → '441158fe3680...5cd16e9e96534' == '441158fe3680...5cd16e9e96534'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '441158fe3680...5cd16e9e96534' == '441158fe3680...5cd16e9e96534'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fe53a01ab2aa...3082c2eadff03' == 'fe53a01ab2aa...3082c2eadff03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fe53a01ab2aa...3082c2eadff03' == 'fe53a01ab2aa...3082c2eadff03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
