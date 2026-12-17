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
L247 stored["published"] == revisions[published] → '70d828da08da...3c8cd31c83e23' == '70d828da08da...3c8cd31c83e23'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'70d828da08d...c8cd31c83e23'} == {'70d828da08d...c8cd31c83e23'}
L246 stored["draft"] == revisions[draft] → '97555011f676...d2a340ee56f58' == '97555011f676...d2a340ee56f58'
L247 stored["published"] == revisions[published] → '70d828da08da...3c8cd31c83e23' == '70d828da08da...3c8cd31c83e23'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'70d828da08d...c8cd31c83e23'} == {'70d828da08d...c8cd31c83e23'}
L246 stored["draft"] == revisions[draft] → '97555011f676...d2a340ee56f58' == '97555011f676...d2a340ee56f58'
L247 stored["published"] == revisions[published] → '70d828da08da...3c8cd31c83e23' == '70d828da08da...3c8cd31c83e23'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'70d828da08d...c8cd31c83e23'} == {'70d828da08d...c8cd31c83e23'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '97555011f676...d2a340ee56f58' == '97555011f676...d2a340ee56f58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'70d828da08d...2a340ee56f58'} == {'70d828da08d...2a340ee56f58'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → '50c821267e84...94c4eb05794ae' == '50c821267e84...94c4eb05794ae'
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → '50c821267e84...94c4eb05794ae' == '50c821267e84...94c4eb05794ae'
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → 'c737e4bf06d4...7f3375cf003f1' == 'c737e4bf06d4...7f3375cf003f1'
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → 'c737e4bf06d4...7f3375cf003f1' == 'c737e4bf06d4...7f3375cf003f1'
L247 stored["published"] == revisions[published] → '62bc7ef8771b...cfedfea8ccbce' == '62bc7ef8771b...cfedfea8ccbce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...fedfea8ccbce'} == {'62bc7ef8771...fedfea8ccbce'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c737e4bf06d4...7f3375cf003f1' == 'c737e4bf06d4...7f3375cf003f1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'62bc7ef8771...f3375cf003f1'} == {'62bc7ef8771...f3375cf003f1'}
L246 stored["draft"] == revisions[draft] → '7c9c43fce349...dda02431585f8' == '7c9c43fce349...dda02431585f8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7c9c43fce349...dda02431585f8' == '7c9c43fce349...dda02431585f8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a517a112c144...6cbbbf23d59e0' == 'a517a112c144...6cbbbf23d59e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a517a112c144...6cbbbf23d59e0' == 'a517a112c144...6cbbbf23d59e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
