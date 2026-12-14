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
L240 stored["published"] == revisions[published] → '655fcd6f4685...6c62b4537ea96' == '655fcd6f4685...6c62b4537ea96'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655fcd6f468...c62b4537ea96'} == {'655fcd6f468...c62b4537ea96'}
L239 stored["draft"] == revisions[draft] → '85def5b97c6e...4a6eebb8e5e59' == '85def5b97c6e...4a6eebb8e5e59'
L240 stored["published"] == revisions[published] → '655fcd6f4685...6c62b4537ea96' == '655fcd6f4685...6c62b4537ea96'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655fcd6f468...c62b4537ea96'} == {'655fcd6f468...c62b4537ea96'}
L239 stored["draft"] == revisions[draft] → '85def5b97c6e...4a6eebb8e5e59' == '85def5b97c6e...4a6eebb8e5e59'
L240 stored["published"] == revisions[published] → '655fcd6f4685...6c62b4537ea96' == '655fcd6f4685...6c62b4537ea96'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655fcd6f468...c62b4537ea96'} == {'655fcd6f468...c62b4537ea96'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '85def5b97c6e...4a6eebb8e5e59' == '85def5b97c6e...4a6eebb8e5e59'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'655fcd6f468...a6eebb8e5e59'} == {'655fcd6f468...a6eebb8e5e59'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → '96ffbe47f6f7...5a94e1f8c61a5' == '96ffbe47f6f7...5a94e1f8c61a5'
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → '96ffbe47f6f7...5a94e1f8c61a5' == '96ffbe47f6f7...5a94e1f8c61a5'
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → '012c46e5cbbd...d6a85f25d1f53' == '012c46e5cbbd...d6a85f25d1f53'
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → '012c46e5cbbd...d6a85f25d1f53' == '012c46e5cbbd...d6a85f25d1f53'
L240 stored["published"] == revisions[published] → '841b2670b006...13402cb716e85' == '841b2670b006...13402cb716e85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'841b2670b00...3402cb716e85'} == {'841b2670b00...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '012c46e5cbbd...d6a85f25d1f53' == '012c46e5cbbd...d6a85f25d1f53'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'012c46e5cbb...3402cb716e85'} == {'012c46e5cbb...3402cb716e85'}
L239 stored["draft"] == revisions[draft] → '7730b868427f...c863f42e0797d' == '7730b868427f...c863f42e0797d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7730b868427f...c863f42e0797d' == '7730b868427f...c863f42e0797d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7430b5d75fb7...5af09ca58e70a' == '7430b5d75fb7...5af09ca58e70a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7430b5d75fb7...5af09ca58e70a' == '7430b5d75fb7...5af09ca58e70a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
