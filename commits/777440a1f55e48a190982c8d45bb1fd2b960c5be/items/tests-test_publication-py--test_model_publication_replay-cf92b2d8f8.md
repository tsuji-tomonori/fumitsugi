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
L240 stored["published"] == revisions[published] → '41bce628d0c9...8861e6b1c5e33' == '41bce628d0c9...8861e6b1c5e33'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41bce628d0c...861e6b1c5e33'} == {'41bce628d0c...861e6b1c5e33'}
L239 stored["draft"] == revisions[draft] → '9c8ee23d7a5d...3ca6d0815c443' == '9c8ee23d7a5d...3ca6d0815c443'
L240 stored["published"] == revisions[published] → '41bce628d0c9...8861e6b1c5e33' == '41bce628d0c9...8861e6b1c5e33'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41bce628d0c...861e6b1c5e33'} == {'41bce628d0c...861e6b1c5e33'}
L239 stored["draft"] == revisions[draft] → '9c8ee23d7a5d...3ca6d0815c443' == '9c8ee23d7a5d...3ca6d0815c443'
L240 stored["published"] == revisions[published] → '41bce628d0c9...8861e6b1c5e33' == '41bce628d0c9...8861e6b1c5e33'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41bce628d0c...861e6b1c5e33'} == {'41bce628d0c...861e6b1c5e33'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9c8ee23d7a5d...3ca6d0815c443' == '9c8ee23d7a5d...3ca6d0815c443'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41bce628d0c...ca6d0815c443'} == {'41bce628d0c...ca6d0815c443'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → 'c2aa59569326...90a3fb2e8a8b9' == 'c2aa59569326...90a3fb2e8a8b9'
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → 'c2aa59569326...90a3fb2e8a8b9' == 'c2aa59569326...90a3fb2e8a8b9'
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → '75f94e6aec4a...a1f6fdd93081c' == '75f94e6aec4a...a1f6fdd93081c'
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → '75f94e6aec4a...a1f6fdd93081c' == '75f94e6aec4a...a1f6fdd93081c'
L240 stored["published"] == revisions[published] → 'c0035fcf6280...6557ebfc24a66' == 'c0035fcf6280...6557ebfc24a66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c0035fcf628...557ebfc24a66'} == {'c0035fcf628...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '75f94e6aec4a...a1f6fdd93081c' == '75f94e6aec4a...a1f6fdd93081c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'75f94e6aec4...557ebfc24a66'} == {'75f94e6aec4...557ebfc24a66'}
L239 stored["draft"] == revisions[draft] → 'fb12d0545782...040cc903a8f91' == 'fb12d0545782...040cc903a8f91'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fb12d0545782...040cc903a8f91' == 'fb12d0545782...040cc903a8f91'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '61e4a62c92ec...d5f32450dbbc0' == '61e4a62c92ec...d5f32450dbbc0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '61e4a62c92ec...d5f32450dbbc0' == '61e4a62c92ec...d5f32450dbbc0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
