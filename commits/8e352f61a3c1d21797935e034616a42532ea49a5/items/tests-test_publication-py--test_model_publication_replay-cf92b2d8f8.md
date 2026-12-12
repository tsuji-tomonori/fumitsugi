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
L240 stored["published"] == revisions[published] → '57521712c450...4c14600af737f' == '57521712c450...4c14600af737f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'57521712c45...c14600af737f'} == {'57521712c45...c14600af737f'}
L239 stored["draft"] == revisions[draft] → '4d3baa7f864b...a64073b0fe5fd' == '4d3baa7f864b...a64073b0fe5fd'
L240 stored["published"] == revisions[published] → '57521712c450...4c14600af737f' == '57521712c450...4c14600af737f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'57521712c45...c14600af737f'} == {'57521712c45...c14600af737f'}
L239 stored["draft"] == revisions[draft] → '4d3baa7f864b...a64073b0fe5fd' == '4d3baa7f864b...a64073b0fe5fd'
L240 stored["published"] == revisions[published] → '57521712c450...4c14600af737f' == '57521712c450...4c14600af737f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'57521712c45...c14600af737f'} == {'57521712c45...c14600af737f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4d3baa7f864b...a64073b0fe5fd' == '4d3baa7f864b...a64073b0fe5fd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4d3baa7f864...c14600af737f'} == {'4d3baa7f864...c14600af737f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → '19a2b2175943...25136d09bd52e' == '19a2b2175943...25136d09bd52e'
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → '19a2b2175943...25136d09bd52e' == '19a2b2175943...25136d09bd52e'
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → '7c01c5decd9b...f36abf839dfbc' == '7c01c5decd9b...f36abf839dfbc'
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → '7c01c5decd9b...f36abf839dfbc' == '7c01c5decd9b...f36abf839dfbc'
L240 stored["published"] == revisions[published] → 'a1b0106eb646...1c6b591999ab1' == 'a1b0106eb646...1c6b591999ab1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a1b0106eb64...c6b591999ab1'} == {'a1b0106eb64...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7c01c5decd9b...f36abf839dfbc' == '7c01c5decd9b...f36abf839dfbc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c01c5decd9...c6b591999ab1'} == {'7c01c5decd9...c6b591999ab1'}
L239 stored["draft"] == revisions[draft] → '53ff30de9692...95cba15911201' == '53ff30de9692...95cba15911201'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '53ff30de9692...95cba15911201' == '53ff30de9692...95cba15911201'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '421058c596a2...d0b3b3e2ff683' == '421058c596a2...d0b3b3e2ff683'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '421058c596a2...d0b3b3e2ff683' == '421058c596a2...d0b3b3e2ff683'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
