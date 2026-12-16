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
L247 stored["published"] == revisions[published] → 'a0bf0ffc320f...04d86f0d9529d' == 'a0bf0ffc320f...04d86f0d9529d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a0bf0ffc320...4d86f0d9529d'} == {'a0bf0ffc320...4d86f0d9529d'}
L246 stored["draft"] == revisions[draft] → '08d04e910517...a084c0731eaa1' == '08d04e910517...a084c0731eaa1'
L247 stored["published"] == revisions[published] → 'a0bf0ffc320f...04d86f0d9529d' == 'a0bf0ffc320f...04d86f0d9529d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a0bf0ffc320...4d86f0d9529d'} == {'a0bf0ffc320...4d86f0d9529d'}
L246 stored["draft"] == revisions[draft] → '08d04e910517...a084c0731eaa1' == '08d04e910517...a084c0731eaa1'
L247 stored["published"] == revisions[published] → 'a0bf0ffc320f...04d86f0d9529d' == 'a0bf0ffc320f...04d86f0d9529d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a0bf0ffc320...4d86f0d9529d'} == {'a0bf0ffc320...4d86f0d9529d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '08d04e910517...a084c0731eaa1' == '08d04e910517...a084c0731eaa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'08d04e91051...4d86f0d9529d'} == {'08d04e91051...4d86f0d9529d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → 'a4262f27b410...8092311825d7b' == 'a4262f27b410...8092311825d7b'
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → 'a4262f27b410...8092311825d7b' == 'a4262f27b410...8092311825d7b'
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → '14bbc0847562...ff44ba314f8a2' == '14bbc0847562...ff44ba314f8a2'
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → '14bbc0847562...ff44ba314f8a2' == '14bbc0847562...ff44ba314f8a2'
L247 stored["published"] == revisions[published] → '726f4aedeb5d...84baea65ca544' == '726f4aedeb5d...84baea65ca544'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'726f4aedeb5...4baea65ca544'} == {'726f4aedeb5...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '14bbc0847562...ff44ba314f8a2' == '14bbc0847562...ff44ba314f8a2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'14bbc084756...4baea65ca544'} == {'14bbc084756...4baea65ca544'}
L246 stored["draft"] == revisions[draft] → '0dc6028c96d5...7a8253d9f7cdf' == '0dc6028c96d5...7a8253d9f7cdf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '0dc6028c96d5...7a8253d9f7cdf' == '0dc6028c96d5...7a8253d9f7cdf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '47c4511e4905...a3adb19bd180c' == '47c4511e4905...a3adb19bd180c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '47c4511e4905...a3adb19bd180c' == '47c4511e4905...a3adb19bd180c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
