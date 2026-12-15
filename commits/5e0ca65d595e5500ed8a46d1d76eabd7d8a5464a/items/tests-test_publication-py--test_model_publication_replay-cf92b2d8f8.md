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
L247 stored["published"] == revisions[published] → 'ba3e395e02c9...10fdb3e2f544f' == 'ba3e395e02c9...10fdb3e2f544f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba3e395e02c...0fdb3e2f544f'} == {'ba3e395e02c...0fdb3e2f544f'}
L246 stored["draft"] == revisions[draft] → '310ec42cdee0...84ff6e4f2017a' == '310ec42cdee0...84ff6e4f2017a'
L247 stored["published"] == revisions[published] → 'ba3e395e02c9...10fdb3e2f544f' == 'ba3e395e02c9...10fdb3e2f544f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba3e395e02c...0fdb3e2f544f'} == {'ba3e395e02c...0fdb3e2f544f'}
L246 stored["draft"] == revisions[draft] → '310ec42cdee0...84ff6e4f2017a' == '310ec42cdee0...84ff6e4f2017a'
L247 stored["published"] == revisions[published] → 'ba3e395e02c9...10fdb3e2f544f' == 'ba3e395e02c9...10fdb3e2f544f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ba3e395e02c...0fdb3e2f544f'} == {'ba3e395e02c...0fdb3e2f544f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '310ec42cdee0...84ff6e4f2017a' == '310ec42cdee0...84ff6e4f2017a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'310ec42cdee...0fdb3e2f544f'} == {'310ec42cdee...0fdb3e2f544f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → '88d40c32f913...eca26805367eb' == '88d40c32f913...eca26805367eb'
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → '88d40c32f913...eca26805367eb' == '88d40c32f913...eca26805367eb'
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → '5ef1293f6e21...dec86b7e0b685' == '5ef1293f6e21...dec86b7e0b685'
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → '5ef1293f6e21...dec86b7e0b685' == '5ef1293f6e21...dec86b7e0b685'
L247 stored["published"] == revisions[published] → '01f6594514ab...0cb8a9a8e9961' == '01f6594514ab...0cb8a9a8e9961'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...cb8a9a8e9961'} == {'01f6594514a...cb8a9a8e9961'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5ef1293f6e21...dec86b7e0b685' == '5ef1293f6e21...dec86b7e0b685'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'01f6594514a...ec86b7e0b685'} == {'01f6594514a...ec86b7e0b685'}
L246 stored["draft"] == revisions[draft] → 'e2b0b3b1bad0...1c121d64ad46d' == 'e2b0b3b1bad0...1c121d64ad46d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e2b0b3b1bad0...1c121d64ad46d' == 'e2b0b3b1bad0...1c121d64ad46d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8c71221e0892...1dbb68adda26d' == '8c71221e0892...1dbb68adda26d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8c71221e0892...1dbb68adda26d' == '8c71221e0892...1dbb68adda26d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
