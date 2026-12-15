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
L247 stored["published"] == revisions[published] → 'a322361595c4...fed2f3a59effc' == 'a322361595c4...fed2f3a59effc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a322361595c...ed2f3a59effc'} == {'a322361595c...ed2f3a59effc'}
L246 stored["draft"] == revisions[draft] → 'e0ad885082c6...75cc0b82ece5c' == 'e0ad885082c6...75cc0b82ece5c'
L247 stored["published"] == revisions[published] → 'a322361595c4...fed2f3a59effc' == 'a322361595c4...fed2f3a59effc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a322361595c...ed2f3a59effc'} == {'a322361595c...ed2f3a59effc'}
L246 stored["draft"] == revisions[draft] → 'e0ad885082c6...75cc0b82ece5c' == 'e0ad885082c6...75cc0b82ece5c'
L247 stored["published"] == revisions[published] → 'a322361595c4...fed2f3a59effc' == 'a322361595c4...fed2f3a59effc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a322361595c...ed2f3a59effc'} == {'a322361595c...ed2f3a59effc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e0ad885082c6...75cc0b82ece5c' == 'e0ad885082c6...75cc0b82ece5c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a322361595c...5cc0b82ece5c'} == {'a322361595c...5cc0b82ece5c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → 'b9cf518ce624...f5574dbac327f' == 'b9cf518ce624...f5574dbac327f'
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → 'b9cf518ce624...f5574dbac327f' == 'b9cf518ce624...f5574dbac327f'
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → 'd07ce4270fea...dfca1711f9481' == 'd07ce4270fea...dfca1711f9481'
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → 'd07ce4270fea...dfca1711f9481' == 'd07ce4270fea...dfca1711f9481'
L247 stored["published"] == revisions[published] → 'eee77c40937a...1aa9d031a61e6' == 'eee77c40937a...1aa9d031a61e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eee77c40937...aa9d031a61e6'} == {'eee77c40937...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd07ce4270fea...dfca1711f9481' == 'd07ce4270fea...dfca1711f9481'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d07ce4270fe...aa9d031a61e6'} == {'d07ce4270fe...aa9d031a61e6'}
L246 stored["draft"] == revisions[draft] → 'a3a87af54e61...759616f72a69e' == 'a3a87af54e61...759616f72a69e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a3a87af54e61...759616f72a69e' == 'a3a87af54e61...759616f72a69e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8555b72e134e...30480f7c32117' == '8555b72e134e...30480f7c32117'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8555b72e134e...30480f7c32117' == '8555b72e134e...30480f7c32117'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
