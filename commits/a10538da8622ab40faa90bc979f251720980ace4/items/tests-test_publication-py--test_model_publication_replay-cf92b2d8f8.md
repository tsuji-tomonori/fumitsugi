# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'be8a89ef8636...349a8f1140f6d' == 'be8a89ef8636...349a8f1140f6d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'be8a89ef863...49a8f1140f6d'} == {'be8a89ef863...49a8f1140f6d'}
L246 stored["draft"] == revisions[draft] → '29a826451b59...5434ce261609c' == '29a826451b59...5434ce261609c'
L247 stored["published"] == revisions[published] → 'be8a89ef8636...349a8f1140f6d' == 'be8a89ef8636...349a8f1140f6d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'be8a89ef863...49a8f1140f6d'} == {'be8a89ef863...49a8f1140f6d'}
L246 stored["draft"] == revisions[draft] → '29a826451b59...5434ce261609c' == '29a826451b59...5434ce261609c'
L247 stored["published"] == revisions[published] → 'be8a89ef8636...349a8f1140f6d' == 'be8a89ef8636...349a8f1140f6d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'be8a89ef863...49a8f1140f6d'} == {'be8a89ef863...49a8f1140f6d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '29a826451b59...5434ce261609c' == '29a826451b59...5434ce261609c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29a826451b5...49a8f1140f6d'} == {'29a826451b5...49a8f1140f6d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → '3c99651b7de0...db17e7a42a22e' == '3c99651b7de0...db17e7a42a22e'
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → '3c99651b7de0...db17e7a42a22e' == '3c99651b7de0...db17e7a42a22e'
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → '58758fc410e3...4e0f84cca8413' == '58758fc410e3...4e0f84cca8413'
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → '58758fc410e3...4e0f84cca8413' == '58758fc410e3...4e0f84cca8413'
L247 stored["published"] == revisions[published] → '008c32a5486d...0b767bb9aeba4' == '008c32a5486d...0b767bb9aeba4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...b767bb9aeba4'} == {'008c32a5486...b767bb9aeba4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '58758fc410e3...4e0f84cca8413' == '58758fc410e3...4e0f84cca8413'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'008c32a5486...e0f84cca8413'} == {'008c32a5486...e0f84cca8413'}
L246 stored["draft"] == revisions[draft] → '644e45e26b76...e12d68c8970e0' == '644e45e26b76...e12d68c8970e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '644e45e26b76...e12d68c8970e0' == '644e45e26b76...e12d68c8970e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8c41061fb338...50a8c2fa0eca5' == '8c41061fb338...50a8c2fa0eca5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8c41061fb338...50a8c2fa0eca5' == '8c41061fb338...50a8c2fa0eca5'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
