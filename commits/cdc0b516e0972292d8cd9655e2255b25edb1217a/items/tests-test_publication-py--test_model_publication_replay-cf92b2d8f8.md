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
L247 stored["published"] == revisions[published] → '1e4d178f9de6...f52a1dd95242e' == '1e4d178f9de6...f52a1dd95242e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1e4d178f9de...52a1dd95242e'} == {'1e4d178f9de...52a1dd95242e'}
L246 stored["draft"] == revisions[draft] → '4d4fa5b7334e...c86449581df88' == '4d4fa5b7334e...c86449581df88'
L247 stored["published"] == revisions[published] → '1e4d178f9de6...f52a1dd95242e' == '1e4d178f9de6...f52a1dd95242e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1e4d178f9de...52a1dd95242e'} == {'1e4d178f9de...52a1dd95242e'}
L246 stored["draft"] == revisions[draft] → '4d4fa5b7334e...c86449581df88' == '4d4fa5b7334e...c86449581df88'
L247 stored["published"] == revisions[published] → '1e4d178f9de6...f52a1dd95242e' == '1e4d178f9de6...f52a1dd95242e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1e4d178f9de...52a1dd95242e'} == {'1e4d178f9de...52a1dd95242e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4d4fa5b7334e...c86449581df88' == '4d4fa5b7334e...c86449581df88'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1e4d178f9de...86449581df88'} == {'1e4d178f9de...86449581df88'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → '6d9e35dc6faf...bf2e3e44f8fb3' == '6d9e35dc6faf...bf2e3e44f8fb3'
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → '6d9e35dc6faf...bf2e3e44f8fb3' == '6d9e35dc6faf...bf2e3e44f8fb3'
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → '848e8b16c01a...a938aa9c7af84' == '848e8b16c01a...a938aa9c7af84'
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → '848e8b16c01a...a938aa9c7af84' == '848e8b16c01a...a938aa9c7af84'
L247 stored["published"] == revisions[published] → '35c24d0959c5...0f53042fa3796' == '35c24d0959c5...0f53042fa3796'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...f53042fa3796'} == {'35c24d0959c...f53042fa3796'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '848e8b16c01a...a938aa9c7af84' == '848e8b16c01a...a938aa9c7af84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35c24d0959c...938aa9c7af84'} == {'35c24d0959c...938aa9c7af84'}
L246 stored["draft"] == revisions[draft] → '103af9e68f26...de4e9c9f64e4e' == '103af9e68f26...de4e9c9f64e4e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '103af9e68f26...de4e9c9f64e4e' == '103af9e68f26...de4e9c9f64e4e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '58e34c89ac06...5a64747cea8bc' == '58e34c89ac06...5a64747cea8bc'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '58e34c89ac06...5a64747cea8bc' == '58e34c89ac06...5a64747cea8bc'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
