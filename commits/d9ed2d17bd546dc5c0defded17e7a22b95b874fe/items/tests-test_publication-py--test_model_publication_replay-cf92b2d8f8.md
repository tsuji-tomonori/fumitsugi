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
L247 stored["published"] == revisions[published] → '5651472dfce5...5528b47f50749' == '5651472dfce5...5528b47f50749'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5651472dfce...528b47f50749'} == {'5651472dfce...528b47f50749'}
L246 stored["draft"] == revisions[draft] → 'f56a131e6f98...6ff0ae5e8510a' == 'f56a131e6f98...6ff0ae5e8510a'
L247 stored["published"] == revisions[published] → '5651472dfce5...5528b47f50749' == '5651472dfce5...5528b47f50749'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5651472dfce...528b47f50749'} == {'5651472dfce...528b47f50749'}
L246 stored["draft"] == revisions[draft] → 'f56a131e6f98...6ff0ae5e8510a' == 'f56a131e6f98...6ff0ae5e8510a'
L247 stored["published"] == revisions[published] → '5651472dfce5...5528b47f50749' == '5651472dfce5...5528b47f50749'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5651472dfce...528b47f50749'} == {'5651472dfce...528b47f50749'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f56a131e6f98...6ff0ae5e8510a' == 'f56a131e6f98...6ff0ae5e8510a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5651472dfce...ff0ae5e8510a'} == {'5651472dfce...ff0ae5e8510a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → '466edb4f7f3a...ca9f25fd6b246' == '466edb4f7f3a...ca9f25fd6b246'
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → '466edb4f7f3a...ca9f25fd6b246' == '466edb4f7f3a...ca9f25fd6b246'
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → '0fe85cf561e9...d9bd2a4d8c697' == '0fe85cf561e9...d9bd2a4d8c697'
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → '0fe85cf561e9...d9bd2a4d8c697' == '0fe85cf561e9...d9bd2a4d8c697'
L247 stored["published"] == revisions[published] → '7ca11a453ec9...809e46f40acde' == '7ca11a453ec9...809e46f40acde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ca11a453ec...09e46f40acde'} == {'7ca11a453ec...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0fe85cf561e9...d9bd2a4d8c697' == '0fe85cf561e9...d9bd2a4d8c697'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0fe85cf561e...09e46f40acde'} == {'0fe85cf561e...09e46f40acde'}
L246 stored["draft"] == revisions[draft] → '30cc0f114f87...1c0fcf1dd47c3' == '30cc0f114f87...1c0fcf1dd47c3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '30cc0f114f87...1c0fcf1dd47c3' == '30cc0f114f87...1c0fcf1dd47c3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3097e402ca0d...d35a37af2d722' == '3097e402ca0d...d35a37af2d722'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3097e402ca0d...d35a37af2d722' == '3097e402ca0d...d35a37af2d722'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
