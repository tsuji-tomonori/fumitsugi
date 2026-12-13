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
L240 stored["published"] == revisions[published] → '02594d2e6a04...147afbcd873bf' == '02594d2e6a04...147afbcd873bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02594d2e6a0...47afbcd873bf'} == {'02594d2e6a0...47afbcd873bf'}
L239 stored["draft"] == revisions[draft] → '75cf04ac6231...fed8124f80c73' == '75cf04ac6231...fed8124f80c73'
L240 stored["published"] == revisions[published] → '02594d2e6a04...147afbcd873bf' == '02594d2e6a04...147afbcd873bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02594d2e6a0...47afbcd873bf'} == {'02594d2e6a0...47afbcd873bf'}
L239 stored["draft"] == revisions[draft] → '75cf04ac6231...fed8124f80c73' == '75cf04ac6231...fed8124f80c73'
L240 stored["published"] == revisions[published] → '02594d2e6a04...147afbcd873bf' == '02594d2e6a04...147afbcd873bf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02594d2e6a0...47afbcd873bf'} == {'02594d2e6a0...47afbcd873bf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '75cf04ac6231...fed8124f80c73' == '75cf04ac6231...fed8124f80c73'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'02594d2e6a0...ed8124f80c73'} == {'02594d2e6a0...ed8124f80c73'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → '2b20816ac205...5ad30f9439d4a' == '2b20816ac205...5ad30f9439d4a'
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → '2b20816ac205...5ad30f9439d4a' == '2b20816ac205...5ad30f9439d4a'
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → 'd2cce9978a88...d6d050ff481a5' == 'd2cce9978a88...d6d050ff481a5'
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → 'd2cce9978a88...d6d050ff481a5' == 'd2cce9978a88...d6d050ff481a5'
L240 stored["published"] == revisions[published] → '017a92c34f84...ea399e4dd83a2' == '017a92c34f84...ea399e4dd83a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...a399e4dd83a2'} == {'017a92c34f8...a399e4dd83a2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd2cce9978a88...d6d050ff481a5' == 'd2cce9978a88...d6d050ff481a5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017a92c34f8...6d050ff481a5'} == {'017a92c34f8...6d050ff481a5'}
L239 stored["draft"] == revisions[draft] → 'd2743fcdd756...60c18c381118b' == 'd2743fcdd756...60c18c381118b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd2743fcdd756...60c18c381118b' == 'd2743fcdd756...60c18c381118b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c01ff69bb181...63a8e2166e229' == 'c01ff69bb181...63a8e2166e229'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c01ff69bb181...63a8e2166e229' == 'c01ff69bb181...63a8e2166e229'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
