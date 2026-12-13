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
L240 stored["published"] == revisions[published] → '1c6484f2f921...66e651d37f504' == '1c6484f2f921...66e651d37f504'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1c6484f2f92...6e651d37f504'} == {'1c6484f2f92...6e651d37f504'}
L239 stored["draft"] == revisions[draft] → '32252b68813c...2670369266973' == '32252b68813c...2670369266973'
L240 stored["published"] == revisions[published] → '1c6484f2f921...66e651d37f504' == '1c6484f2f921...66e651d37f504'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1c6484f2f92...6e651d37f504'} == {'1c6484f2f92...6e651d37f504'}
L239 stored["draft"] == revisions[draft] → '32252b68813c...2670369266973' == '32252b68813c...2670369266973'
L240 stored["published"] == revisions[published] → '1c6484f2f921...66e651d37f504' == '1c6484f2f921...66e651d37f504'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1c6484f2f92...6e651d37f504'} == {'1c6484f2f92...6e651d37f504'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '32252b68813c...2670369266973' == '32252b68813c...2670369266973'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1c6484f2f92...670369266973'} == {'1c6484f2f92...670369266973'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → '6d7fac59d3c7...00cf7a4c08983' == '6d7fac59d3c7...00cf7a4c08983'
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → '6d7fac59d3c7...00cf7a4c08983' == '6d7fac59d3c7...00cf7a4c08983'
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → '6af9d1930874...76f2f18bc769d' == '6af9d1930874...76f2f18bc769d'
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → '6af9d1930874...76f2f18bc769d' == '6af9d1930874...76f2f18bc769d'
L240 stored["published"] == revisions[published] → '8426b88c086b...1281a7fed7a3d' == '8426b88c086b...1281a7fed7a3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8426b88c086...281a7fed7a3d'} == {'8426b88c086...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6af9d1930874...76f2f18bc769d' == '6af9d1930874...76f2f18bc769d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6af9d193087...281a7fed7a3d'} == {'6af9d193087...281a7fed7a3d'}
L239 stored["draft"] == revisions[draft] → '183a8f292864...e402c340aa623' == '183a8f292864...e402c340aa623'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '183a8f292864...e402c340aa623' == '183a8f292864...e402c340aa623'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'deb2efd0a528...9e4eb6213db58' == 'deb2efd0a528...9e4eb6213db58'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'deb2efd0a528...9e4eb6213db58' == 'deb2efd0a528...9e4eb6213db58'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
