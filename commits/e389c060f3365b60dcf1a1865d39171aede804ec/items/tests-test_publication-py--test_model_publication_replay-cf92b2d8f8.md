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
L247 stored["published"] == revisions[published] → 'ed3b2e93beac...1bc2db96693fe' == 'ed3b2e93beac...1bc2db96693fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ed3b2e93bea...bc2db96693fe'} == {'ed3b2e93bea...bc2db96693fe'}
L246 stored["draft"] == revisions[draft] → '03cc5f7ce198...52b94583b4c3e' == '03cc5f7ce198...52b94583b4c3e'
L247 stored["published"] == revisions[published] → 'ed3b2e93beac...1bc2db96693fe' == 'ed3b2e93beac...1bc2db96693fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ed3b2e93bea...bc2db96693fe'} == {'ed3b2e93bea...bc2db96693fe'}
L246 stored["draft"] == revisions[draft] → '03cc5f7ce198...52b94583b4c3e' == '03cc5f7ce198...52b94583b4c3e'
L247 stored["published"] == revisions[published] → 'ed3b2e93beac...1bc2db96693fe' == 'ed3b2e93beac...1bc2db96693fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ed3b2e93bea...bc2db96693fe'} == {'ed3b2e93bea...bc2db96693fe'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '03cc5f7ce198...52b94583b4c3e' == '03cc5f7ce198...52b94583b4c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'03cc5f7ce19...bc2db96693fe'} == {'03cc5f7ce19...bc2db96693fe'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → '8c849b596c07...74385f1613694' == '8c849b596c07...74385f1613694'
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → '8c849b596c07...74385f1613694' == '8c849b596c07...74385f1613694'
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → 'a67f10640e41...eef813aff409c' == 'a67f10640e41...eef813aff409c'
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → 'a67f10640e41...eef813aff409c' == 'a67f10640e41...eef813aff409c'
L247 stored["published"] == revisions[published] → '00b40d39217f...8ce94ef00c133' == '00b40d39217f...8ce94ef00c133'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ce94ef00c133'} == {'00b40d39217...ce94ef00c133'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a67f10640e41...eef813aff409c' == 'a67f10640e41...eef813aff409c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00b40d39217...ef813aff409c'} == {'00b40d39217...ef813aff409c'}
L246 stored["draft"] == revisions[draft] → 'd3356ac70fb4...3359eae9001e6' == 'd3356ac70fb4...3359eae9001e6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd3356ac70fb4...3359eae9001e6' == 'd3356ac70fb4...3359eae9001e6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '35c9be490565...6f28c01b2506f' == '35c9be490565...6f28c01b2506f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '35c9be490565...6f28c01b2506f' == '35c9be490565...6f28c01b2506f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
