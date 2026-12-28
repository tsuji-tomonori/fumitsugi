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
L247 stored["published"] == revisions[published] → '649b0fbce4eb...920b360253556' == '649b0fbce4eb...920b360253556'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'649b0fbce4e...20b360253556'} == {'649b0fbce4e...20b360253556'}
L246 stored["draft"] == revisions[draft] → '3447b8c1ab76...0714b8615f693' == '3447b8c1ab76...0714b8615f693'
L247 stored["published"] == revisions[published] → '649b0fbce4eb...920b360253556' == '649b0fbce4eb...920b360253556'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'649b0fbce4e...20b360253556'} == {'649b0fbce4e...20b360253556'}
L246 stored["draft"] == revisions[draft] → '3447b8c1ab76...0714b8615f693' == '3447b8c1ab76...0714b8615f693'
L247 stored["published"] == revisions[published] → '649b0fbce4eb...920b360253556' == '649b0fbce4eb...920b360253556'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'649b0fbce4e...20b360253556'} == {'649b0fbce4e...20b360253556'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3447b8c1ab76...0714b8615f693' == '3447b8c1ab76...0714b8615f693'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3447b8c1ab7...20b360253556'} == {'3447b8c1ab7...20b360253556'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → '8fcda53b2920...deddc9be984ba' == '8fcda53b2920...deddc9be984ba'
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → '8fcda53b2920...deddc9be984ba' == '8fcda53b2920...deddc9be984ba'
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → '5beb5c6d4f66...00a07e64e6f71' == '5beb5c6d4f66...00a07e64e6f71'
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → '5beb5c6d4f66...00a07e64e6f71' == '5beb5c6d4f66...00a07e64e6f71'
L247 stored["published"] == revisions[published] → 'c87cb2e47f6c...ec9baace9b474' == 'c87cb2e47f6c...ec9baace9b474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c87cb2e47f6...c9baace9b474'} == {'c87cb2e47f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5beb5c6d4f66...00a07e64e6f71' == '5beb5c6d4f66...00a07e64e6f71'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5beb5c6d4f6...c9baace9b474'} == {'5beb5c6d4f6...c9baace9b474'}
L246 stored["draft"] == revisions[draft] → 'a11725ba8aaa...0f11a468cf735' == 'a11725ba8aaa...0f11a468cf735'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a11725ba8aaa...0f11a468cf735' == 'a11725ba8aaa...0f11a468cf735'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bc19520b2d40...fef34e37907a9' == 'bc19520b2d40...fef34e37907a9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bc19520b2d40...fef34e37907a9' == 'bc19520b2d40...fef34e37907a9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
