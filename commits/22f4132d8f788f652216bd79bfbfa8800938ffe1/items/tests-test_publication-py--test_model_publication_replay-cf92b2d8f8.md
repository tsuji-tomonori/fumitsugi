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
L240 stored["published"] == revisions[published] → 'f301279813bd...2467aa28eddee' == 'f301279813bd...2467aa28eddee'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f301279813b...467aa28eddee'} == {'f301279813b...467aa28eddee'}
L239 stored["draft"] == revisions[draft] → '5eb5c6355fb7...1caae43de06fe' == '5eb5c6355fb7...1caae43de06fe'
L240 stored["published"] == revisions[published] → 'f301279813bd...2467aa28eddee' == 'f301279813bd...2467aa28eddee'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f301279813b...467aa28eddee'} == {'f301279813b...467aa28eddee'}
L239 stored["draft"] == revisions[draft] → '5eb5c6355fb7...1caae43de06fe' == '5eb5c6355fb7...1caae43de06fe'
L240 stored["published"] == revisions[published] → 'f301279813bd...2467aa28eddee' == 'f301279813bd...2467aa28eddee'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f301279813b...467aa28eddee'} == {'f301279813b...467aa28eddee'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5eb5c6355fb7...1caae43de06fe' == '5eb5c6355fb7...1caae43de06fe'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5eb5c6355fb...467aa28eddee'} == {'5eb5c6355fb...467aa28eddee'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → '8ab993a8ab6e...4bb5eeef1905e' == '8ab993a8ab6e...4bb5eeef1905e'
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → '8ab993a8ab6e...4bb5eeef1905e' == '8ab993a8ab6e...4bb5eeef1905e'
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → 'ebe7b01082b5...595717da6050b' == 'ebe7b01082b5...595717da6050b'
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → 'ebe7b01082b5...595717da6050b' == 'ebe7b01082b5...595717da6050b'
L240 stored["published"] == revisions[published] → '0e4095f62a26...775c9ae3d2e37' == '0e4095f62a26...775c9ae3d2e37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...75c9ae3d2e37'} == {'0e4095f62a2...75c9ae3d2e37'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ebe7b01082b5...595717da6050b' == 'ebe7b01082b5...595717da6050b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0e4095f62a2...95717da6050b'} == {'0e4095f62a2...95717da6050b'}
L239 stored["draft"] == revisions[draft] → '317b115ea541...b8421aa1e24c2' == '317b115ea541...b8421aa1e24c2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '317b115ea541...b8421aa1e24c2' == '317b115ea541...b8421aa1e24c2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8af06ab8d4bf...70448a7aec2c5' == '8af06ab8d4bf...70448a7aec2c5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8af06ab8d4bf...70448a7aec2c5' == '8af06ab8d4bf...70448a7aec2c5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
