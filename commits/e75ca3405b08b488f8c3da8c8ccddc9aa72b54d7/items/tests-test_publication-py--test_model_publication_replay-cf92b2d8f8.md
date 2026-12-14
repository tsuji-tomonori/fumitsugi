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
L240 stored["published"] == revisions[published] → '83a31e5843ee...4d732ae88920b' == '83a31e5843ee...4d732ae88920b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83a31e5843e...d732ae88920b'} == {'83a31e5843e...d732ae88920b'}
L239 stored["draft"] == revisions[draft] → '2aa596155c1d...5d6aa09e5ed22' == '2aa596155c1d...5d6aa09e5ed22'
L240 stored["published"] == revisions[published] → '83a31e5843ee...4d732ae88920b' == '83a31e5843ee...4d732ae88920b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83a31e5843e...d732ae88920b'} == {'83a31e5843e...d732ae88920b'}
L239 stored["draft"] == revisions[draft] → '2aa596155c1d...5d6aa09e5ed22' == '2aa596155c1d...5d6aa09e5ed22'
L240 stored["published"] == revisions[published] → '83a31e5843ee...4d732ae88920b' == '83a31e5843ee...4d732ae88920b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83a31e5843e...d732ae88920b'} == {'83a31e5843e...d732ae88920b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2aa596155c1d...5d6aa09e5ed22' == '2aa596155c1d...5d6aa09e5ed22'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2aa596155c1...d732ae88920b'} == {'2aa596155c1...d732ae88920b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → 'df8287f2c46b...1574a2b59a780' == 'df8287f2c46b...1574a2b59a780'
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → 'df8287f2c46b...1574a2b59a780' == 'df8287f2c46b...1574a2b59a780'
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → 'b1b20187fa99...f2e36694bb073' == 'b1b20187fa99...f2e36694bb073'
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → 'b1b20187fa99...f2e36694bb073' == 'b1b20187fa99...f2e36694bb073'
L240 stored["published"] == revisions[published] → '17a4f5b9ad67...14057ce35ba37' == '17a4f5b9ad67...14057ce35ba37'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...4057ce35ba37'} == {'17a4f5b9ad6...4057ce35ba37'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b1b20187fa99...f2e36694bb073' == 'b1b20187fa99...f2e36694bb073'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17a4f5b9ad6...2e36694bb073'} == {'17a4f5b9ad6...2e36694bb073'}
L239 stored["draft"] == revisions[draft] → 'c670cafd6adb...00b7f2f87b128' == 'c670cafd6adb...00b7f2f87b128'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c670cafd6adb...00b7f2f87b128' == 'c670cafd6adb...00b7f2f87b128'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fa234e82b7a6...4371d0601e5fd' == 'fa234e82b7a6...4371d0601e5fd'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'fa234e82b7a6...4371d0601e5fd' == 'fa234e82b7a6...4371d0601e5fd'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
