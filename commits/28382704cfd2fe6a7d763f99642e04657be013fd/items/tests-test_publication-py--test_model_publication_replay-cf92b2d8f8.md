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
L247 stored["published"] == revisions[published] → '5473ab1fad40...99a326a040ee1' == '5473ab1fad40...99a326a040ee1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5473ab1fad4...9a326a040ee1'} == {'5473ab1fad4...9a326a040ee1'}
L246 stored["draft"] == revisions[draft] → 'd5b015973619...3f3600fbed6ff' == 'd5b015973619...3f3600fbed6ff'
L247 stored["published"] == revisions[published] → '5473ab1fad40...99a326a040ee1' == '5473ab1fad40...99a326a040ee1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5473ab1fad4...9a326a040ee1'} == {'5473ab1fad4...9a326a040ee1'}
L246 stored["draft"] == revisions[draft] → 'd5b015973619...3f3600fbed6ff' == 'd5b015973619...3f3600fbed6ff'
L247 stored["published"] == revisions[published] → '5473ab1fad40...99a326a040ee1' == '5473ab1fad40...99a326a040ee1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5473ab1fad4...9a326a040ee1'} == {'5473ab1fad4...9a326a040ee1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd5b015973619...3f3600fbed6ff' == 'd5b015973619...3f3600fbed6ff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5473ab1fad4...f3600fbed6ff'} == {'5473ab1fad4...f3600fbed6ff'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → 'aa92cb481c7e...83aec59463ebe' == 'aa92cb481c7e...83aec59463ebe'
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → 'aa92cb481c7e...83aec59463ebe' == 'aa92cb481c7e...83aec59463ebe'
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → 'c5581fcd8ada...2c4e82583a6d6' == 'c5581fcd8ada...2c4e82583a6d6'
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → 'c5581fcd8ada...2c4e82583a6d6' == 'c5581fcd8ada...2c4e82583a6d6'
L247 stored["published"] == revisions[published] → '4f97158d0cf9...dc534a86c0b44' == '4f97158d0cf9...dc534a86c0b44'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c534a86c0b44'} == {'4f97158d0cf...c534a86c0b44'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c5581fcd8ada...2c4e82583a6d6' == 'c5581fcd8ada...2c4e82583a6d6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f97158d0cf...c4e82583a6d6'} == {'4f97158d0cf...c4e82583a6d6'}
L246 stored["draft"] == revisions[draft] → 'a478f49aa22f...0bf0181f7f990' == 'a478f49aa22f...0bf0181f7f990'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a478f49aa22f...0bf0181f7f990' == 'a478f49aa22f...0bf0181f7f990'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '773ad88d11a5...4298277249bfa' == '773ad88d11a5...4298277249bfa'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '773ad88d11a5...4298277249bfa' == '773ad88d11a5...4298277249bfa'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
