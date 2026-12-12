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
L240 stored["published"] == revisions[published] → 'aa261e441056...40be6c9a8ed8b' == 'aa261e441056...40be6c9a8ed8b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa261e44105...0be6c9a8ed8b'} == {'aa261e44105...0be6c9a8ed8b'}
L239 stored["draft"] == revisions[draft] → '22ce96d29485...35ffa89a81e62' == '22ce96d29485...35ffa89a81e62'
L240 stored["published"] == revisions[published] → 'aa261e441056...40be6c9a8ed8b' == 'aa261e441056...40be6c9a8ed8b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa261e44105...0be6c9a8ed8b'} == {'aa261e44105...0be6c9a8ed8b'}
L239 stored["draft"] == revisions[draft] → '22ce96d29485...35ffa89a81e62' == '22ce96d29485...35ffa89a81e62'
L240 stored["published"] == revisions[published] → 'aa261e441056...40be6c9a8ed8b' == 'aa261e441056...40be6c9a8ed8b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa261e44105...0be6c9a8ed8b'} == {'aa261e44105...0be6c9a8ed8b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '22ce96d29485...35ffa89a81e62' == '22ce96d29485...35ffa89a81e62'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'22ce96d2948...0be6c9a8ed8b'} == {'22ce96d2948...0be6c9a8ed8b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → '5443f8683c19...f897d91a55a3e' == '5443f8683c19...f897d91a55a3e'
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → '5443f8683c19...f897d91a55a3e' == '5443f8683c19...f897d91a55a3e'
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → '8fb6c7e9c4af...c5493fd45a09f' == '8fb6c7e9c4af...c5493fd45a09f'
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → '8fb6c7e9c4af...c5493fd45a09f' == '8fb6c7e9c4af...c5493fd45a09f'
L240 stored["published"] == revisions[published] → '7899525cdb5a...3316ddcdccd55' == '7899525cdb5a...3316ddcdccd55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...316ddcdccd55'} == {'7899525cdb5...316ddcdccd55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8fb6c7e9c4af...c5493fd45a09f' == '8fb6c7e9c4af...c5493fd45a09f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7899525cdb5...5493fd45a09f'} == {'7899525cdb5...5493fd45a09f'}
L239 stored["draft"] == revisions[draft] → '45bea17084f3...911e6d698b841' == '45bea17084f3...911e6d698b841'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '45bea17084f3...911e6d698b841' == '45bea17084f3...911e6d698b841'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8b29871aef7a...5d89652e602bc' == '8b29871aef7a...5d89652e602bc'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8b29871aef7a...5d89652e602bc' == '8b29871aef7a...5d89652e602bc'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
