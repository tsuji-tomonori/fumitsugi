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
L247 stored["published"] == revisions[published] → '24fcc834cc0d...bbe99eef713d9' == '24fcc834cc0d...bbe99eef713d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'24fcc834cc0...be99eef713d9'} == {'24fcc834cc0...be99eef713d9'}
L246 stored["draft"] == revisions[draft] → '65878edef53b...6c6ce3dcfa158' == '65878edef53b...6c6ce3dcfa158'
L247 stored["published"] == revisions[published] → '24fcc834cc0d...bbe99eef713d9' == '24fcc834cc0d...bbe99eef713d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'24fcc834cc0...be99eef713d9'} == {'24fcc834cc0...be99eef713d9'}
L246 stored["draft"] == revisions[draft] → '65878edef53b...6c6ce3dcfa158' == '65878edef53b...6c6ce3dcfa158'
L247 stored["published"] == revisions[published] → '24fcc834cc0d...bbe99eef713d9' == '24fcc834cc0d...bbe99eef713d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'24fcc834cc0...be99eef713d9'} == {'24fcc834cc0...be99eef713d9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '65878edef53b...6c6ce3dcfa158' == '65878edef53b...6c6ce3dcfa158'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'24fcc834cc0...c6ce3dcfa158'} == {'24fcc834cc0...c6ce3dcfa158'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → '358da20dca6c...5287eef1367a2' == '358da20dca6c...5287eef1367a2'
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → '358da20dca6c...5287eef1367a2' == '358da20dca6c...5287eef1367a2'
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → '129db6ad0e2a...dbe2ac400a3e3' == '129db6ad0e2a...dbe2ac400a3e3'
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → '129db6ad0e2a...dbe2ac400a3e3' == '129db6ad0e2a...dbe2ac400a3e3'
L247 stored["published"] == revisions[published] → 'd168f04daca1...a92c46a135f61' == 'd168f04daca1...a92c46a135f61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d168f04daca...92c46a135f61'} == {'d168f04daca...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '129db6ad0e2a...dbe2ac400a3e3' == '129db6ad0e2a...dbe2ac400a3e3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'129db6ad0e2...92c46a135f61'} == {'129db6ad0e2...92c46a135f61'}
L246 stored["draft"] == revisions[draft] → '94ff0cdbbf54...bcdcc679b9d7d' == '94ff0cdbbf54...bcdcc679b9d7d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '94ff0cdbbf54...bcdcc679b9d7d' == '94ff0cdbbf54...bcdcc679b9d7d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4a41844ae3b8...e7d04cfa4ac7f' == '4a41844ae3b8...e7d04cfa4ac7f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4a41844ae3b8...e7d04cfa4ac7f' == '4a41844ae3b8...e7d04cfa4ac7f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
