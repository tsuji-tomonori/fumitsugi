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
L240 stored["published"] == revisions[published] → '27627abbbc03...a9033685da5d2' == '27627abbbc03...a9033685da5d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27627abbbc0...9033685da5d2'} == {'27627abbbc0...9033685da5d2'}
L239 stored["draft"] == revisions[draft] → '90ff3a78912f...2cd69261e70f4' == '90ff3a78912f...2cd69261e70f4'
L240 stored["published"] == revisions[published] → '27627abbbc03...a9033685da5d2' == '27627abbbc03...a9033685da5d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27627abbbc0...9033685da5d2'} == {'27627abbbc0...9033685da5d2'}
L239 stored["draft"] == revisions[draft] → '90ff3a78912f...2cd69261e70f4' == '90ff3a78912f...2cd69261e70f4'
L240 stored["published"] == revisions[published] → '27627abbbc03...a9033685da5d2' == '27627abbbc03...a9033685da5d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27627abbbc0...9033685da5d2'} == {'27627abbbc0...9033685da5d2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '90ff3a78912f...2cd69261e70f4' == '90ff3a78912f...2cd69261e70f4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'27627abbbc0...cd69261e70f4'} == {'27627abbbc0...cd69261e70f4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → '1cbf497a29c1...fe62bc4b70a48' == '1cbf497a29c1...fe62bc4b70a48'
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → '1cbf497a29c1...fe62bc4b70a48' == '1cbf497a29c1...fe62bc4b70a48'
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → '832405d69056...43c37c083452d' == '832405d69056...43c37c083452d'
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → '832405d69056...43c37c083452d' == '832405d69056...43c37c083452d'
L240 stored["published"] == revisions[published] → 'e8cb0cc1231c...0f7d30eaa8d31' == 'e8cb0cc1231c...0f7d30eaa8d31'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e8cb0cc1231...f7d30eaa8d31'} == {'e8cb0cc1231...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '832405d69056...43c37c083452d' == '832405d69056...43c37c083452d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'832405d6905...f7d30eaa8d31'} == {'832405d6905...f7d30eaa8d31'}
L239 stored["draft"] == revisions[draft] → '898d9ac835da...ebdfefb75510f' == '898d9ac835da...ebdfefb75510f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '898d9ac835da...ebdfefb75510f' == '898d9ac835da...ebdfefb75510f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '35667fea366b...3368bbf41aefd' == '35667fea366b...3368bbf41aefd'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '35667fea366b...3368bbf41aefd' == '35667fea366b...3368bbf41aefd'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
