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
L247 stored["published"] == revisions[published] → '3c4d41fd422a...05b367c93a726' == '3c4d41fd422a...05b367c93a726'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c4d41fd422...5b367c93a726'} == {'3c4d41fd422...5b367c93a726'}
L246 stored["draft"] == revisions[draft] → '6fb32e46a4d3...2d79359db82ea' == '6fb32e46a4d3...2d79359db82ea'
L247 stored["published"] == revisions[published] → '3c4d41fd422a...05b367c93a726' == '3c4d41fd422a...05b367c93a726'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c4d41fd422...5b367c93a726'} == {'3c4d41fd422...5b367c93a726'}
L246 stored["draft"] == revisions[draft] → '6fb32e46a4d3...2d79359db82ea' == '6fb32e46a4d3...2d79359db82ea'
L247 stored["published"] == revisions[published] → '3c4d41fd422a...05b367c93a726' == '3c4d41fd422a...05b367c93a726'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c4d41fd422...5b367c93a726'} == {'3c4d41fd422...5b367c93a726'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6fb32e46a4d3...2d79359db82ea' == '6fb32e46a4d3...2d79359db82ea'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c4d41fd422...d79359db82ea'} == {'3c4d41fd422...d79359db82ea'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → 'c2ef7fce7960...d1f03cb71f9c4' == 'c2ef7fce7960...d1f03cb71f9c4'
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → 'c2ef7fce7960...d1f03cb71f9c4' == 'c2ef7fce7960...d1f03cb71f9c4'
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → '14eae742ee57...5a5290497aca5' == '14eae742ee57...5a5290497aca5'
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → '14eae742ee57...5a5290497aca5' == '14eae742ee57...5a5290497aca5'
L247 stored["published"] == revisions[published] → 'c6e2ed56b037...fbfad5e59028c' == 'c6e2ed56b037...fbfad5e59028c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6e2ed56b03...bfad5e59028c'} == {'c6e2ed56b03...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '14eae742ee57...5a5290497aca5' == '14eae742ee57...5a5290497aca5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14eae742ee5...bfad5e59028c'} == {'14eae742ee5...bfad5e59028c'}
L246 stored["draft"] == revisions[draft] → '2cb4a2f959e3...ce28243f8d30c' == '2cb4a2f959e3...ce28243f8d30c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2cb4a2f959e3...ce28243f8d30c' == '2cb4a2f959e3...ce28243f8d30c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '55fb6748553d...ea858e029ec3b' == '55fb6748553d...ea858e029ec3b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '55fb6748553d...ea858e029ec3b' == '55fb6748553d...ea858e029ec3b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
