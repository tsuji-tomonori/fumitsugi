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
L247 stored["published"] == revisions[published] → '7dc0114401c2...06dc515a63d7b' == '7dc0114401c2...06dc515a63d7b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7dc0114401c...6dc515a63d7b'} == {'7dc0114401c...6dc515a63d7b'}
L246 stored["draft"] == revisions[draft] → 'a0a600d80982...4101f00281b4d' == 'a0a600d80982...4101f00281b4d'
L247 stored["published"] == revisions[published] → '7dc0114401c2...06dc515a63d7b' == '7dc0114401c2...06dc515a63d7b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7dc0114401c...6dc515a63d7b'} == {'7dc0114401c...6dc515a63d7b'}
L246 stored["draft"] == revisions[draft] → 'a0a600d80982...4101f00281b4d' == 'a0a600d80982...4101f00281b4d'
L247 stored["published"] == revisions[published] → '7dc0114401c2...06dc515a63d7b' == '7dc0114401c2...06dc515a63d7b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7dc0114401c...6dc515a63d7b'} == {'7dc0114401c...6dc515a63d7b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a0a600d80982...4101f00281b4d' == 'a0a600d80982...4101f00281b4d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7dc0114401c...101f00281b4d'} == {'7dc0114401c...101f00281b4d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → '8482ae1a1d58...35245bb6cf2a6' == '8482ae1a1d58...35245bb6cf2a6'
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → '8482ae1a1d58...35245bb6cf2a6' == '8482ae1a1d58...35245bb6cf2a6'
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → 'dea5289ec873...f38ed7709badd' == 'dea5289ec873...f38ed7709badd'
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → 'dea5289ec873...f38ed7709badd' == 'dea5289ec873...f38ed7709badd'
L247 stored["published"] == revisions[published] → 'fd0c8bff1aa9...8979db2e24609' == 'fd0c8bff1aa9...8979db2e24609'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fd0c8bff1aa...979db2e24609'} == {'fd0c8bff1aa...979db2e24609'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dea5289ec873...f38ed7709badd' == 'dea5289ec873...f38ed7709badd'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dea5289ec87...979db2e24609'} == {'dea5289ec87...979db2e24609'}
L246 stored["draft"] == revisions[draft] → 'a5f8229ddc64...fbcdd8bde04fe' == 'a5f8229ddc64...fbcdd8bde04fe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a5f8229ddc64...fbcdd8bde04fe' == 'a5f8229ddc64...fbcdd8bde04fe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f0c55d73b770...c8e521bdda14b' == 'f0c55d73b770...c8e521bdda14b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f0c55d73b770...c8e521bdda14b' == 'f0c55d73b770...c8e521bdda14b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
