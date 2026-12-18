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
L247 stored["published"] == revisions[published] → '8d80b518b983...f85610202a201' == '8d80b518b983...f85610202a201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d80b518b98...85610202a201'} == {'8d80b518b98...85610202a201'}
L246 stored["draft"] == revisions[draft] → '968431d4cf5e...3d127434866b3' == '968431d4cf5e...3d127434866b3'
L247 stored["published"] == revisions[published] → '8d80b518b983...f85610202a201' == '8d80b518b983...f85610202a201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d80b518b98...85610202a201'} == {'8d80b518b98...85610202a201'}
L246 stored["draft"] == revisions[draft] → '968431d4cf5e...3d127434866b3' == '968431d4cf5e...3d127434866b3'
L247 stored["published"] == revisions[published] → '8d80b518b983...f85610202a201' == '8d80b518b983...f85610202a201'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d80b518b98...85610202a201'} == {'8d80b518b98...85610202a201'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '968431d4cf5e...3d127434866b3' == '968431d4cf5e...3d127434866b3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d80b518b98...d127434866b3'} == {'8d80b518b98...d127434866b3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → '97e5bb0c8368...5629e142a5652' == '97e5bb0c8368...5629e142a5652'
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → '97e5bb0c8368...5629e142a5652' == '97e5bb0c8368...5629e142a5652'
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → '25aa16ca2560...6333d1150f210' == '25aa16ca2560...6333d1150f210'
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → '25aa16ca2560...6333d1150f210' == '25aa16ca2560...6333d1150f210'
L247 stored["published"] == revisions[published] → 'b698ed8c632d...62358f8f59c3e' == 'b698ed8c632d...62358f8f59c3e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b698ed8c632...2358f8f59c3e'} == {'b698ed8c632...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '25aa16ca2560...6333d1150f210' == '25aa16ca2560...6333d1150f210'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'25aa16ca256...2358f8f59c3e'} == {'25aa16ca256...2358f8f59c3e'}
L246 stored["draft"] == revisions[draft] → '9921b52309b7...acf358c524445' == '9921b52309b7...acf358c524445'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '9921b52309b7...acf358c524445' == '9921b52309b7...acf358c524445'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fa6f5ae06b91...1dcb42691ec26' == 'fa6f5ae06b91...1dcb42691ec26'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fa6f5ae06b91...1dcb42691ec26' == 'fa6f5ae06b91...1dcb42691ec26'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
