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
L240 stored["published"] == revisions[published] → 'aca8c6b55fda...984ca360ad20e' == 'aca8c6b55fda...984ca360ad20e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aca8c6b55fd...84ca360ad20e'} == {'aca8c6b55fd...84ca360ad20e'}
L239 stored["draft"] == revisions[draft] → 'c3255930e232...62fb684ba8174' == 'c3255930e232...62fb684ba8174'
L240 stored["published"] == revisions[published] → 'aca8c6b55fda...984ca360ad20e' == 'aca8c6b55fda...984ca360ad20e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aca8c6b55fd...84ca360ad20e'} == {'aca8c6b55fd...84ca360ad20e'}
L239 stored["draft"] == revisions[draft] → 'c3255930e232...62fb684ba8174' == 'c3255930e232...62fb684ba8174'
L240 stored["published"] == revisions[published] → 'aca8c6b55fda...984ca360ad20e' == 'aca8c6b55fda...984ca360ad20e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aca8c6b55fd...84ca360ad20e'} == {'aca8c6b55fd...84ca360ad20e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c3255930e232...62fb684ba8174' == 'c3255930e232...62fb684ba8174'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aca8c6b55fd...2fb684ba8174'} == {'aca8c6b55fd...2fb684ba8174'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → '4f30cc1a83d9...46297a7483416' == '4f30cc1a83d9...46297a7483416'
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → '4f30cc1a83d9...46297a7483416' == '4f30cc1a83d9...46297a7483416'
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → '6895e49eda1b...2bf2064584774' == '6895e49eda1b...2bf2064584774'
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → '6895e49eda1b...2bf2064584774' == '6895e49eda1b...2bf2064584774'
L240 stored["published"] == revisions[published] → '1858eca3afea...1c3d0bd014d3a' == '1858eca3afea...1c3d0bd014d3a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...c3d0bd014d3a'} == {'1858eca3afe...c3d0bd014d3a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6895e49eda1b...2bf2064584774' == '6895e49eda1b...2bf2064584774'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1858eca3afe...bf2064584774'} == {'1858eca3afe...bf2064584774'}
L239 stored["draft"] == revisions[draft] → '067da0e5188c...f41b123e05a50' == '067da0e5188c...f41b123e05a50'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '067da0e5188c...f41b123e05a50' == '067da0e5188c...f41b123e05a50'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6c6be1a59f9e...e873dd9ede75a' == '6c6be1a59f9e...e873dd9ede75a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6c6be1a59f9e...e873dd9ede75a' == '6c6be1a59f9e...e873dd9ede75a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
