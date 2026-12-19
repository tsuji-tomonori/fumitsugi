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
L247 stored["published"] == revisions[published] → '50bbe568ee09...10bc46173eb5a' == '50bbe568ee09...10bc46173eb5a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50bbe568ee0...0bc46173eb5a'} == {'50bbe568ee0...0bc46173eb5a'}
L246 stored["draft"] == revisions[draft] → '99cafd7b24a7...5977670fb7950' == '99cafd7b24a7...5977670fb7950'
L247 stored["published"] == revisions[published] → '50bbe568ee09...10bc46173eb5a' == '50bbe568ee09...10bc46173eb5a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50bbe568ee0...0bc46173eb5a'} == {'50bbe568ee0...0bc46173eb5a'}
L246 stored["draft"] == revisions[draft] → '99cafd7b24a7...5977670fb7950' == '99cafd7b24a7...5977670fb7950'
L247 stored["published"] == revisions[published] → '50bbe568ee09...10bc46173eb5a' == '50bbe568ee09...10bc46173eb5a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50bbe568ee0...0bc46173eb5a'} == {'50bbe568ee0...0bc46173eb5a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '99cafd7b24a7...5977670fb7950' == '99cafd7b24a7...5977670fb7950'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50bbe568ee0...977670fb7950'} == {'50bbe568ee0...977670fb7950'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → 'b349a133a1b6...0afba71962393' == 'b349a133a1b6...0afba71962393'
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → 'b349a133a1b6...0afba71962393' == 'b349a133a1b6...0afba71962393'
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → '50611c863603...1a9c7bea893ee' == '50611c863603...1a9c7bea893ee'
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → '50611c863603...1a9c7bea893ee' == '50611c863603...1a9c7bea893ee'
L247 stored["published"] == revisions[published] → '7547ba07e383...d25d13de53b1e' == '7547ba07e383...d25d13de53b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7547ba07e38...25d13de53b1e'} == {'7547ba07e38...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '50611c863603...1a9c7bea893ee' == '50611c863603...1a9c7bea893ee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50611c86360...25d13de53b1e'} == {'50611c86360...25d13de53b1e'}
L246 stored["draft"] == revisions[draft] → 'cd22aa03e4a5...5526b5f5a24db' == 'cd22aa03e4a5...5526b5f5a24db'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cd22aa03e4a5...5526b5f5a24db' == 'cd22aa03e4a5...5526b5f5a24db'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '60d55426fdc1...b8b14e7992830' == '60d55426fdc1...b8b14e7992830'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '60d55426fdc1...b8b14e7992830' == '60d55426fdc1...b8b14e7992830'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
