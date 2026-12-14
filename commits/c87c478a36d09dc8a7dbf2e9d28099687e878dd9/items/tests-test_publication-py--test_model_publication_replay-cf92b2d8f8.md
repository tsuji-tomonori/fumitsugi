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
L240 stored["published"] == revisions[published] → '85a585e71e70...4f5656a4d7818' == '85a585e71e70...4f5656a4d7818'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85a585e71e7...f5656a4d7818'} == {'85a585e71e7...f5656a4d7818'}
L239 stored["draft"] == revisions[draft] → 'a2d4c9a0235b...64ed1950a9d66' == 'a2d4c9a0235b...64ed1950a9d66'
L240 stored["published"] == revisions[published] → '85a585e71e70...4f5656a4d7818' == '85a585e71e70...4f5656a4d7818'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85a585e71e7...f5656a4d7818'} == {'85a585e71e7...f5656a4d7818'}
L239 stored["draft"] == revisions[draft] → 'a2d4c9a0235b...64ed1950a9d66' == 'a2d4c9a0235b...64ed1950a9d66'
L240 stored["published"] == revisions[published] → '85a585e71e70...4f5656a4d7818' == '85a585e71e70...4f5656a4d7818'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85a585e71e7...f5656a4d7818'} == {'85a585e71e7...f5656a4d7818'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a2d4c9a0235b...64ed1950a9d66' == 'a2d4c9a0235b...64ed1950a9d66'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85a585e71e7...4ed1950a9d66'} == {'85a585e71e7...4ed1950a9d66'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → '98bfc7e4213e...c32b62e1b78da' == '98bfc7e4213e...c32b62e1b78da'
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → '98bfc7e4213e...c32b62e1b78da' == '98bfc7e4213e...c32b62e1b78da'
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → '0494c22b7e21...6f7b820634735' == '0494c22b7e21...6f7b820634735'
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → '0494c22b7e21...6f7b820634735' == '0494c22b7e21...6f7b820634735'
L240 stored["published"] == revisions[published] → '6e59d5537d20...56ecd17c7a59a' == '6e59d5537d20...56ecd17c7a59a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e59d5537d2...6ecd17c7a59a'} == {'6e59d5537d2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0494c22b7e21...6f7b820634735' == '0494c22b7e21...6f7b820634735'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0494c22b7e2...6ecd17c7a59a'} == {'0494c22b7e2...6ecd17c7a59a'}
L239 stored["draft"] == revisions[draft] → '3e00bea4b8cf...292909bc88bad' == '3e00bea4b8cf...292909bc88bad'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3e00bea4b8cf...292909bc88bad' == '3e00bea4b8cf...292909bc88bad'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd9536ede9465...9111a5d6bc88c' == 'd9536ede9465...9111a5d6bc88c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd9536ede9465...9111a5d6bc88c' == 'd9536ede9465...9111a5d6bc88c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
