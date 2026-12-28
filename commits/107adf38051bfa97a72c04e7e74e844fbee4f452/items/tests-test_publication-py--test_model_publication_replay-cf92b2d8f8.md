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
L247 stored["published"] == revisions[published] → 'caceafd0aee7...dc07951332f8a' == 'caceafd0aee7...dc07951332f8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'caceafd0aee...c07951332f8a'} == {'caceafd0aee...c07951332f8a'}
L246 stored["draft"] == revisions[draft] → '34961029d4f1...ab3bde0bd8873' == '34961029d4f1...ab3bde0bd8873'
L247 stored["published"] == revisions[published] → 'caceafd0aee7...dc07951332f8a' == 'caceafd0aee7...dc07951332f8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'caceafd0aee...c07951332f8a'} == {'caceafd0aee...c07951332f8a'}
L246 stored["draft"] == revisions[draft] → '34961029d4f1...ab3bde0bd8873' == '34961029d4f1...ab3bde0bd8873'
L247 stored["published"] == revisions[published] → 'caceafd0aee7...dc07951332f8a' == 'caceafd0aee7...dc07951332f8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'caceafd0aee...c07951332f8a'} == {'caceafd0aee...c07951332f8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '34961029d4f1...ab3bde0bd8873' == '34961029d4f1...ab3bde0bd8873'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'34961029d4f...c07951332f8a'} == {'34961029d4f...c07951332f8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → '7b826beec4bf...afcce2938741c' == '7b826beec4bf...afcce2938741c'
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → '7b826beec4bf...afcce2938741c' == '7b826beec4bf...afcce2938741c'
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → '53c5c6c737ca...d81632b8d6bde' == '53c5c6c737ca...d81632b8d6bde'
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → '53c5c6c737ca...d81632b8d6bde' == '53c5c6c737ca...d81632b8d6bde'
L247 stored["published"] == revisions[published] → 'cba1004563d2...be602b413195f' == 'cba1004563d2...be602b413195f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cba1004563d...e602b413195f'} == {'cba1004563d...e602b413195f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '53c5c6c737ca...d81632b8d6bde' == '53c5c6c737ca...d81632b8d6bde'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53c5c6c737c...e602b413195f'} == {'53c5c6c737c...e602b413195f'}
L246 stored["draft"] == revisions[draft] → '8fb249618674...10655b317bcf0' == '8fb249618674...10655b317bcf0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8fb249618674...10655b317bcf0' == '8fb249618674...10655b317bcf0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3b6e3ced9a6a...20ac2bf8346c1' == '3b6e3ced9a6a...20ac2bf8346c1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3b6e3ced9a6a...20ac2bf8346c1' == '3b6e3ced9a6a...20ac2bf8346c1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
