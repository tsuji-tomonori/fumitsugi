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
L247 stored["published"] == revisions[published] → 'b93b4d030f88...5f160f4592ce4' == 'b93b4d030f88...5f160f4592ce4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b93b4d030f8...f160f4592ce4'} == {'b93b4d030f8...f160f4592ce4'}
L246 stored["draft"] == revisions[draft] → '0f05f775ef75...31796dada8187' == '0f05f775ef75...31796dada8187'
L247 stored["published"] == revisions[published] → 'b93b4d030f88...5f160f4592ce4' == 'b93b4d030f88...5f160f4592ce4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b93b4d030f8...f160f4592ce4'} == {'b93b4d030f8...f160f4592ce4'}
L246 stored["draft"] == revisions[draft] → '0f05f775ef75...31796dada8187' == '0f05f775ef75...31796dada8187'
L247 stored["published"] == revisions[published] → 'b93b4d030f88...5f160f4592ce4' == 'b93b4d030f88...5f160f4592ce4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b93b4d030f8...f160f4592ce4'} == {'b93b4d030f8...f160f4592ce4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0f05f775ef75...31796dada8187' == '0f05f775ef75...31796dada8187'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0f05f775ef7...f160f4592ce4'} == {'0f05f775ef7...f160f4592ce4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → 'f6ba6f8f13a1...6cac5fd6a9b37' == 'f6ba6f8f13a1...6cac5fd6a9b37'
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → 'f6ba6f8f13a1...6cac5fd6a9b37' == 'f6ba6f8f13a1...6cac5fd6a9b37'
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → '0b02ea50dbac...91b2f196a79a7' == '0b02ea50dbac...91b2f196a79a7'
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → '0b02ea50dbac...91b2f196a79a7' == '0b02ea50dbac...91b2f196a79a7'
L247 stored["published"] == revisions[published] → '79d4cb3b5cb1...f32a5ae796a20' == '79d4cb3b5cb1...f32a5ae796a20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79d4cb3b5cb...32a5ae796a20'} == {'79d4cb3b5cb...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0b02ea50dbac...91b2f196a79a7' == '0b02ea50dbac...91b2f196a79a7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b02ea50dba...32a5ae796a20'} == {'0b02ea50dba...32a5ae796a20'}
L246 stored["draft"] == revisions[draft] → '50ec17f7fbf7...201a87f3a12bf' == '50ec17f7fbf7...201a87f3a12bf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '50ec17f7fbf7...201a87f3a12bf' == '50ec17f7fbf7...201a87f3a12bf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ea6d474d3730...770806da002ca' == 'ea6d474d3730...770806da002ca'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ea6d474d3730...770806da002ca' == 'ea6d474d3730...770806da002ca'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
