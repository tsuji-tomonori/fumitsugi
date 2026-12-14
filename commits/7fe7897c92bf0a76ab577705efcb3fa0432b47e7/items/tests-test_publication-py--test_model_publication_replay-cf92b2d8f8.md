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
L240 stored["published"] == revisions[published] → 'd850c23204a5...73394eb6d5b6f' == 'd850c23204a5...73394eb6d5b6f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d850c23204a...3394eb6d5b6f'} == {'d850c23204a...3394eb6d5b6f'}
L239 stored["draft"] == revisions[draft] → '02de79a41a78...457952950c624' == '02de79a41a78...457952950c624'
L240 stored["published"] == revisions[published] → 'd850c23204a5...73394eb6d5b6f' == 'd850c23204a5...73394eb6d5b6f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d850c23204a...3394eb6d5b6f'} == {'d850c23204a...3394eb6d5b6f'}
L239 stored["draft"] == revisions[draft] → '02de79a41a78...457952950c624' == '02de79a41a78...457952950c624'
L240 stored["published"] == revisions[published] → 'd850c23204a5...73394eb6d5b6f' == 'd850c23204a5...73394eb6d5b6f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d850c23204a...3394eb6d5b6f'} == {'d850c23204a...3394eb6d5b6f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '02de79a41a78...457952950c624' == '02de79a41a78...457952950c624'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02de79a41a7...3394eb6d5b6f'} == {'02de79a41a7...3394eb6d5b6f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → 'c1be3a31b9a9...08d034c6cd8d6' == 'c1be3a31b9a9...08d034c6cd8d6'
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → 'c1be3a31b9a9...08d034c6cd8d6' == 'c1be3a31b9a9...08d034c6cd8d6'
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → 'b049b439c7db...a2bd3d11c77e2' == 'b049b439c7db...a2bd3d11c77e2'
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → 'b049b439c7db...a2bd3d11c77e2' == 'b049b439c7db...a2bd3d11c77e2'
L240 stored["published"] == revisions[published] → 'ecf57fbb63ff...00c228afb23c5' == 'ecf57fbb63ff...00c228afb23c5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ecf57fbb63f...0c228afb23c5'} == {'ecf57fbb63f...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b049b439c7db...a2bd3d11c77e2' == 'b049b439c7db...a2bd3d11c77e2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b049b439c7d...0c228afb23c5'} == {'b049b439c7d...0c228afb23c5'}
L239 stored["draft"] == revisions[draft] → '0fb824922ab5...efb984b89c3fb' == '0fb824922ab5...efb984b89c3fb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0fb824922ab5...efb984b89c3fb' == '0fb824922ab5...efb984b89c3fb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fff0e09e15ca...e7afdaca18b1d' == 'fff0e09e15ca...e7afdaca18b1d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fff0e09e15ca...e7afdaca18b1d' == 'fff0e09e15ca...e7afdaca18b1d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
