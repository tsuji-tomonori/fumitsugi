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
L247 stored["published"] == revisions[published] → '7ad50ba052c2...6bfd80dd62bdf' == '7ad50ba052c2...6bfd80dd62bdf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ad50ba052c...bfd80dd62bdf'} == {'7ad50ba052c...bfd80dd62bdf'}
L246 stored["draft"] == revisions[draft] → '10802fc86633...100721d5bbaa3' == '10802fc86633...100721d5bbaa3'
L247 stored["published"] == revisions[published] → '7ad50ba052c2...6bfd80dd62bdf' == '7ad50ba052c2...6bfd80dd62bdf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ad50ba052c...bfd80dd62bdf'} == {'7ad50ba052c...bfd80dd62bdf'}
L246 stored["draft"] == revisions[draft] → '10802fc86633...100721d5bbaa3' == '10802fc86633...100721d5bbaa3'
L247 stored["published"] == revisions[published] → '7ad50ba052c2...6bfd80dd62bdf' == '7ad50ba052c2...6bfd80dd62bdf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ad50ba052c...bfd80dd62bdf'} == {'7ad50ba052c...bfd80dd62bdf'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '10802fc86633...100721d5bbaa3' == '10802fc86633...100721d5bbaa3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'10802fc8663...bfd80dd62bdf'} == {'10802fc8663...bfd80dd62bdf'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → '87f531fea52f...894313cdc5c55' == '87f531fea52f...894313cdc5c55'
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → '87f531fea52f...894313cdc5c55' == '87f531fea52f...894313cdc5c55'
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → 'f09404ece0a2...33507bc990651' == 'f09404ece0a2...33507bc990651'
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → 'f09404ece0a2...33507bc990651' == 'f09404ece0a2...33507bc990651'
L247 stored["published"] == revisions[published] → '1ed4c42c5d8e...9727a345817e6' == '1ed4c42c5d8e...9727a345817e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...727a345817e6'} == {'1ed4c42c5d8...727a345817e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f09404ece0a2...33507bc990651' == 'f09404ece0a2...33507bc990651'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ed4c42c5d8...3507bc990651'} == {'1ed4c42c5d8...3507bc990651'}
L246 stored["draft"] == revisions[draft] → '8a81793e75ae...3f1249e3e5b28' == '8a81793e75ae...3f1249e3e5b28'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8a81793e75ae...3f1249e3e5b28' == '8a81793e75ae...3f1249e3e5b28'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5ef65af04132...dc5cb74697907' == '5ef65af04132...dc5cb74697907'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5ef65af04132...dc5cb74697907' == '5ef65af04132...dc5cb74697907'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
