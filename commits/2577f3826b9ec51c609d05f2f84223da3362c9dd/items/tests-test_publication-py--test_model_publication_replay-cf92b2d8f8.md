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
L247 stored["published"] == revisions[published] → '4f3ed2330ebb...cc8f8b878603b' == '4f3ed2330ebb...cc8f8b878603b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f3ed2330eb...c8f8b878603b'} == {'4f3ed2330eb...c8f8b878603b'}
L246 stored["draft"] == revisions[draft] → '076cdcf338ae...4f1119c119ce1' == '076cdcf338ae...4f1119c119ce1'
L247 stored["published"] == revisions[published] → '4f3ed2330ebb...cc8f8b878603b' == '4f3ed2330ebb...cc8f8b878603b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f3ed2330eb...c8f8b878603b'} == {'4f3ed2330eb...c8f8b878603b'}
L246 stored["draft"] == revisions[draft] → '076cdcf338ae...4f1119c119ce1' == '076cdcf338ae...4f1119c119ce1'
L247 stored["published"] == revisions[published] → '4f3ed2330ebb...cc8f8b878603b' == '4f3ed2330ebb...cc8f8b878603b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f3ed2330eb...c8f8b878603b'} == {'4f3ed2330eb...c8f8b878603b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '076cdcf338ae...4f1119c119ce1' == '076cdcf338ae...4f1119c119ce1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'076cdcf338a...c8f8b878603b'} == {'076cdcf338a...c8f8b878603b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → 'b3eda5fed643...299e47bde7ad4' == 'b3eda5fed643...299e47bde7ad4'
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → 'b3eda5fed643...299e47bde7ad4' == 'b3eda5fed643...299e47bde7ad4'
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → 'd90ec8e1b0e4...af6b71a6f256d' == 'd90ec8e1b0e4...af6b71a6f256d'
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → 'd90ec8e1b0e4...af6b71a6f256d' == 'd90ec8e1b0e4...af6b71a6f256d'
L247 stored["published"] == revisions[published] → '67842743b38c...db4c540f8ea12' == '67842743b38c...db4c540f8ea12'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...b4c540f8ea12'} == {'67842743b38...b4c540f8ea12'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd90ec8e1b0e4...af6b71a6f256d' == 'd90ec8e1b0e4...af6b71a6f256d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'67842743b38...f6b71a6f256d'} == {'67842743b38...f6b71a6f256d'}
L246 stored["draft"] == revisions[draft] → '1c5b660722f9...0a29157b26d60' == '1c5b660722f9...0a29157b26d60'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1c5b660722f9...0a29157b26d60' == '1c5b660722f9...0a29157b26d60'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '10fbaf57464a...65411021c8665' == '10fbaf57464a...65411021c8665'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '10fbaf57464a...65411021c8665' == '10fbaf57464a...65411021c8665'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
