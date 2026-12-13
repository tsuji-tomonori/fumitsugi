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
L240 stored["published"] == revisions[published] → '9f45a857e1bc...fe03bcf3fbc50' == '9f45a857e1bc...fe03bcf3fbc50'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f45a857e1b...e03bcf3fbc50'} == {'9f45a857e1b...e03bcf3fbc50'}
L239 stored["draft"] == revisions[draft] → '805c71d7acbc...7a91c7989ea57' == '805c71d7acbc...7a91c7989ea57'
L240 stored["published"] == revisions[published] → '9f45a857e1bc...fe03bcf3fbc50' == '9f45a857e1bc...fe03bcf3fbc50'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f45a857e1b...e03bcf3fbc50'} == {'9f45a857e1b...e03bcf3fbc50'}
L239 stored["draft"] == revisions[draft] → '805c71d7acbc...7a91c7989ea57' == '805c71d7acbc...7a91c7989ea57'
L240 stored["published"] == revisions[published] → '9f45a857e1bc...fe03bcf3fbc50' == '9f45a857e1bc...fe03bcf3fbc50'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f45a857e1b...e03bcf3fbc50'} == {'9f45a857e1b...e03bcf3fbc50'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '805c71d7acbc...7a91c7989ea57' == '805c71d7acbc...7a91c7989ea57'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'805c71d7acb...e03bcf3fbc50'} == {'805c71d7acb...e03bcf3fbc50'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → '889ec9fa6a17...67ba336153ce5' == '889ec9fa6a17...67ba336153ce5'
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → '889ec9fa6a17...67ba336153ce5' == '889ec9fa6a17...67ba336153ce5'
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → 'fe42454fb542...3ef1ac967c31c' == 'fe42454fb542...3ef1ac967c31c'
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → 'fe42454fb542...3ef1ac967c31c' == 'fe42454fb542...3ef1ac967c31c'
L240 stored["published"] == revisions[published] → 'ea3f0d79b004...4d0389712d211' == 'ea3f0d79b004...4d0389712d211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...d0389712d211'} == {'ea3f0d79b00...d0389712d211'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fe42454fb542...3ef1ac967c31c' == 'fe42454fb542...3ef1ac967c31c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea3f0d79b00...ef1ac967c31c'} == {'ea3f0d79b00...ef1ac967c31c'}
L239 stored["draft"] == revisions[draft] → 'ae4fa346b1f8...a41c780bbcd5d' == 'ae4fa346b1f8...a41c780bbcd5d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ae4fa346b1f8...a41c780bbcd5d' == 'ae4fa346b1f8...a41c780bbcd5d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '86832beda41c...d4c2ab0c3fc3b' == '86832beda41c...d4c2ab0c3fc3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '86832beda41c...d4c2ab0c3fc3b' == '86832beda41c...d4c2ab0c3fc3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
