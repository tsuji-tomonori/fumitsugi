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
L247 stored["published"] == revisions[published] → '0a4236de669c...3f361670f38c4' == '0a4236de669c...3f361670f38c4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a4236de669...f361670f38c4'} == {'0a4236de669...f361670f38c4'}
L246 stored["draft"] == revisions[draft] → '7b1c7b536d75...0e8db1c158712' == '7b1c7b536d75...0e8db1c158712'
L247 stored["published"] == revisions[published] → '0a4236de669c...3f361670f38c4' == '0a4236de669c...3f361670f38c4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a4236de669...f361670f38c4'} == {'0a4236de669...f361670f38c4'}
L246 stored["draft"] == revisions[draft] → '7b1c7b536d75...0e8db1c158712' == '7b1c7b536d75...0e8db1c158712'
L247 stored["published"] == revisions[published] → '0a4236de669c...3f361670f38c4' == '0a4236de669c...3f361670f38c4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a4236de669...f361670f38c4'} == {'0a4236de669...f361670f38c4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7b1c7b536d75...0e8db1c158712' == '7b1c7b536d75...0e8db1c158712'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a4236de669...e8db1c158712'} == {'0a4236de669...e8db1c158712'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → 'bf110732c98c...90d11dcec4893' == 'bf110732c98c...90d11dcec4893'
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → 'bf110732c98c...90d11dcec4893' == 'bf110732c98c...90d11dcec4893'
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → '49369b96d2d0...6c7c5b6a1c8d3' == '49369b96d2d0...6c7c5b6a1c8d3'
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → '49369b96d2d0...6c7c5b6a1c8d3' == '49369b96d2d0...6c7c5b6a1c8d3'
L247 stored["published"] == revisions[published] → 'd7fd70836dc0...50a7b96e0a5bc' == 'd7fd70836dc0...50a7b96e0a5bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fd70836dc...0a7b96e0a5bc'} == {'d7fd70836dc...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '49369b96d2d0...6c7c5b6a1c8d3' == '49369b96d2d0...6c7c5b6a1c8d3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49369b96d2d...0a7b96e0a5bc'} == {'49369b96d2d...0a7b96e0a5bc'}
L246 stored["draft"] == revisions[draft] → '090c6e3e3e56...a1ee590826294' == '090c6e3e3e56...a1ee590826294'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '090c6e3e3e56...a1ee590826294' == '090c6e3e3e56...a1ee590826294'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1713366875e9...f380e5d2bca2d' == '1713366875e9...f380e5d2bca2d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1713366875e9...f380e5d2bca2d' == '1713366875e9...f380e5d2bca2d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
