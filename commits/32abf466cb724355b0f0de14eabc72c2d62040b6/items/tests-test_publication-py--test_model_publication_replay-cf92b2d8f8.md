# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '1ca793eee1a1...cfef9711745a4' == '1ca793eee1a1...cfef9711745a4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ca793eee1a...fef9711745a4'} == {'1ca793eee1a...fef9711745a4'}
L201 stored["draft"] == revisions[draft] → 'ae15ebfe2a7a...a56711f5bfc62' == 'ae15ebfe2a7a...a56711f5bfc62'
L202 stored["published"] == revisions[published] → '1ca793eee1a1...cfef9711745a4' == '1ca793eee1a1...cfef9711745a4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ca793eee1a...fef9711745a4'} == {'1ca793eee1a...fef9711745a4'}
L201 stored["draft"] == revisions[draft] → 'ae15ebfe2a7a...a56711f5bfc62' == 'ae15ebfe2a7a...a56711f5bfc62'
L202 stored["published"] == revisions[published] → '1ca793eee1a1...cfef9711745a4' == '1ca793eee1a1...cfef9711745a4'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ca793eee1a...fef9711745a4'} == {'1ca793eee1a...fef9711745a4'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → 'ae15ebfe2a7a...a56711f5bfc62' == 'ae15ebfe2a7a...a56711f5bfc62'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1ca793eee1a...56711f5bfc62'} == {'1ca793eee1a...56711f5bfc62'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → '165fced7a294...de1d23c6abbb5' == '165fced7a294...de1d23c6abbb5'
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → '165fced7a294...de1d23c6abbb5' == '165fced7a294...de1d23c6abbb5'
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → '4a2471938811...4185ee0a328df' == '4a2471938811...4185ee0a328df'
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → '4a2471938811...4185ee0a328df' == '4a2471938811...4185ee0a328df'
L202 stored["published"] == revisions[published] → '5629fe077192...3e06e799c6ef1' == '5629fe077192...3e06e799c6ef1'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5629fe07719...e06e799c6ef1'} == {'5629fe07719...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → None == None
L202 stored["published"] == revisions[published] → '4a2471938811...4185ee0a328df' == '4a2471938811...4185ee0a328df'
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a247193881...e06e799c6ef1'} == {'4a247193881...e06e799c6ef1'}
L201 stored["draft"] == revisions[draft] → '6574a204d807...23f9f58941901' == '6574a204d807...23f9f58941901'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '6574a204d807...23f9f58941901' == '6574a204d807...23f9f58941901'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '518a473347a1...2cf2b7f24a34a' == '518a473347a1...2cf2b7f24a34a'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L201 stored["draft"] == revisions[draft] → '518a473347a1...2cf2b7f24a34a' == '518a473347a1...2cf2b7f24a34a'
L202 stored["published"] == revisions[published] → None == None
L203 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L206 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
