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
L247 stored["published"] == revisions[published] → '88e5bab45955...a86ce8006ec25' == '88e5bab45955...a86ce8006ec25'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88e5bab4595...86ce8006ec25'} == {'88e5bab4595...86ce8006ec25'}
L246 stored["draft"] == revisions[draft] → 'b32af6be3714...5db0d719cfb52' == 'b32af6be3714...5db0d719cfb52'
L247 stored["published"] == revisions[published] → '88e5bab45955...a86ce8006ec25' == '88e5bab45955...a86ce8006ec25'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88e5bab4595...86ce8006ec25'} == {'88e5bab4595...86ce8006ec25'}
L246 stored["draft"] == revisions[draft] → 'b32af6be3714...5db0d719cfb52' == 'b32af6be3714...5db0d719cfb52'
L247 stored["published"] == revisions[published] → '88e5bab45955...a86ce8006ec25' == '88e5bab45955...a86ce8006ec25'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88e5bab4595...86ce8006ec25'} == {'88e5bab4595...86ce8006ec25'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b32af6be3714...5db0d719cfb52' == 'b32af6be3714...5db0d719cfb52'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88e5bab4595...db0d719cfb52'} == {'88e5bab4595...db0d719cfb52'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → '3d2d1174cc4a...7c042bf00d2f4' == '3d2d1174cc4a...7c042bf00d2f4'
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → '3d2d1174cc4a...7c042bf00d2f4' == '3d2d1174cc4a...7c042bf00d2f4'
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → 'a13465d5a882...34383b776158e' == 'a13465d5a882...34383b776158e'
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → 'a13465d5a882...34383b776158e' == 'a13465d5a882...34383b776158e'
L247 stored["published"] == revisions[published] → '0418e25bddbc...e222bc89bb82a' == '0418e25bddbc...e222bc89bb82a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...222bc89bb82a'} == {'0418e25bddb...222bc89bb82a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a13465d5a882...34383b776158e' == 'a13465d5a882...34383b776158e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0418e25bddb...4383b776158e'} == {'0418e25bddb...4383b776158e'}
L246 stored["draft"] == revisions[draft] → '02df61f27073...0447051610e97' == '02df61f27073...0447051610e97'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '02df61f27073...0447051610e97' == '02df61f27073...0447051610e97'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '491b42bdc140...c2bcab2275a86' == '491b42bdc140...c2bcab2275a86'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '491b42bdc140...c2bcab2275a86' == '491b42bdc140...c2bcab2275a86'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
