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
L240 stored["published"] == revisions[published] → 'ddfe293cc75a...d4bad325c6e6e' == 'ddfe293cc75a...d4bad325c6e6e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddfe293cc75...4bad325c6e6e'} == {'ddfe293cc75...4bad325c6e6e'}
L239 stored["draft"] == revisions[draft] → '3c559989ae48...e63c90e2f82e6' == '3c559989ae48...e63c90e2f82e6'
L240 stored["published"] == revisions[published] → 'ddfe293cc75a...d4bad325c6e6e' == 'ddfe293cc75a...d4bad325c6e6e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddfe293cc75...4bad325c6e6e'} == {'ddfe293cc75...4bad325c6e6e'}
L239 stored["draft"] == revisions[draft] → '3c559989ae48...e63c90e2f82e6' == '3c559989ae48...e63c90e2f82e6'
L240 stored["published"] == revisions[published] → 'ddfe293cc75a...d4bad325c6e6e' == 'ddfe293cc75a...d4bad325c6e6e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ddfe293cc75...4bad325c6e6e'} == {'ddfe293cc75...4bad325c6e6e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3c559989ae48...e63c90e2f82e6' == '3c559989ae48...e63c90e2f82e6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c559989ae4...4bad325c6e6e'} == {'3c559989ae4...4bad325c6e6e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → '8bb0d33c7f67...722f6a047a8f3' == '8bb0d33c7f67...722f6a047a8f3'
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → '8bb0d33c7f67...722f6a047a8f3' == '8bb0d33c7f67...722f6a047a8f3'
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → '21141d091ce4...0af7f1a564498' == '21141d091ce4...0af7f1a564498'
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → '21141d091ce4...0af7f1a564498' == '21141d091ce4...0af7f1a564498'
L240 stored["published"] == revisions[published] → 'c2a328b1066c...85f04d64e9973' == 'c2a328b1066c...85f04d64e9973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c2a328b1066...5f04d64e9973'} == {'c2a328b1066...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '21141d091ce4...0af7f1a564498' == '21141d091ce4...0af7f1a564498'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'21141d091ce...5f04d64e9973'} == {'21141d091ce...5f04d64e9973'}
L239 stored["draft"] == revisions[draft] → 'c9f1a6d5d4e2...85ef02ce67f64' == 'c9f1a6d5d4e2...85ef02ce67f64'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c9f1a6d5d4e2...85ef02ce67f64' == 'c9f1a6d5d4e2...85ef02ce67f64'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '69d7bf799437...01f8bc3c47a81' == '69d7bf799437...01f8bc3c47a81'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '69d7bf799437...01f8bc3c47a81' == '69d7bf799437...01f8bc3c47a81'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
