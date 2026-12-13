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
L240 stored["published"] == revisions[published] → 'cf23e51fabf9...669217ac53008' == 'cf23e51fabf9...669217ac53008'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf23e51fabf...69217ac53008'} == {'cf23e51fabf...69217ac53008'}
L239 stored["draft"] == revisions[draft] → '1568e02cc383...86b8909e05282' == '1568e02cc383...86b8909e05282'
L240 stored["published"] == revisions[published] → 'cf23e51fabf9...669217ac53008' == 'cf23e51fabf9...669217ac53008'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf23e51fabf...69217ac53008'} == {'cf23e51fabf...69217ac53008'}
L239 stored["draft"] == revisions[draft] → '1568e02cc383...86b8909e05282' == '1568e02cc383...86b8909e05282'
L240 stored["published"] == revisions[published] → 'cf23e51fabf9...669217ac53008' == 'cf23e51fabf9...669217ac53008'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf23e51fabf...69217ac53008'} == {'cf23e51fabf...69217ac53008'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1568e02cc383...86b8909e05282' == '1568e02cc383...86b8909e05282'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1568e02cc38...69217ac53008'} == {'1568e02cc38...69217ac53008'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → '217d94ea7804...923f345ae6e9c' == '217d94ea7804...923f345ae6e9c'
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → '217d94ea7804...923f345ae6e9c' == '217d94ea7804...923f345ae6e9c'
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → '5651330891e5...1e66f3de7f01d' == '5651330891e5...1e66f3de7f01d'
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → '5651330891e5...1e66f3de7f01d' == '5651330891e5...1e66f3de7f01d'
L240 stored["published"] == revisions[published] → '0005a5e70e35...c9ddfb206a618' == '0005a5e70e35...c9ddfb206a618'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...9ddfb206a618'} == {'0005a5e70e3...9ddfb206a618'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5651330891e5...1e66f3de7f01d' == '5651330891e5...1e66f3de7f01d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0005a5e70e3...e66f3de7f01d'} == {'0005a5e70e3...e66f3de7f01d'}
L239 stored["draft"] == revisions[draft] → '5381d8cccf2d...225302b881a1c' == '5381d8cccf2d...225302b881a1c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5381d8cccf2d...225302b881a1c' == '5381d8cccf2d...225302b881a1c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bbb546c9e27e...a4e7f570c071d' == 'bbb546c9e27e...a4e7f570c071d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bbb546c9e27e...a4e7f570c071d' == 'bbb546c9e27e...a4e7f570c071d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
