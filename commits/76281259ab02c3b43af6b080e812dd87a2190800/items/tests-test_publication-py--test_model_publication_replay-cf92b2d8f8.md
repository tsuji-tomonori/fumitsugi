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
L247 stored["published"] == revisions[published] → 'eb8544301913...ed09128cd1bfb' == 'eb8544301913...ed09128cd1bfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb854430191...d09128cd1bfb'} == {'eb854430191...d09128cd1bfb'}
L246 stored["draft"] == revisions[draft] → '254d53c89d94...73c78b97094c2' == '254d53c89d94...73c78b97094c2'
L247 stored["published"] == revisions[published] → 'eb8544301913...ed09128cd1bfb' == 'eb8544301913...ed09128cd1bfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb854430191...d09128cd1bfb'} == {'eb854430191...d09128cd1bfb'}
L246 stored["draft"] == revisions[draft] → '254d53c89d94...73c78b97094c2' == '254d53c89d94...73c78b97094c2'
L247 stored["published"] == revisions[published] → 'eb8544301913...ed09128cd1bfb' == 'eb8544301913...ed09128cd1bfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb854430191...d09128cd1bfb'} == {'eb854430191...d09128cd1bfb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '254d53c89d94...73c78b97094c2' == '254d53c89d94...73c78b97094c2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'254d53c89d9...d09128cd1bfb'} == {'254d53c89d9...d09128cd1bfb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → '607c9788e870...f408790228fc7' == '607c9788e870...f408790228fc7'
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → '607c9788e870...f408790228fc7' == '607c9788e870...f408790228fc7'
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → 'ab158d4cec39...a2d9aafbce505' == 'ab158d4cec39...a2d9aafbce505'
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → 'ab158d4cec39...a2d9aafbce505' == 'ab158d4cec39...a2d9aafbce505'
L247 stored["published"] == revisions[published] → 'bfdc0857595a...6251df4f492d4' == 'bfdc0857595a...6251df4f492d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bfdc0857595...251df4f492d4'} == {'bfdc0857595...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ab158d4cec39...a2d9aafbce505' == 'ab158d4cec39...a2d9aafbce505'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ab158d4cec3...251df4f492d4'} == {'ab158d4cec3...251df4f492d4'}
L246 stored["draft"] == revisions[draft] → '8964b366a839...7ba69e7120344' == '8964b366a839...7ba69e7120344'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8964b366a839...7ba69e7120344' == '8964b366a839...7ba69e7120344'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '6333e7ba1ecd...5a8f7dede7640' == '6333e7ba1ecd...5a8f7dede7640'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '6333e7ba1ecd...5a8f7dede7640' == '6333e7ba1ecd...5a8f7dede7640'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
