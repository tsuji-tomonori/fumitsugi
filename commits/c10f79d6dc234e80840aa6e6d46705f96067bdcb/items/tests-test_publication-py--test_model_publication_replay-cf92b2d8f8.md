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
L240 stored["published"] == revisions[published] → '9811e22f8f58...eb8c552c43458' == '9811e22f8f58...eb8c552c43458'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9811e22f8f5...b8c552c43458'} == {'9811e22f8f5...b8c552c43458'}
L239 stored["draft"] == revisions[draft] → '9bb5dcb7d590...2e8772b7affe9' == '9bb5dcb7d590...2e8772b7affe9'
L240 stored["published"] == revisions[published] → '9811e22f8f58...eb8c552c43458' == '9811e22f8f58...eb8c552c43458'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9811e22f8f5...b8c552c43458'} == {'9811e22f8f5...b8c552c43458'}
L239 stored["draft"] == revisions[draft] → '9bb5dcb7d590...2e8772b7affe9' == '9bb5dcb7d590...2e8772b7affe9'
L240 stored["published"] == revisions[published] → '9811e22f8f58...eb8c552c43458' == '9811e22f8f58...eb8c552c43458'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9811e22f8f5...b8c552c43458'} == {'9811e22f8f5...b8c552c43458'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '9bb5dcb7d590...2e8772b7affe9' == '9bb5dcb7d590...2e8772b7affe9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9811e22f8f5...e8772b7affe9'} == {'9811e22f8f5...e8772b7affe9'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → '813e2524bdf9...279199352efdb' == '813e2524bdf9...279199352efdb'
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → '813e2524bdf9...279199352efdb' == '813e2524bdf9...279199352efdb'
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → '110bd22ce5e3...7754b58051451' == '110bd22ce5e3...7754b58051451'
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → '110bd22ce5e3...7754b58051451' == '110bd22ce5e3...7754b58051451'
L240 stored["published"] == revisions[published] → '5e92fb91db13...9de354082deec' == '5e92fb91db13...9de354082deec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e92fb91db1...de354082deec'} == {'5e92fb91db1...de354082deec'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '110bd22ce5e3...7754b58051451' == '110bd22ce5e3...7754b58051451'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'110bd22ce5e...de354082deec'} == {'110bd22ce5e...de354082deec'}
L239 stored["draft"] == revisions[draft] → '65bea207c321...55bc973805034' == '65bea207c321...55bc973805034'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '65bea207c321...55bc973805034' == '65bea207c321...55bc973805034'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd8d27fb3ba8d...9fdfc9ed8760d' == 'd8d27fb3ba8d...9fdfc9ed8760d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd8d27fb3ba8d...9fdfc9ed8760d' == 'd8d27fb3ba8d...9fdfc9ed8760d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
