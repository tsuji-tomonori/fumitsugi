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
L240 stored["published"] == revisions[published] → '29d527072ebb...53d9929fb631f' == '29d527072ebb...53d9929fb631f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29d527072eb...3d9929fb631f'} == {'29d527072eb...3d9929fb631f'}
L239 stored["draft"] == revisions[draft] → '1a5be6164421...ce4c8f6deda55' == '1a5be6164421...ce4c8f6deda55'
L240 stored["published"] == revisions[published] → '29d527072ebb...53d9929fb631f' == '29d527072ebb...53d9929fb631f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29d527072eb...3d9929fb631f'} == {'29d527072eb...3d9929fb631f'}
L239 stored["draft"] == revisions[draft] → '1a5be6164421...ce4c8f6deda55' == '1a5be6164421...ce4c8f6deda55'
L240 stored["published"] == revisions[published] → '29d527072ebb...53d9929fb631f' == '29d527072ebb...53d9929fb631f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29d527072eb...3d9929fb631f'} == {'29d527072eb...3d9929fb631f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1a5be6164421...ce4c8f6deda55' == '1a5be6164421...ce4c8f6deda55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1a5be616442...3d9929fb631f'} == {'1a5be616442...3d9929fb631f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → '6154f7ae3872...9e809c6b01792' == '6154f7ae3872...9e809c6b01792'
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → '6154f7ae3872...9e809c6b01792' == '6154f7ae3872...9e809c6b01792'
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → '8c5aafd7647e...39c39702fa6a2' == '8c5aafd7647e...39c39702fa6a2'
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → '8c5aafd7647e...39c39702fa6a2' == '8c5aafd7647e...39c39702fa6a2'
L240 stored["published"] == revisions[published] → '77325a8952d8...14fc35395eb01' == '77325a8952d8...14fc35395eb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...4fc35395eb01'} == {'77325a8952d...4fc35395eb01'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8c5aafd7647e...39c39702fa6a2' == '8c5aafd7647e...39c39702fa6a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'77325a8952d...9c39702fa6a2'} == {'77325a8952d...9c39702fa6a2'}
L239 stored["draft"] == revisions[draft] → 'de89125aa3a9...543826f115170' == 'de89125aa3a9...543826f115170'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'de89125aa3a9...543826f115170' == 'de89125aa3a9...543826f115170'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c5b3810998c9...dfca7ec1c197b' == 'c5b3810998c9...dfca7ec1c197b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c5b3810998c9...dfca7ec1c197b' == 'c5b3810998c9...dfca7ec1c197b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
