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
L240 stored["published"] == revisions[published] → '3716cfb809b6...4c6b37336dc4b' == '3716cfb809b6...4c6b37336dc4b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3716cfb809b...c6b37336dc4b'} == {'3716cfb809b...c6b37336dc4b'}
L239 stored["draft"] == revisions[draft] → 'ab74cc0a1094...585fed83d47d9' == 'ab74cc0a1094...585fed83d47d9'
L240 stored["published"] == revisions[published] → '3716cfb809b6...4c6b37336dc4b' == '3716cfb809b6...4c6b37336dc4b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3716cfb809b...c6b37336dc4b'} == {'3716cfb809b...c6b37336dc4b'}
L239 stored["draft"] == revisions[draft] → 'ab74cc0a1094...585fed83d47d9' == 'ab74cc0a1094...585fed83d47d9'
L240 stored["published"] == revisions[published] → '3716cfb809b6...4c6b37336dc4b' == '3716cfb809b6...4c6b37336dc4b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3716cfb809b...c6b37336dc4b'} == {'3716cfb809b...c6b37336dc4b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ab74cc0a1094...585fed83d47d9' == 'ab74cc0a1094...585fed83d47d9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3716cfb809b...85fed83d47d9'} == {'3716cfb809b...85fed83d47d9'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → 'fa64e6453f66...3d01cb832de44' == 'fa64e6453f66...3d01cb832de44'
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → 'fa64e6453f66...3d01cb832de44' == 'fa64e6453f66...3d01cb832de44'
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → 'd400c4860002...959e24c049ffa' == 'd400c4860002...959e24c049ffa'
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → 'd400c4860002...959e24c049ffa' == 'd400c4860002...959e24c049ffa'
L240 stored["published"] == revisions[published] → 'aeb274632633...c981ecacd1e09' == 'aeb274632633...c981ecacd1e09'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...981ecacd1e09'} == {'aeb27463263...981ecacd1e09'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd400c4860002...959e24c049ffa' == 'd400c4860002...959e24c049ffa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aeb27463263...59e24c049ffa'} == {'aeb27463263...59e24c049ffa'}
L239 stored["draft"] == revisions[draft] → '7bbb822112ae...98ebe73bee2f7' == '7bbb822112ae...98ebe73bee2f7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7bbb822112ae...98ebe73bee2f7' == '7bbb822112ae...98ebe73bee2f7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6001ff66a646...45f697d9e6517' == '6001ff66a646...45f697d9e6517'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6001ff66a646...45f697d9e6517' == '6001ff66a646...45f697d9e6517'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
