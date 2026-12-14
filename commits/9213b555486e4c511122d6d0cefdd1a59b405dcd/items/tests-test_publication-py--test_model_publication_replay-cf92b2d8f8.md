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
L240 stored["published"] == revisions[published] → '50a9ad1f6333...a190b0fadac9c' == '50a9ad1f6333...a190b0fadac9c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50a9ad1f633...190b0fadac9c'} == {'50a9ad1f633...190b0fadac9c'}
L239 stored["draft"] == revisions[draft] → '2d143ef1f220...d7fba7db919b4' == '2d143ef1f220...d7fba7db919b4'
L240 stored["published"] == revisions[published] → '50a9ad1f6333...a190b0fadac9c' == '50a9ad1f6333...a190b0fadac9c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50a9ad1f633...190b0fadac9c'} == {'50a9ad1f633...190b0fadac9c'}
L239 stored["draft"] == revisions[draft] → '2d143ef1f220...d7fba7db919b4' == '2d143ef1f220...d7fba7db919b4'
L240 stored["published"] == revisions[published] → '50a9ad1f6333...a190b0fadac9c' == '50a9ad1f6333...a190b0fadac9c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50a9ad1f633...190b0fadac9c'} == {'50a9ad1f633...190b0fadac9c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2d143ef1f220...d7fba7db919b4' == '2d143ef1f220...d7fba7db919b4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2d143ef1f22...190b0fadac9c'} == {'2d143ef1f22...190b0fadac9c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → 'b75044240115...9ff8aac3d76cf' == 'b75044240115...9ff8aac3d76cf'
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → 'b75044240115...9ff8aac3d76cf' == 'b75044240115...9ff8aac3d76cf'
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → '871390d21c16...d71e582db8083' == '871390d21c16...d71e582db8083'
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → '871390d21c16...d71e582db8083' == '871390d21c16...d71e582db8083'
L240 stored["published"] == revisions[published] → '14133f906ad2...c703b2d120a6c' == '14133f906ad2...c703b2d120a6c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...703b2d120a6c'} == {'14133f906ad...703b2d120a6c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '871390d21c16...d71e582db8083' == '871390d21c16...d71e582db8083'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14133f906ad...71e582db8083'} == {'14133f906ad...71e582db8083'}
L239 stored["draft"] == revisions[draft] → '15a4dea37cc0...16337ca838967' == '15a4dea37cc0...16337ca838967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '15a4dea37cc0...16337ca838967' == '15a4dea37cc0...16337ca838967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7a0cb3fe3a56...5e15763e2b833' == '7a0cb3fe3a56...5e15763e2b833'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7a0cb3fe3a56...5e15763e2b833' == '7a0cb3fe3a56...5e15763e2b833'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
