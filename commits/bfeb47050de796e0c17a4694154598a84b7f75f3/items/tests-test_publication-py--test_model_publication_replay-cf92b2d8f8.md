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
L240 stored["published"] == revisions[published] → '80f8d95a9882...5cae35656b9ae' == '80f8d95a9882...5cae35656b9ae'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'80f8d95a988...cae35656b9ae'} == {'80f8d95a988...cae35656b9ae'}
L239 stored["draft"] == revisions[draft] → '46b754ec1e0b...a4e30211531a7' == '46b754ec1e0b...a4e30211531a7'
L240 stored["published"] == revisions[published] → '80f8d95a9882...5cae35656b9ae' == '80f8d95a9882...5cae35656b9ae'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'80f8d95a988...cae35656b9ae'} == {'80f8d95a988...cae35656b9ae'}
L239 stored["draft"] == revisions[draft] → '46b754ec1e0b...a4e30211531a7' == '46b754ec1e0b...a4e30211531a7'
L240 stored["published"] == revisions[published] → '80f8d95a9882...5cae35656b9ae' == '80f8d95a9882...5cae35656b9ae'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'80f8d95a988...cae35656b9ae'} == {'80f8d95a988...cae35656b9ae'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '46b754ec1e0b...a4e30211531a7' == '46b754ec1e0b...a4e30211531a7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'46b754ec1e0...cae35656b9ae'} == {'46b754ec1e0...cae35656b9ae'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → '120e916a9db7...00f1ac8bd9381' == '120e916a9db7...00f1ac8bd9381'
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → '120e916a9db7...00f1ac8bd9381' == '120e916a9db7...00f1ac8bd9381'
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → '39c36aab80a9...12ae8954661a8' == '39c36aab80a9...12ae8954661a8'
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → '39c36aab80a9...12ae8954661a8' == '39c36aab80a9...12ae8954661a8'
L240 stored["published"] == revisions[published] → '759c7ca92e82...c34d9ad129484' == '759c7ca92e82...c34d9ad129484'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'759c7ca92e8...34d9ad129484'} == {'759c7ca92e8...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '39c36aab80a9...12ae8954661a8' == '39c36aab80a9...12ae8954661a8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'39c36aab80a...34d9ad129484'} == {'39c36aab80a...34d9ad129484'}
L239 stored["draft"] == revisions[draft] → '3c974cf1d1a7...2cd7c76e57607' == '3c974cf1d1a7...2cd7c76e57607'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3c974cf1d1a7...2cd7c76e57607' == '3c974cf1d1a7...2cd7c76e57607'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fd27742f7933...c026dd32d3c00' == 'fd27742f7933...c026dd32d3c00'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fd27742f7933...c026dd32d3c00' == 'fd27742f7933...c026dd32d3c00'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
