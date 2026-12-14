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
L240 stored["published"] == revisions[published] → 'fa16c80c47af...d235471958d29' == 'fa16c80c47af...d235471958d29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa16c80c47a...235471958d29'} == {'fa16c80c47a...235471958d29'}
L239 stored["draft"] == revisions[draft] → '4c4d5c83b6f9...8bcf299c34bcd' == '4c4d5c83b6f9...8bcf299c34bcd'
L240 stored["published"] == revisions[published] → 'fa16c80c47af...d235471958d29' == 'fa16c80c47af...d235471958d29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa16c80c47a...235471958d29'} == {'fa16c80c47a...235471958d29'}
L239 stored["draft"] == revisions[draft] → '4c4d5c83b6f9...8bcf299c34bcd' == '4c4d5c83b6f9...8bcf299c34bcd'
L240 stored["published"] == revisions[published] → 'fa16c80c47af...d235471958d29' == 'fa16c80c47af...d235471958d29'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fa16c80c47a...235471958d29'} == {'fa16c80c47a...235471958d29'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4c4d5c83b6f9...8bcf299c34bcd' == '4c4d5c83b6f9...8bcf299c34bcd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c4d5c83b6f...235471958d29'} == {'4c4d5c83b6f...235471958d29'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → '07124bddb117...085a06aeebde6' == '07124bddb117...085a06aeebde6'
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → '07124bddb117...085a06aeebde6' == '07124bddb117...085a06aeebde6'
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → '24d5520753a1...fce85c2d7ab10' == '24d5520753a1...fce85c2d7ab10'
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → '24d5520753a1...fce85c2d7ab10' == '24d5520753a1...fce85c2d7ab10'
L240 stored["published"] == revisions[published] → 'daf680b7aa54...81bc42c4ec163' == 'daf680b7aa54...81bc42c4ec163'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'daf680b7aa5...1bc42c4ec163'} == {'daf680b7aa5...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '24d5520753a1...fce85c2d7ab10' == '24d5520753a1...fce85c2d7ab10'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'24d5520753a...1bc42c4ec163'} == {'24d5520753a...1bc42c4ec163'}
L239 stored["draft"] == revisions[draft] → 'f3aae4416655...6aa06e937ad68' == 'f3aae4416655...6aa06e937ad68'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f3aae4416655...6aa06e937ad68' == 'f3aae4416655...6aa06e937ad68'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3a7d980e6b42...a036ba8ff2736' == '3a7d980e6b42...a036ba8ff2736'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3a7d980e6b42...a036ba8ff2736' == '3a7d980e6b42...a036ba8ff2736'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
