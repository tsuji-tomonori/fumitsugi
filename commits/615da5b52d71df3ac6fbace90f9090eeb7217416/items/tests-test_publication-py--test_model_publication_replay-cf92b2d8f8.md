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
L247 stored["published"] == revisions[published] → 'ae8d6faa9ddb...a2c9f7e34c85f' == 'ae8d6faa9ddb...a2c9f7e34c85f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae8d6faa9dd...2c9f7e34c85f'} == {'ae8d6faa9dd...2c9f7e34c85f'}
L246 stored["draft"] == revisions[draft] → '22117144d789...496e4298e15b7' == '22117144d789...496e4298e15b7'
L247 stored["published"] == revisions[published] → 'ae8d6faa9ddb...a2c9f7e34c85f' == 'ae8d6faa9ddb...a2c9f7e34c85f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae8d6faa9dd...2c9f7e34c85f'} == {'ae8d6faa9dd...2c9f7e34c85f'}
L246 stored["draft"] == revisions[draft] → '22117144d789...496e4298e15b7' == '22117144d789...496e4298e15b7'
L247 stored["published"] == revisions[published] → 'ae8d6faa9ddb...a2c9f7e34c85f' == 'ae8d6faa9ddb...a2c9f7e34c85f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ae8d6faa9dd...2c9f7e34c85f'} == {'ae8d6faa9dd...2c9f7e34c85f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '22117144d789...496e4298e15b7' == '22117144d789...496e4298e15b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'22117144d78...2c9f7e34c85f'} == {'22117144d78...2c9f7e34c85f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → 'c05e6cbf18bd...4389b6e5d1328' == 'c05e6cbf18bd...4389b6e5d1328'
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → 'c05e6cbf18bd...4389b6e5d1328' == 'c05e6cbf18bd...4389b6e5d1328'
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → '80f02bc3dbe8...781002e4a83ce' == '80f02bc3dbe8...781002e4a83ce'
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → '80f02bc3dbe8...781002e4a83ce' == '80f02bc3dbe8...781002e4a83ce'
L247 stored["published"] == revisions[published] → 'f1dab21a2a72...d54b0e0ba31a2' == 'f1dab21a2a72...d54b0e0ba31a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f1dab21a2a7...54b0e0ba31a2'} == {'f1dab21a2a7...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '80f02bc3dbe8...781002e4a83ce' == '80f02bc3dbe8...781002e4a83ce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'80f02bc3dbe...54b0e0ba31a2'} == {'80f02bc3dbe...54b0e0ba31a2'}
L246 stored["draft"] == revisions[draft] → 'd5a1215c2baf...0af4f90e3ff8f' == 'd5a1215c2baf...0af4f90e3ff8f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd5a1215c2baf...0af4f90e3ff8f' == 'd5a1215c2baf...0af4f90e3ff8f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e27600f232c3...afae07ac98192' == 'e27600f232c3...afae07ac98192'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e27600f232c3...afae07ac98192' == 'e27600f232c3...afae07ac98192'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
