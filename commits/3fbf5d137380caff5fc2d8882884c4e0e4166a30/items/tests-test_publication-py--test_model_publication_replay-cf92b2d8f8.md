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
L247 stored["published"] == revisions[published] → '28e517090e42...a820f081eca76' == '28e517090e42...a820f081eca76'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'28e517090e4...820f081eca76'} == {'28e517090e4...820f081eca76'}
L246 stored["draft"] == revisions[draft] → 'f3a5e61b44ec...72ce72046f6d2' == 'f3a5e61b44ec...72ce72046f6d2'
L247 stored["published"] == revisions[published] → '28e517090e42...a820f081eca76' == '28e517090e42...a820f081eca76'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'28e517090e4...820f081eca76'} == {'28e517090e4...820f081eca76'}
L246 stored["draft"] == revisions[draft] → 'f3a5e61b44ec...72ce72046f6d2' == 'f3a5e61b44ec...72ce72046f6d2'
L247 stored["published"] == revisions[published] → '28e517090e42...a820f081eca76' == '28e517090e42...a820f081eca76'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'28e517090e4...820f081eca76'} == {'28e517090e4...820f081eca76'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f3a5e61b44ec...72ce72046f6d2' == 'f3a5e61b44ec...72ce72046f6d2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'28e517090e4...2ce72046f6d2'} == {'28e517090e4...2ce72046f6d2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → '515d85f98bdf...7ebcfdb8fea3f' == '515d85f98bdf...7ebcfdb8fea3f'
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → '515d85f98bdf...7ebcfdb8fea3f' == '515d85f98bdf...7ebcfdb8fea3f'
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → 'cab10305afe9...d7c30d6e5c678' == 'cab10305afe9...d7c30d6e5c678'
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → 'cab10305afe9...d7c30d6e5c678' == 'cab10305afe9...d7c30d6e5c678'
L247 stored["published"] == revisions[published] → 'd09aa9a73f54...105b4dd0d2921' == 'd09aa9a73f54...105b4dd0d2921'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d09aa9a73f5...05b4dd0d2921'} == {'d09aa9a73f5...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cab10305afe9...d7c30d6e5c678' == 'cab10305afe9...d7c30d6e5c678'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cab10305afe...05b4dd0d2921'} == {'cab10305afe...05b4dd0d2921'}
L246 stored["draft"] == revisions[draft] → '06349ff3ea86...640f6ff238694' == '06349ff3ea86...640f6ff238694'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '06349ff3ea86...640f6ff238694' == '06349ff3ea86...640f6ff238694'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba289219b299...4755401e13ccc' == 'ba289219b299...4755401e13ccc'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba289219b299...4755401e13ccc' == 'ba289219b299...4755401e13ccc'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
