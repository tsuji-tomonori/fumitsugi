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
L240 stored["published"] == revisions[published] → '26e8b6d1c820...84a3dd1554a69' == '26e8b6d1c820...84a3dd1554a69'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'26e8b6d1c82...4a3dd1554a69'} == {'26e8b6d1c82...4a3dd1554a69'}
L239 stored["draft"] == revisions[draft] → 'ecc1226dd8a3...17e7f478c22fa' == 'ecc1226dd8a3...17e7f478c22fa'
L240 stored["published"] == revisions[published] → '26e8b6d1c820...84a3dd1554a69' == '26e8b6d1c820...84a3dd1554a69'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'26e8b6d1c82...4a3dd1554a69'} == {'26e8b6d1c82...4a3dd1554a69'}
L239 stored["draft"] == revisions[draft] → 'ecc1226dd8a3...17e7f478c22fa' == 'ecc1226dd8a3...17e7f478c22fa'
L240 stored["published"] == revisions[published] → '26e8b6d1c820...84a3dd1554a69' == '26e8b6d1c820...84a3dd1554a69'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'26e8b6d1c82...4a3dd1554a69'} == {'26e8b6d1c82...4a3dd1554a69'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ecc1226dd8a3...17e7f478c22fa' == 'ecc1226dd8a3...17e7f478c22fa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'26e8b6d1c82...7e7f478c22fa'} == {'26e8b6d1c82...7e7f478c22fa'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → 'd9b5fd31c240...d61b82e6f6a84' == 'd9b5fd31c240...d61b82e6f6a84'
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → 'd9b5fd31c240...d61b82e6f6a84' == 'd9b5fd31c240...d61b82e6f6a84'
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → '1787cd558bf2...e146762437591' == '1787cd558bf2...e146762437591'
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → '1787cd558bf2...e146762437591' == '1787cd558bf2...e146762437591'
L240 stored["published"] == revisions[published] → '6f8b9eb32cf7...c56034255ac55' == '6f8b9eb32cf7...c56034255ac55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6f8b9eb32cf...56034255ac55'} == {'6f8b9eb32cf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1787cd558bf2...e146762437591' == '1787cd558bf2...e146762437591'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1787cd558bf...56034255ac55'} == {'1787cd558bf...56034255ac55'}
L239 stored["draft"] == revisions[draft] → 'c1af053ee907...162c83f4947c5' == 'c1af053ee907...162c83f4947c5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c1af053ee907...162c83f4947c5' == 'c1af053ee907...162c83f4947c5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '34f5b2ea749e...a3e395aeb57b2' == '34f5b2ea749e...a3e395aeb57b2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '34f5b2ea749e...a3e395aeb57b2' == '34f5b2ea749e...a3e395aeb57b2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
