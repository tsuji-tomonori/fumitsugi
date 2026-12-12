# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '6300f58df52c...d836e0a9920fd' == '6300f58df52c...d836e0a9920fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6300f58df52...836e0a9920fd'} == {'6300f58df52...836e0a9920fd'}
L204 stored["draft"] == revisions[draft] → '98e37b38c36b...48fe7433ec291' == '98e37b38c36b...48fe7433ec291'
L205 stored["published"] == revisions[published] → '6300f58df52c...d836e0a9920fd' == '6300f58df52c...d836e0a9920fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6300f58df52...836e0a9920fd'} == {'6300f58df52...836e0a9920fd'}
L204 stored["draft"] == revisions[draft] → '98e37b38c36b...48fe7433ec291' == '98e37b38c36b...48fe7433ec291'
L205 stored["published"] == revisions[published] → '6300f58df52c...d836e0a9920fd' == '6300f58df52c...d836e0a9920fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6300f58df52...836e0a9920fd'} == {'6300f58df52...836e0a9920fd'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '98e37b38c36b...48fe7433ec291' == '98e37b38c36b...48fe7433ec291'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6300f58df52...8fe7433ec291'} == {'6300f58df52...8fe7433ec291'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → 'a4e97a53863e...cb79ac898f5bb' == 'a4e97a53863e...cb79ac898f5bb'
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → 'a4e97a53863e...cb79ac898f5bb' == 'a4e97a53863e...cb79ac898f5bb'
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → '265efd7cac45...5aee1fb239766' == '265efd7cac45...5aee1fb239766'
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → '265efd7cac45...5aee1fb239766' == '265efd7cac45...5aee1fb239766'
L205 stored["published"] == revisions[published] → 'cede830867d4...59a093658a7fd' == 'cede830867d4...59a093658a7fd'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cede830867d...9a093658a7fd'} == {'cede830867d...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '265efd7cac45...5aee1fb239766' == '265efd7cac45...5aee1fb239766'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265efd7cac4...9a093658a7fd'} == {'265efd7cac4...9a093658a7fd'}
L204 stored["draft"] == revisions[draft] → '7e2b05605ede...fe00d9e43d217' == '7e2b05605ede...fe00d9e43d217'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '7e2b05605ede...fe00d9e43d217' == '7e2b05605ede...fe00d9e43d217'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '1901968eeab8...37f025b4b5748' == '1901968eeab8...37f025b4b5748'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '1901968eeab8...37f025b4b5748' == '1901968eeab8...37f025b4b5748'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
