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
L240 stored["published"] == revisions[published] → '78d12343aab0...1c8ea2da6dcb2' == '78d12343aab0...1c8ea2da6dcb2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78d12343aab...c8ea2da6dcb2'} == {'78d12343aab...c8ea2da6dcb2'}
L239 stored["draft"] == revisions[draft] → 'a9da6b3cccf6...c3e32beeaf91f' == 'a9da6b3cccf6...c3e32beeaf91f'
L240 stored["published"] == revisions[published] → '78d12343aab0...1c8ea2da6dcb2' == '78d12343aab0...1c8ea2da6dcb2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78d12343aab...c8ea2da6dcb2'} == {'78d12343aab...c8ea2da6dcb2'}
L239 stored["draft"] == revisions[draft] → 'a9da6b3cccf6...c3e32beeaf91f' == 'a9da6b3cccf6...c3e32beeaf91f'
L240 stored["published"] == revisions[published] → '78d12343aab0...1c8ea2da6dcb2' == '78d12343aab0...1c8ea2da6dcb2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78d12343aab...c8ea2da6dcb2'} == {'78d12343aab...c8ea2da6dcb2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a9da6b3cccf6...c3e32beeaf91f' == 'a9da6b3cccf6...c3e32beeaf91f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78d12343aab...3e32beeaf91f'} == {'78d12343aab...3e32beeaf91f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → '8d70fc38b926...55d87a46c2d28' == '8d70fc38b926...55d87a46c2d28'
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → '8d70fc38b926...55d87a46c2d28' == '8d70fc38b926...55d87a46c2d28'
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → '664bc293f51a...3488bfeb9bd4b' == '664bc293f51a...3488bfeb9bd4b'
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → '664bc293f51a...3488bfeb9bd4b' == '664bc293f51a...3488bfeb9bd4b'
L240 stored["published"] == revisions[published] → '378ffa4f3265...594ec397ebf5c' == '378ffa4f3265...594ec397ebf5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...94ec397ebf5c'} == {'378ffa4f326...94ec397ebf5c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '664bc293f51a...3488bfeb9bd4b' == '664bc293f51a...3488bfeb9bd4b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'378ffa4f326...488bfeb9bd4b'} == {'378ffa4f326...488bfeb9bd4b'}
L239 stored["draft"] == revisions[draft] → 'ecc151c56d4d...5e5b82131c131' == 'ecc151c56d4d...5e5b82131c131'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ecc151c56d4d...5e5b82131c131' == 'ecc151c56d4d...5e5b82131c131'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5c8e01bed533...237fc15cad62c' == '5c8e01bed533...237fc15cad62c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5c8e01bed533...237fc15cad62c' == '5c8e01bed533...237fc15cad62c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
