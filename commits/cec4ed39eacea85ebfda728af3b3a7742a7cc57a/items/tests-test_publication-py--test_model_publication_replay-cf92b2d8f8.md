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
L247 stored["published"] == revisions[published] → '5e07889744a7...6aa17768f08fe' == '5e07889744a7...6aa17768f08fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e07889744a...aa17768f08fe'} == {'5e07889744a...aa17768f08fe'}
L246 stored["draft"] == revisions[draft] → '6727f6077383...59ba0a4106d37' == '6727f6077383...59ba0a4106d37'
L247 stored["published"] == revisions[published] → '5e07889744a7...6aa17768f08fe' == '5e07889744a7...6aa17768f08fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e07889744a...aa17768f08fe'} == {'5e07889744a...aa17768f08fe'}
L246 stored["draft"] == revisions[draft] → '6727f6077383...59ba0a4106d37' == '6727f6077383...59ba0a4106d37'
L247 stored["published"] == revisions[published] → '5e07889744a7...6aa17768f08fe' == '5e07889744a7...6aa17768f08fe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e07889744a...aa17768f08fe'} == {'5e07889744a...aa17768f08fe'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6727f6077383...59ba0a4106d37' == '6727f6077383...59ba0a4106d37'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e07889744a...9ba0a4106d37'} == {'5e07889744a...9ba0a4106d37'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → 'c164af18ccf2...b699979117470' == 'c164af18ccf2...b699979117470'
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → 'c164af18ccf2...b699979117470' == 'c164af18ccf2...b699979117470'
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → '4631514c8fb4...61fb0b2794875' == '4631514c8fb4...61fb0b2794875'
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → '4631514c8fb4...61fb0b2794875' == '4631514c8fb4...61fb0b2794875'
L247 stored["published"] == revisions[published] → '335d65f0eed0...1e15190f58cfa' == '335d65f0eed0...1e15190f58cfa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...e15190f58cfa'} == {'335d65f0eed...e15190f58cfa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4631514c8fb4...61fb0b2794875' == '4631514c8fb4...61fb0b2794875'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'335d65f0eed...1fb0b2794875'} == {'335d65f0eed...1fb0b2794875'}
L246 stored["draft"] == revisions[draft] → '9583aac20648...db6f1c40f2a72' == '9583aac20648...db6f1c40f2a72'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '9583aac20648...db6f1c40f2a72' == '9583aac20648...db6f1c40f2a72'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2fc43bc559c1...e8b072a646167' == '2fc43bc559c1...e8b072a646167'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2fc43bc559c1...e8b072a646167' == '2fc43bc559c1...e8b072a646167'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
