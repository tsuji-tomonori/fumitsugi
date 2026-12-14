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
L247 stored["published"] == revisions[published] → '6c3cb347bf94...1878260500cb0' == '6c3cb347bf94...1878260500cb0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c3cb347bf9...878260500cb0'} == {'6c3cb347bf9...878260500cb0'}
L246 stored["draft"] == revisions[draft] → '89af32548df2...ad1e4cb6a305b' == '89af32548df2...ad1e4cb6a305b'
L247 stored["published"] == revisions[published] → '6c3cb347bf94...1878260500cb0' == '6c3cb347bf94...1878260500cb0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c3cb347bf9...878260500cb0'} == {'6c3cb347bf9...878260500cb0'}
L246 stored["draft"] == revisions[draft] → '89af32548df2...ad1e4cb6a305b' == '89af32548df2...ad1e4cb6a305b'
L247 stored["published"] == revisions[published] → '6c3cb347bf94...1878260500cb0' == '6c3cb347bf94...1878260500cb0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c3cb347bf9...878260500cb0'} == {'6c3cb347bf9...878260500cb0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '89af32548df2...ad1e4cb6a305b' == '89af32548df2...ad1e4cb6a305b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c3cb347bf9...d1e4cb6a305b'} == {'6c3cb347bf9...d1e4cb6a305b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → '8bea17b18bb0...e1af83af5f550' == '8bea17b18bb0...e1af83af5f550'
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → '8bea17b18bb0...e1af83af5f550' == '8bea17b18bb0...e1af83af5f550'
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → 'f77410467649...d5723e70a00d7' == 'f77410467649...d5723e70a00d7'
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → 'f77410467649...d5723e70a00d7' == 'f77410467649...d5723e70a00d7'
L247 stored["published"] == revisions[published] → '7a2a070e54ba...99b3b8fb5c093' == '7a2a070e54ba...99b3b8fb5c093'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...9b3b8fb5c093'} == {'7a2a070e54b...9b3b8fb5c093'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f77410467649...d5723e70a00d7' == 'f77410467649...d5723e70a00d7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7a2a070e54b...5723e70a00d7'} == {'7a2a070e54b...5723e70a00d7'}
L246 stored["draft"] == revisions[draft] → '8d4e15786961...f35eda7c6ae34' == '8d4e15786961...f35eda7c6ae34'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8d4e15786961...f35eda7c6ae34' == '8d4e15786961...f35eda7c6ae34'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1e96f2c19b5e...ef495c8b33c7b' == '1e96f2c19b5e...ef495c8b33c7b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1e96f2c19b5e...ef495c8b33c7b' == '1e96f2c19b5e...ef495c8b33c7b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
