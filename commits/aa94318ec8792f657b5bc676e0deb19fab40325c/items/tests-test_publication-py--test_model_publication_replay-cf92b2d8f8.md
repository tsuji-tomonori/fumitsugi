# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'bb9752393e16...e501056d97e25' == 'bb9752393e16...e501056d97e25'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb9752393e1...501056d97e25'} == {'bb9752393e1...501056d97e25'}
L201 stored["draft"] == revisions[draft] → 'cb4fe612a2c6...5fa7e098b0f48' == 'cb4fe612a2c6...5fa7e098b0f48'
L202 stored["published"] == revisions[published] → 'bb9752393e16...e501056d97e25' == 'bb9752393e16...e501056d97e25'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb9752393e1...501056d97e25'} == {'bb9752393e1...501056d97e25'}
L201 stored["draft"] == revisions[draft] → 'cb4fe612a2c6...5fa7e098b0f48' == 'cb4fe612a2c6...5fa7e098b0f48'
L202 stored["published"] == revisions[published] → 'bb9752393e16...e501056d97e25' == 'bb9752393e16...e501056d97e25'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb9752393e1...501056d97e25'} == {'bb9752393e1...501056d97e25'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'cb4fe612a2c6...5fa7e098b0f48' == 'cb4fe612a2c6...5fa7e098b0f48'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb9752393e1...fa7e098b0f48'} == {'bb9752393e1...fa7e098b0f48'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → 'cd7ef8b38789...a6e2c507be6f9' == 'cd7ef8b38789...a6e2c507be6f9'
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → 'cd7ef8b38789...a6e2c507be6f9' == 'cd7ef8b38789...a6e2c507be6f9'
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → 'd47d594c72d9...ff5a18464350b' == 'd47d594c72d9...ff5a18464350b'
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → 'd47d594c72d9...ff5a18464350b' == 'd47d594c72d9...ff5a18464350b'
L202 stored["published"] == revisions[published] → '65975b6bbf59...b5d89cf5b502b' == '65975b6bbf59...b5d89cf5b502b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...5d89cf5b502b'} == {'65975b6bbf5...5d89cf5b502b'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'd47d594c72d9...ff5a18464350b' == 'd47d594c72d9...ff5a18464350b'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65975b6bbf5...f5a18464350b'} == {'65975b6bbf5...f5a18464350b'}
L201 stored["draft"] == revisions[draft] → 'dcf31bc7c6c3...f1683d37a1f5b' == 'dcf31bc7c6c3...f1683d37a1f5b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'dcf31bc7c6c3...f1683d37a1f5b' == 'dcf31bc7c6c3...f1683d37a1f5b'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'f1091f08428a...e642cf513c18a' == 'f1091f08428a...e642cf513c18a'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → 'f1091f08428a...e642cf513c18a' == 'f1091f08428a...e642cf513c18a'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
