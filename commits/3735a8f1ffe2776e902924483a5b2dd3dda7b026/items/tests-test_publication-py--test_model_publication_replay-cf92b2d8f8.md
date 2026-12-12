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
L240 stored["published"] == revisions[published] → 'ac0e3e4c1287...4d7b5ed0ead1c' == 'ac0e3e4c1287...4d7b5ed0ead1c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac0e3e4c128...d7b5ed0ead1c'} == {'ac0e3e4c128...d7b5ed0ead1c'}
L239 stored["draft"] == revisions[draft] → '5dc8b429e2ea...b21a14c2fc63a' == '5dc8b429e2ea...b21a14c2fc63a'
L240 stored["published"] == revisions[published] → 'ac0e3e4c1287...4d7b5ed0ead1c' == 'ac0e3e4c1287...4d7b5ed0ead1c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac0e3e4c128...d7b5ed0ead1c'} == {'ac0e3e4c128...d7b5ed0ead1c'}
L239 stored["draft"] == revisions[draft] → '5dc8b429e2ea...b21a14c2fc63a' == '5dc8b429e2ea...b21a14c2fc63a'
L240 stored["published"] == revisions[published] → 'ac0e3e4c1287...4d7b5ed0ead1c' == 'ac0e3e4c1287...4d7b5ed0ead1c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac0e3e4c128...d7b5ed0ead1c'} == {'ac0e3e4c128...d7b5ed0ead1c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5dc8b429e2ea...b21a14c2fc63a' == '5dc8b429e2ea...b21a14c2fc63a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5dc8b429e2e...d7b5ed0ead1c'} == {'5dc8b429e2e...d7b5ed0ead1c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → '1e3a470d8809...4d5272485ba05' == '1e3a470d8809...4d5272485ba05'
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → '1e3a470d8809...4d5272485ba05' == '1e3a470d8809...4d5272485ba05'
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → '3d982c68d292...1e122133658f9' == '3d982c68d292...1e122133658f9'
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → '3d982c68d292...1e122133658f9' == '3d982c68d292...1e122133658f9'
L240 stored["published"] == revisions[published] → '42d772a57043...f52f2212ba577' == '42d772a57043...f52f2212ba577'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'42d772a5704...52f2212ba577'} == {'42d772a5704...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3d982c68d292...1e122133658f9' == '3d982c68d292...1e122133658f9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3d982c68d29...52f2212ba577'} == {'3d982c68d29...52f2212ba577'}
L239 stored["draft"] == revisions[draft] → 'd92b1fc2b5be...8147a970f8aca' == 'd92b1fc2b5be...8147a970f8aca'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd92b1fc2b5be...8147a970f8aca' == 'd92b1fc2b5be...8147a970f8aca'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '73d210d182be...d60d34f342624' == '73d210d182be...d60d34f342624'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '73d210d182be...d60d34f342624' == '73d210d182be...d60d34f342624'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
