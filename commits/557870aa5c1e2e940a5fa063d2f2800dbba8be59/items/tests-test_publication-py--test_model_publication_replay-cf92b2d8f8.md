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
L240 stored["published"] == revisions[published] → 'cf274fb0058d...1f92a3a591b64' == 'cf274fb0058d...1f92a3a591b64'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf274fb0058...f92a3a591b64'} == {'cf274fb0058...f92a3a591b64'}
L239 stored["draft"] == revisions[draft] → '4b246f817d59...eff0554bd892f' == '4b246f817d59...eff0554bd892f'
L240 stored["published"] == revisions[published] → 'cf274fb0058d...1f92a3a591b64' == 'cf274fb0058d...1f92a3a591b64'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf274fb0058...f92a3a591b64'} == {'cf274fb0058...f92a3a591b64'}
L239 stored["draft"] == revisions[draft] → '4b246f817d59...eff0554bd892f' == '4b246f817d59...eff0554bd892f'
L240 stored["published"] == revisions[published] → 'cf274fb0058d...1f92a3a591b64' == 'cf274fb0058d...1f92a3a591b64'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf274fb0058...f92a3a591b64'} == {'cf274fb0058...f92a3a591b64'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4b246f817d59...eff0554bd892f' == '4b246f817d59...eff0554bd892f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4b246f817d5...f92a3a591b64'} == {'4b246f817d5...f92a3a591b64'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → 'd800cef5d6be...c4ae95d516650' == 'd800cef5d6be...c4ae95d516650'
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → 'd800cef5d6be...c4ae95d516650' == 'd800cef5d6be...c4ae95d516650'
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → '20fed77f20d5...2235afb26c9b9' == '20fed77f20d5...2235afb26c9b9'
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → '20fed77f20d5...2235afb26c9b9' == '20fed77f20d5...2235afb26c9b9'
L240 stored["published"] == revisions[published] → '763540626948...d9e372a626466' == '763540626948...d9e372a626466'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'76354062694...9e372a626466'} == {'76354062694...9e372a626466'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '20fed77f20d5...2235afb26c9b9' == '20fed77f20d5...2235afb26c9b9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'20fed77f20d...9e372a626466'} == {'20fed77f20d...9e372a626466'}
L239 stored["draft"] == revisions[draft] → '9b8dc1a86688...0ab44f93cf8be' == '9b8dc1a86688...0ab44f93cf8be'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9b8dc1a86688...0ab44f93cf8be' == '9b8dc1a86688...0ab44f93cf8be'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b6a69cd75aab...578984a1afae4' == 'b6a69cd75aab...578984a1afae4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b6a69cd75aab...578984a1afae4' == 'b6a69cd75aab...578984a1afae4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
