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
L247 stored["published"] == revisions[published] → '5382300ddda0...2f02bb4a22fd1' == '5382300ddda0...2f02bb4a22fd1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5382300ddda...f02bb4a22fd1'} == {'5382300ddda...f02bb4a22fd1'}
L246 stored["draft"] == revisions[draft] → 'cb337871db49...8bca103831021' == 'cb337871db49...8bca103831021'
L247 stored["published"] == revisions[published] → '5382300ddda0...2f02bb4a22fd1' == '5382300ddda0...2f02bb4a22fd1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5382300ddda...f02bb4a22fd1'} == {'5382300ddda...f02bb4a22fd1'}
L246 stored["draft"] == revisions[draft] → 'cb337871db49...8bca103831021' == 'cb337871db49...8bca103831021'
L247 stored["published"] == revisions[published] → '5382300ddda0...2f02bb4a22fd1' == '5382300ddda0...2f02bb4a22fd1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5382300ddda...f02bb4a22fd1'} == {'5382300ddda...f02bb4a22fd1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cb337871db49...8bca103831021' == 'cb337871db49...8bca103831021'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5382300ddda...bca103831021'} == {'5382300ddda...bca103831021'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → 'fc66c992d73a...d5110c57f9d3e' == 'fc66c992d73a...d5110c57f9d3e'
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → 'fc66c992d73a...d5110c57f9d3e' == 'fc66c992d73a...d5110c57f9d3e'
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → 'b35c19837e20...571deef7ceee4' == 'b35c19837e20...571deef7ceee4'
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → 'b35c19837e20...571deef7ceee4' == 'b35c19837e20...571deef7ceee4'
L247 stored["published"] == revisions[published] → '8f84cba849e1...673dad1a46c84' == '8f84cba849e1...673dad1a46c84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...73dad1a46c84'} == {'8f84cba849e...73dad1a46c84'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b35c19837e20...571deef7ceee4' == 'b35c19837e20...571deef7ceee4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f84cba849e...71deef7ceee4'} == {'8f84cba849e...71deef7ceee4'}
L246 stored["draft"] == revisions[draft] → '95460ab46052...b55cb83149371' == '95460ab46052...b55cb83149371'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '95460ab46052...b55cb83149371' == '95460ab46052...b55cb83149371'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd0e526e6aa99...a06a434d6ea62' == 'd0e526e6aa99...a06a434d6ea62'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd0e526e6aa99...a06a434d6ea62' == 'd0e526e6aa99...a06a434d6ea62'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
