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
L247 stored["published"] == revisions[published] → '9db67ff7b520...25939d58ccdbc' == '9db67ff7b520...25939d58ccdbc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9db67ff7b52...5939d58ccdbc'} == {'9db67ff7b52...5939d58ccdbc'}
L246 stored["draft"] == revisions[draft] → 'e434e3469a59...74f9c2179684b' == 'e434e3469a59...74f9c2179684b'
L247 stored["published"] == revisions[published] → '9db67ff7b520...25939d58ccdbc' == '9db67ff7b520...25939d58ccdbc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9db67ff7b52...5939d58ccdbc'} == {'9db67ff7b52...5939d58ccdbc'}
L246 stored["draft"] == revisions[draft] → 'e434e3469a59...74f9c2179684b' == 'e434e3469a59...74f9c2179684b'
L247 stored["published"] == revisions[published] → '9db67ff7b520...25939d58ccdbc' == '9db67ff7b520...25939d58ccdbc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9db67ff7b52...5939d58ccdbc'} == {'9db67ff7b52...5939d58ccdbc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e434e3469a59...74f9c2179684b' == 'e434e3469a59...74f9c2179684b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9db67ff7b52...4f9c2179684b'} == {'9db67ff7b52...4f9c2179684b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → '7674edd1a217...6628a42ffa917' == '7674edd1a217...6628a42ffa917'
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → '7674edd1a217...6628a42ffa917' == '7674edd1a217...6628a42ffa917'
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → 'ec65ebd4369a...c61e1ea68bcbc' == 'ec65ebd4369a...c61e1ea68bcbc'
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → 'ec65ebd4369a...c61e1ea68bcbc' == 'ec65ebd4369a...c61e1ea68bcbc'
L247 stored["published"] == revisions[published] → '33ab34994f22...bfb6d7225f53f' == '33ab34994f22...bfb6d7225f53f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...fb6d7225f53f'} == {'33ab34994f2...fb6d7225f53f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec65ebd4369a...c61e1ea68bcbc' == 'ec65ebd4369a...c61e1ea68bcbc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33ab34994f2...61e1ea68bcbc'} == {'33ab34994f2...61e1ea68bcbc'}
L246 stored["draft"] == revisions[draft] → '5d7d8c6a731f...df9086db7014e' == '5d7d8c6a731f...df9086db7014e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5d7d8c6a731f...df9086db7014e' == '5d7d8c6a731f...df9086db7014e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1200095760fa...0975f619812af' == '1200095760fa...0975f619812af'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1200095760fa...0975f619812af' == '1200095760fa...0975f619812af'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
