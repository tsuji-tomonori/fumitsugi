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
L240 stored["published"] == revisions[published] → '25ca609a2266...bc93ae1e1ad3b' == '25ca609a2266...bc93ae1e1ad3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'25ca609a226...c93ae1e1ad3b'} == {'25ca609a226...c93ae1e1ad3b'}
L239 stored["draft"] == revisions[draft] → '0b9f5f688027...1a58dd1f6ea9a' == '0b9f5f688027...1a58dd1f6ea9a'
L240 stored["published"] == revisions[published] → '25ca609a2266...bc93ae1e1ad3b' == '25ca609a2266...bc93ae1e1ad3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'25ca609a226...c93ae1e1ad3b'} == {'25ca609a226...c93ae1e1ad3b'}
L239 stored["draft"] == revisions[draft] → '0b9f5f688027...1a58dd1f6ea9a' == '0b9f5f688027...1a58dd1f6ea9a'
L240 stored["published"] == revisions[published] → '25ca609a2266...bc93ae1e1ad3b' == '25ca609a2266...bc93ae1e1ad3b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'25ca609a226...c93ae1e1ad3b'} == {'25ca609a226...c93ae1e1ad3b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0b9f5f688027...1a58dd1f6ea9a' == '0b9f5f688027...1a58dd1f6ea9a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b9f5f68802...c93ae1e1ad3b'} == {'0b9f5f68802...c93ae1e1ad3b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → '6372ad11f185...86ec2bbf9b621' == '6372ad11f185...86ec2bbf9b621'
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → '6372ad11f185...86ec2bbf9b621' == '6372ad11f185...86ec2bbf9b621'
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → '4be3d9c242ae...62503a819899f' == '4be3d9c242ae...62503a819899f'
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → '4be3d9c242ae...62503a819899f' == '4be3d9c242ae...62503a819899f'
L240 stored["published"] == revisions[published] → '7fe3eb50a58f...ff8d0ad5b803b' == '7fe3eb50a58f...ff8d0ad5b803b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7fe3eb50a58...f8d0ad5b803b'} == {'7fe3eb50a58...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4be3d9c242ae...62503a819899f' == '4be3d9c242ae...62503a819899f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4be3d9c242a...f8d0ad5b803b'} == {'4be3d9c242a...f8d0ad5b803b'}
L239 stored["draft"] == revisions[draft] → 'a90c1295b7fa...994d2d2fcbe3b' == 'a90c1295b7fa...994d2d2fcbe3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a90c1295b7fa...994d2d2fcbe3b' == 'a90c1295b7fa...994d2d2fcbe3b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e8a908170c50...8d23272fcb070' == 'e8a908170c50...8d23272fcb070'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e8a908170c50...8d23272fcb070' == 'e8a908170c50...8d23272fcb070'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
