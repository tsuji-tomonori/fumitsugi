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
L240 stored["published"] == revisions[published] → '86dc107c21ed...9658f7f3cb5c7' == '86dc107c21ed...9658f7f3cb5c7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86dc107c21e...658f7f3cb5c7'} == {'86dc107c21e...658f7f3cb5c7'}
L239 stored["draft"] == revisions[draft] → '4384a3d8cb80...4352253cbdc39' == '4384a3d8cb80...4352253cbdc39'
L240 stored["published"] == revisions[published] → '86dc107c21ed...9658f7f3cb5c7' == '86dc107c21ed...9658f7f3cb5c7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86dc107c21e...658f7f3cb5c7'} == {'86dc107c21e...658f7f3cb5c7'}
L239 stored["draft"] == revisions[draft] → '4384a3d8cb80...4352253cbdc39' == '4384a3d8cb80...4352253cbdc39'
L240 stored["published"] == revisions[published] → '86dc107c21ed...9658f7f3cb5c7' == '86dc107c21ed...9658f7f3cb5c7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'86dc107c21e...658f7f3cb5c7'} == {'86dc107c21e...658f7f3cb5c7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4384a3d8cb80...4352253cbdc39' == '4384a3d8cb80...4352253cbdc39'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4384a3d8cb8...658f7f3cb5c7'} == {'4384a3d8cb8...658f7f3cb5c7'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → '27827f4622ca...43789805d8523' == '27827f4622ca...43789805d8523'
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → '27827f4622ca...43789805d8523' == '27827f4622ca...43789805d8523'
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → 'b1e793d649be...7fc6b81746a46' == 'b1e793d649be...7fc6b81746a46'
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → 'b1e793d649be...7fc6b81746a46' == 'b1e793d649be...7fc6b81746a46'
L240 stored["published"] == revisions[published] → 'bc3c34ccabb2...e4fce8b70eefd' == 'bc3c34ccabb2...e4fce8b70eefd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3c34ccabb...4fce8b70eefd'} == {'bc3c34ccabb...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b1e793d649be...7fc6b81746a46' == 'b1e793d649be...7fc6b81746a46'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b1e793d649b...4fce8b70eefd'} == {'b1e793d649b...4fce8b70eefd'}
L239 stored["draft"] == revisions[draft] → '4a3811aebe57...82e3456067b25' == '4a3811aebe57...82e3456067b25'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '4a3811aebe57...82e3456067b25' == '4a3811aebe57...82e3456067b25'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '62bd34694e36...e67e7e841e22c' == '62bd34694e36...e67e7e841e22c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '62bd34694e36...e67e7e841e22c' == '62bd34694e36...e67e7e841e22c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
