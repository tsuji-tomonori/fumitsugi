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
L247 stored["published"] == revisions[published] → 'dd1489455554...95e33738cd325' == 'dd1489455554...95e33738cd325'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd148945555...5e33738cd325'} == {'dd148945555...5e33738cd325'}
L246 stored["draft"] == revisions[draft] → '4c7f915d4c8e...a67b3df623485' == '4c7f915d4c8e...a67b3df623485'
L247 stored["published"] == revisions[published] → 'dd1489455554...95e33738cd325' == 'dd1489455554...95e33738cd325'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd148945555...5e33738cd325'} == {'dd148945555...5e33738cd325'}
L246 stored["draft"] == revisions[draft] → '4c7f915d4c8e...a67b3df623485' == '4c7f915d4c8e...a67b3df623485'
L247 stored["published"] == revisions[published] → 'dd1489455554...95e33738cd325' == 'dd1489455554...95e33738cd325'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd148945555...5e33738cd325'} == {'dd148945555...5e33738cd325'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4c7f915d4c8e...a67b3df623485' == '4c7f915d4c8e...a67b3df623485'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c7f915d4c8...5e33738cd325'} == {'4c7f915d4c8...5e33738cd325'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → '719547540db3...181416a8fb91e' == '719547540db3...181416a8fb91e'
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → '719547540db3...181416a8fb91e' == '719547540db3...181416a8fb91e'
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → 'e776df0e6113...5ecb6f172a18b' == 'e776df0e6113...5ecb6f172a18b'
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → 'e776df0e6113...5ecb6f172a18b' == 'e776df0e6113...5ecb6f172a18b'
L247 stored["published"] == revisions[published] → 'e777d39ae8ac...c2f3912cc011a' == 'e777d39ae8ac...c2f3912cc011a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e777d39ae8a...2f3912cc011a'} == {'e777d39ae8a...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e776df0e6113...5ecb6f172a18b' == 'e776df0e6113...5ecb6f172a18b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e776df0e611...2f3912cc011a'} == {'e776df0e611...2f3912cc011a'}
L246 stored["draft"] == revisions[draft] → '47e208e517cd...68e5c1572c0c1' == '47e208e517cd...68e5c1572c0c1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '47e208e517cd...68e5c1572c0c1' == '47e208e517cd...68e5c1572c0c1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '38033c3eac2a...7eff0dbfc79f5' == '38033c3eac2a...7eff0dbfc79f5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '38033c3eac2a...7eff0dbfc79f5' == '38033c3eac2a...7eff0dbfc79f5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
