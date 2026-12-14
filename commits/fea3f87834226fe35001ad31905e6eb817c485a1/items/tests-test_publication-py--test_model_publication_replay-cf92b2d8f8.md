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
L240 stored["published"] == revisions[published] → 'de295a4e7798...446d4a70c89ba' == 'de295a4e7798...446d4a70c89ba'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de295a4e779...46d4a70c89ba'} == {'de295a4e779...46d4a70c89ba'}
L239 stored["draft"] == revisions[draft] → '49a3c614e919...0716013ac0a49' == '49a3c614e919...0716013ac0a49'
L240 stored["published"] == revisions[published] → 'de295a4e7798...446d4a70c89ba' == 'de295a4e7798...446d4a70c89ba'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de295a4e779...46d4a70c89ba'} == {'de295a4e779...46d4a70c89ba'}
L239 stored["draft"] == revisions[draft] → '49a3c614e919...0716013ac0a49' == '49a3c614e919...0716013ac0a49'
L240 stored["published"] == revisions[published] → 'de295a4e7798...446d4a70c89ba' == 'de295a4e7798...446d4a70c89ba'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de295a4e779...46d4a70c89ba'} == {'de295a4e779...46d4a70c89ba'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '49a3c614e919...0716013ac0a49' == '49a3c614e919...0716013ac0a49'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49a3c614e91...46d4a70c89ba'} == {'49a3c614e91...46d4a70c89ba'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → '0a63bb86a108...1e59875838759' == '0a63bb86a108...1e59875838759'
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → '0a63bb86a108...1e59875838759' == '0a63bb86a108...1e59875838759'
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → '87475d2edd0c...5d54a7b11f740' == '87475d2edd0c...5d54a7b11f740'
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → '87475d2edd0c...5d54a7b11f740' == '87475d2edd0c...5d54a7b11f740'
L240 stored["published"] == revisions[published] → '7556bb5646e7...b137bd59ffb01' == '7556bb5646e7...b137bd59ffb01'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...137bd59ffb01'} == {'7556bb5646e...137bd59ffb01'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '87475d2edd0c...5d54a7b11f740' == '87475d2edd0c...5d54a7b11f740'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7556bb5646e...d54a7b11f740'} == {'7556bb5646e...d54a7b11f740'}
L239 stored["draft"] == revisions[draft] → 'c4c0af62db1d...6c975afab8f3a' == 'c4c0af62db1d...6c975afab8f3a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c4c0af62db1d...6c975afab8f3a' == 'c4c0af62db1d...6c975afab8f3a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '40294d2bcbfb...bfb1cfe225502' == '40294d2bcbfb...bfb1cfe225502'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '40294d2bcbfb...bfb1cfe225502' == '40294d2bcbfb...bfb1cfe225502'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
