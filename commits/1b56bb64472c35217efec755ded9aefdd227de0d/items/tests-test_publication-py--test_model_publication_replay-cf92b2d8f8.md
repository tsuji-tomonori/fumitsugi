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
L247 stored["published"] == revisions[published] → 'da8ab151b6f7...a8bc534c79ad6' == 'da8ab151b6f7...a8bc534c79ad6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da8ab151b6f...8bc534c79ad6'} == {'da8ab151b6f...8bc534c79ad6'}
L246 stored["draft"] == revisions[draft] → '95207ae96ce3...01970be835962' == '95207ae96ce3...01970be835962'
L247 stored["published"] == revisions[published] → 'da8ab151b6f7...a8bc534c79ad6' == 'da8ab151b6f7...a8bc534c79ad6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da8ab151b6f...8bc534c79ad6'} == {'da8ab151b6f...8bc534c79ad6'}
L246 stored["draft"] == revisions[draft] → '95207ae96ce3...01970be835962' == '95207ae96ce3...01970be835962'
L247 stored["published"] == revisions[published] → 'da8ab151b6f7...a8bc534c79ad6' == 'da8ab151b6f7...a8bc534c79ad6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da8ab151b6f...8bc534c79ad6'} == {'da8ab151b6f...8bc534c79ad6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '95207ae96ce3...01970be835962' == '95207ae96ce3...01970be835962'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'95207ae96ce...8bc534c79ad6'} == {'95207ae96ce...8bc534c79ad6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → '74d2c62403ba...61481118bf700' == '74d2c62403ba...61481118bf700'
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → '74d2c62403ba...61481118bf700' == '74d2c62403ba...61481118bf700'
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → '43f88c8d8686...6604c54e10291' == '43f88c8d8686...6604c54e10291'
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → '43f88c8d8686...6604c54e10291' == '43f88c8d8686...6604c54e10291'
L247 stored["published"] == revisions[published] → 'dcb4d912898c...d1f024dafdd3c' == 'dcb4d912898c...d1f024dafdd3c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dcb4d912898...1f024dafdd3c'} == {'dcb4d912898...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '43f88c8d8686...6604c54e10291' == '43f88c8d8686...6604c54e10291'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43f88c8d868...1f024dafdd3c'} == {'43f88c8d868...1f024dafdd3c'}
L246 stored["draft"] == revisions[draft] → '53625a5a8c0f...044f122b467a4' == '53625a5a8c0f...044f122b467a4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '53625a5a8c0f...044f122b467a4' == '53625a5a8c0f...044f122b467a4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '82f24b596e08...604e21edad449' == '82f24b596e08...604e21edad449'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '82f24b596e08...604e21edad449' == '82f24b596e08...604e21edad449'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
