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
L247 stored["published"] == revisions[published] → 'c39330b158b5...c16a513ddfeac' == 'c39330b158b5...c16a513ddfeac'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c39330b158b...16a513ddfeac'} == {'c39330b158b...16a513ddfeac'}
L246 stored["draft"] == revisions[draft] → '789bd8dee3d2...703bbe11bb0b0' == '789bd8dee3d2...703bbe11bb0b0'
L247 stored["published"] == revisions[published] → 'c39330b158b5...c16a513ddfeac' == 'c39330b158b5...c16a513ddfeac'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c39330b158b...16a513ddfeac'} == {'c39330b158b...16a513ddfeac'}
L246 stored["draft"] == revisions[draft] → '789bd8dee3d2...703bbe11bb0b0' == '789bd8dee3d2...703bbe11bb0b0'
L247 stored["published"] == revisions[published] → 'c39330b158b5...c16a513ddfeac' == 'c39330b158b5...c16a513ddfeac'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c39330b158b...16a513ddfeac'} == {'c39330b158b...16a513ddfeac'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '789bd8dee3d2...703bbe11bb0b0' == '789bd8dee3d2...703bbe11bb0b0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'789bd8dee3d...16a513ddfeac'} == {'789bd8dee3d...16a513ddfeac'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → '3c9fd624ffe3...8d3a9f14ab46c' == '3c9fd624ffe3...8d3a9f14ab46c'
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → '3c9fd624ffe3...8d3a9f14ab46c' == '3c9fd624ffe3...8d3a9f14ab46c'
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → '20291d4c4a13...fed2edd9ea269' == '20291d4c4a13...fed2edd9ea269'
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → '20291d4c4a13...fed2edd9ea269' == '20291d4c4a13...fed2edd9ea269'
L247 stored["published"] == revisions[published] → '0c4a3eaf0603...79d2fa3c66d85' == '0c4a3eaf0603...79d2fa3c66d85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...9d2fa3c66d85'} == {'0c4a3eaf060...9d2fa3c66d85'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '20291d4c4a13...fed2edd9ea269' == '20291d4c4a13...fed2edd9ea269'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c4a3eaf060...ed2edd9ea269'} == {'0c4a3eaf060...ed2edd9ea269'}
L246 stored["draft"] == revisions[draft] → '2c041d45e127...ccefe255e7658' == '2c041d45e127...ccefe255e7658'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2c041d45e127...ccefe255e7658' == '2c041d45e127...ccefe255e7658'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bb22a8354de8...407e23c2e6847' == 'bb22a8354de8...407e23c2e6847'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bb22a8354de8...407e23c2e6847' == 'bb22a8354de8...407e23c2e6847'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
