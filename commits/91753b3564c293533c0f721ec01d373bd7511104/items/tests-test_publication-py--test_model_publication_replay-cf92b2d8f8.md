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
L247 stored["published"] == revisions[published] → 'af47fdc4cbaa...7ccdb7f442a04' == 'af47fdc4cbaa...7ccdb7f442a04'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af47fdc4cba...ccdb7f442a04'} == {'af47fdc4cba...ccdb7f442a04'}
L246 stored["draft"] == revisions[draft] → '6b9855d97202...6184a2b250e89' == '6b9855d97202...6184a2b250e89'
L247 stored["published"] == revisions[published] → 'af47fdc4cbaa...7ccdb7f442a04' == 'af47fdc4cbaa...7ccdb7f442a04'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af47fdc4cba...ccdb7f442a04'} == {'af47fdc4cba...ccdb7f442a04'}
L246 stored["draft"] == revisions[draft] → '6b9855d97202...6184a2b250e89' == '6b9855d97202...6184a2b250e89'
L247 stored["published"] == revisions[published] → 'af47fdc4cbaa...7ccdb7f442a04' == 'af47fdc4cbaa...7ccdb7f442a04'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af47fdc4cba...ccdb7f442a04'} == {'af47fdc4cba...ccdb7f442a04'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6b9855d97202...6184a2b250e89' == '6b9855d97202...6184a2b250e89'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6b9855d9720...ccdb7f442a04'} == {'6b9855d9720...ccdb7f442a04'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → '9973a6a22148...39eedfbb6ec09' == '9973a6a22148...39eedfbb6ec09'
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → '9973a6a22148...39eedfbb6ec09' == '9973a6a22148...39eedfbb6ec09'
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → '7cc2fa55c9b1...304136495ead4' == '7cc2fa55c9b1...304136495ead4'
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → '7cc2fa55c9b1...304136495ead4' == '7cc2fa55c9b1...304136495ead4'
L247 stored["published"] == revisions[published] → '9f6846e5ff84...df230e3d45d8a' == '9f6846e5ff84...df230e3d45d8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f6846e5ff8...f230e3d45d8a'} == {'9f6846e5ff8...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7cc2fa55c9b1...304136495ead4' == '7cc2fa55c9b1...304136495ead4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cc2fa55c9b...f230e3d45d8a'} == {'7cc2fa55c9b...f230e3d45d8a'}
L246 stored["draft"] == revisions[draft] → 'b6a23a534a0c...da67a53bc9c2b' == 'b6a23a534a0c...da67a53bc9c2b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'b6a23a534a0c...da67a53bc9c2b' == 'b6a23a534a0c...da67a53bc9c2b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '22d87cd9b2b1...361408ae865de' == '22d87cd9b2b1...361408ae865de'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '22d87cd9b2b1...361408ae865de' == '22d87cd9b2b1...361408ae865de'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
