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
L247 stored["published"] == revisions[published] → '087a372c25ce...6def1b3d1d0d8' == '087a372c25ce...6def1b3d1d0d8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'087a372c25c...def1b3d1d0d8'} == {'087a372c25c...def1b3d1d0d8'}
L246 stored["draft"] == revisions[draft] → '08e10620c4c8...619c57b6de884' == '08e10620c4c8...619c57b6de884'
L247 stored["published"] == revisions[published] → '087a372c25ce...6def1b3d1d0d8' == '087a372c25ce...6def1b3d1d0d8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'087a372c25c...def1b3d1d0d8'} == {'087a372c25c...def1b3d1d0d8'}
L246 stored["draft"] == revisions[draft] → '08e10620c4c8...619c57b6de884' == '08e10620c4c8...619c57b6de884'
L247 stored["published"] == revisions[published] → '087a372c25ce...6def1b3d1d0d8' == '087a372c25ce...6def1b3d1d0d8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'087a372c25c...def1b3d1d0d8'} == {'087a372c25c...def1b3d1d0d8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '08e10620c4c8...619c57b6de884' == '08e10620c4c8...619c57b6de884'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'087a372c25c...19c57b6de884'} == {'087a372c25c...19c57b6de884'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → 'af1bcc2eb97f...9d14544bf875e' == 'af1bcc2eb97f...9d14544bf875e'
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → 'af1bcc2eb97f...9d14544bf875e' == 'af1bcc2eb97f...9d14544bf875e'
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → '02d4f36113d7...a63fbddc10311' == '02d4f36113d7...a63fbddc10311'
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → '02d4f36113d7...a63fbddc10311' == '02d4f36113d7...a63fbddc10311'
L247 stored["published"] == revisions[published] → 'd771ff946e29...e1a3912886a3a' == 'd771ff946e29...e1a3912886a3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d771ff946e2...1a3912886a3a'} == {'d771ff946e2...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '02d4f36113d7...a63fbddc10311' == '02d4f36113d7...a63fbddc10311'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02d4f36113d...1a3912886a3a'} == {'02d4f36113d...1a3912886a3a'}
L246 stored["draft"] == revisions[draft] → '7db0445eb1c6...3c89839ce9e6e' == '7db0445eb1c6...3c89839ce9e6e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7db0445eb1c6...3c89839ce9e6e' == '7db0445eb1c6...3c89839ce9e6e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c18d98723e52...5c25603610d31' == 'c18d98723e52...5c25603610d31'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c18d98723e52...5c25603610d31' == 'c18d98723e52...5c25603610d31'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
