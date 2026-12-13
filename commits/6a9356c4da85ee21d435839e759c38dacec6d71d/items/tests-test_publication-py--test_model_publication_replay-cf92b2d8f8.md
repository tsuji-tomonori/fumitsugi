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
L240 stored["published"] == revisions[published] → 'f246c8bbbc98...eb1993f0e88bf' == 'f246c8bbbc98...eb1993f0e88bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f246c8bbbc9...b1993f0e88bf'} == {'f246c8bbbc9...b1993f0e88bf'}
L239 stored["draft"] == revisions[draft] → 'c21088b5d2b7...b724ec5a254dc' == 'c21088b5d2b7...b724ec5a254dc'
L240 stored["published"] == revisions[published] → 'f246c8bbbc98...eb1993f0e88bf' == 'f246c8bbbc98...eb1993f0e88bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f246c8bbbc9...b1993f0e88bf'} == {'f246c8bbbc9...b1993f0e88bf'}
L239 stored["draft"] == revisions[draft] → 'c21088b5d2b7...b724ec5a254dc' == 'c21088b5d2b7...b724ec5a254dc'
L240 stored["published"] == revisions[published] → 'f246c8bbbc98...eb1993f0e88bf' == 'f246c8bbbc98...eb1993f0e88bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f246c8bbbc9...b1993f0e88bf'} == {'f246c8bbbc9...b1993f0e88bf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c21088b5d2b7...b724ec5a254dc' == 'c21088b5d2b7...b724ec5a254dc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c21088b5d2b...b1993f0e88bf'} == {'c21088b5d2b...b1993f0e88bf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → '61eddbe7e3a6...062cad588c4a0' == '61eddbe7e3a6...062cad588c4a0'
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → '61eddbe7e3a6...062cad588c4a0' == '61eddbe7e3a6...062cad588c4a0'
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → 'dada53bb3663...e52fe7ae04521' == 'dada53bb3663...e52fe7ae04521'
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → 'dada53bb3663...e52fe7ae04521' == 'dada53bb3663...e52fe7ae04521'
L240 stored["published"] == revisions[published] → '9172a366855b...652696d9b1cb1' == '9172a366855b...652696d9b1cb1'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52696d9b1cb1'} == {'9172a366855...52696d9b1cb1'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'dada53bb3663...e52fe7ae04521' == 'dada53bb3663...e52fe7ae04521'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9172a366855...52fe7ae04521'} == {'9172a366855...52fe7ae04521'}
L239 stored["draft"] == revisions[draft] → '22158e651e79...3ff4ed36c980b' == '22158e651e79...3ff4ed36c980b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '22158e651e79...3ff4ed36c980b' == '22158e651e79...3ff4ed36c980b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '753ea6e06d0f...fd667f1207c1f' == '753ea6e06d0f...fd667f1207c1f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '753ea6e06d0f...fd667f1207c1f' == '753ea6e06d0f...fd667f1207c1f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
