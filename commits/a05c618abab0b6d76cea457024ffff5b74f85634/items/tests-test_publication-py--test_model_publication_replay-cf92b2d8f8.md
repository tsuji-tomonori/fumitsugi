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
L247 stored["published"] == revisions[published] → '3469a2afd942...6dc36a87b0b2b' == '3469a2afd942...6dc36a87b0b2b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3469a2afd94...dc36a87b0b2b'} == {'3469a2afd94...dc36a87b0b2b'}
L246 stored["draft"] == revisions[draft] → '29b61b9a7286...de4f04208d126' == '29b61b9a7286...de4f04208d126'
L247 stored["published"] == revisions[published] → '3469a2afd942...6dc36a87b0b2b' == '3469a2afd942...6dc36a87b0b2b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3469a2afd94...dc36a87b0b2b'} == {'3469a2afd94...dc36a87b0b2b'}
L246 stored["draft"] == revisions[draft] → '29b61b9a7286...de4f04208d126' == '29b61b9a7286...de4f04208d126'
L247 stored["published"] == revisions[published] → '3469a2afd942...6dc36a87b0b2b' == '3469a2afd942...6dc36a87b0b2b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3469a2afd94...dc36a87b0b2b'} == {'3469a2afd94...dc36a87b0b2b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '29b61b9a7286...de4f04208d126' == '29b61b9a7286...de4f04208d126'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'29b61b9a728...dc36a87b0b2b'} == {'29b61b9a728...dc36a87b0b2b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → 'b81f598f32b7...ade26f4075b78' == 'b81f598f32b7...ade26f4075b78'
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → 'b81f598f32b7...ade26f4075b78' == 'b81f598f32b7...ade26f4075b78'
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → '3ee84e017850...4ff12abeb9100' == '3ee84e017850...4ff12abeb9100'
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → '3ee84e017850...4ff12abeb9100' == '3ee84e017850...4ff12abeb9100'
L247 stored["published"] == revisions[published] → 'a8764d583291...84e885f7e734b' == 'a8764d583291...84e885f7e734b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8764d58329...4e885f7e734b'} == {'a8764d58329...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3ee84e017850...4ff12abeb9100' == '3ee84e017850...4ff12abeb9100'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3ee84e01785...4e885f7e734b'} == {'3ee84e01785...4e885f7e734b'}
L246 stored["draft"] == revisions[draft] → '3c867382c9c0...885db05944aa9' == '3c867382c9c0...885db05944aa9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3c867382c9c0...885db05944aa9' == '3c867382c9c0...885db05944aa9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '50e154872cd2...d5355c74add8b' == '50e154872cd2...d5355c74add8b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '50e154872cd2...d5355c74add8b' == '50e154872cd2...d5355c74add8b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
