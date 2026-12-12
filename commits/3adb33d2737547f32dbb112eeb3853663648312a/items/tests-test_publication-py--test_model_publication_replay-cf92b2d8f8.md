# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '62da1af4d8fc...5ae7f6d5cfb22' == '62da1af4d8fc...5ae7f6d5cfb22'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62da1af4d8f...ae7f6d5cfb22'} == {'62da1af4d8f...ae7f6d5cfb22'}
L204 stored["draft"] == revisions[draft] → '70adfbb7f6d8...417f5fa4f52da' == '70adfbb7f6d8...417f5fa4f52da'
L205 stored["published"] == revisions[published] → '62da1af4d8fc...5ae7f6d5cfb22' == '62da1af4d8fc...5ae7f6d5cfb22'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62da1af4d8f...ae7f6d5cfb22'} == {'62da1af4d8f...ae7f6d5cfb22'}
L204 stored["draft"] == revisions[draft] → '70adfbb7f6d8...417f5fa4f52da' == '70adfbb7f6d8...417f5fa4f52da'
L205 stored["published"] == revisions[published] → '62da1af4d8fc...5ae7f6d5cfb22' == '62da1af4d8fc...5ae7f6d5cfb22'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62da1af4d8f...ae7f6d5cfb22'} == {'62da1af4d8f...ae7f6d5cfb22'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '70adfbb7f6d8...417f5fa4f52da' == '70adfbb7f6d8...417f5fa4f52da'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62da1af4d8f...17f5fa4f52da'} == {'62da1af4d8f...17f5fa4f52da'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → '9fdb2f25b091...4db96aa2ef525' == '9fdb2f25b091...4db96aa2ef525'
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → '9fdb2f25b091...4db96aa2ef525' == '9fdb2f25b091...4db96aa2ef525'
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → '5f7a63e32b41...7ed33e97158dc' == '5f7a63e32b41...7ed33e97158dc'
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → '5f7a63e32b41...7ed33e97158dc' == '5f7a63e32b41...7ed33e97158dc'
L205 stored["published"] == revisions[published] → '1389637f4645...473931d61670b' == '1389637f4645...473931d61670b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...73931d61670b'} == {'1389637f464...73931d61670b'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '5f7a63e32b41...7ed33e97158dc' == '5f7a63e32b41...7ed33e97158dc'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1389637f464...ed33e97158dc'} == {'1389637f464...ed33e97158dc'}
L204 stored["draft"] == revisions[draft] → '512d73511f2f...0a77639515e2f' == '512d73511f2f...0a77639515e2f'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '512d73511f2f...0a77639515e2f' == '512d73511f2f...0a77639515e2f'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'f3382703e998...643efd038bb6e' == 'f3382703e998...643efd038bb6e'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'f3382703e998...643efd038bb6e' == 'f3382703e998...643efd038bb6e'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
