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
L240 stored["published"] == revisions[published] → 'ec4e9e3052f8...b5c57d8585503' == 'ec4e9e3052f8...b5c57d8585503'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec4e9e3052f...5c57d8585503'} == {'ec4e9e3052f...5c57d8585503'}
L239 stored["draft"] == revisions[draft] → 'd87af6cba6fd...67ca9d6894521' == 'd87af6cba6fd...67ca9d6894521'
L240 stored["published"] == revisions[published] → 'ec4e9e3052f8...b5c57d8585503' == 'ec4e9e3052f8...b5c57d8585503'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec4e9e3052f...5c57d8585503'} == {'ec4e9e3052f...5c57d8585503'}
L239 stored["draft"] == revisions[draft] → 'd87af6cba6fd...67ca9d6894521' == 'd87af6cba6fd...67ca9d6894521'
L240 stored["published"] == revisions[published] → 'ec4e9e3052f8...b5c57d8585503' == 'ec4e9e3052f8...b5c57d8585503'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec4e9e3052f...5c57d8585503'} == {'ec4e9e3052f...5c57d8585503'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd87af6cba6fd...67ca9d6894521' == 'd87af6cba6fd...67ca9d6894521'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d87af6cba6f...5c57d8585503'} == {'d87af6cba6f...5c57d8585503'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → '06cd95cf3d8e...566b86f4a6d4c' == '06cd95cf3d8e...566b86f4a6d4c'
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → '06cd95cf3d8e...566b86f4a6d4c' == '06cd95cf3d8e...566b86f4a6d4c'
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → '5415371498a9...085f118388196' == '5415371498a9...085f118388196'
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → '5415371498a9...085f118388196' == '5415371498a9...085f118388196'
L240 stored["published"] == revisions[published] → '91c9d3c299ad...4100c214d50d2' == '91c9d3c299ad...4100c214d50d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'91c9d3c299a...100c214d50d2'} == {'91c9d3c299a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5415371498a9...085f118388196' == '5415371498a9...085f118388196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5415371498a...100c214d50d2'} == {'5415371498a...100c214d50d2'}
L239 stored["draft"] == revisions[draft] → 'ac72d2cecf8e...8e5b41eb1dabb' == 'ac72d2cecf8e...8e5b41eb1dabb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ac72d2cecf8e...8e5b41eb1dabb' == 'ac72d2cecf8e...8e5b41eb1dabb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '07ea9f0422ad...1f56ff5192c2c' == '07ea9f0422ad...1f56ff5192c2c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '07ea9f0422ad...1f56ff5192c2c' == '07ea9f0422ad...1f56ff5192c2c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
