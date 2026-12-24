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
L247 stored["published"] == revisions[published] → 'a529d5bb5e8f...0df98cb62f15e' == 'a529d5bb5e8f...0df98cb62f15e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a529d5bb5e8...df98cb62f15e'} == {'a529d5bb5e8...df98cb62f15e'}
L246 stored["draft"] == revisions[draft] → '2494df401c2a...baac69f4143d4' == '2494df401c2a...baac69f4143d4'
L247 stored["published"] == revisions[published] → 'a529d5bb5e8f...0df98cb62f15e' == 'a529d5bb5e8f...0df98cb62f15e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a529d5bb5e8...df98cb62f15e'} == {'a529d5bb5e8...df98cb62f15e'}
L246 stored["draft"] == revisions[draft] → '2494df401c2a...baac69f4143d4' == '2494df401c2a...baac69f4143d4'
L247 stored["published"] == revisions[published] → 'a529d5bb5e8f...0df98cb62f15e' == 'a529d5bb5e8f...0df98cb62f15e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a529d5bb5e8...df98cb62f15e'} == {'a529d5bb5e8...df98cb62f15e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2494df401c2a...baac69f4143d4' == '2494df401c2a...baac69f4143d4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2494df401c2...df98cb62f15e'} == {'2494df401c2...df98cb62f15e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → '1455587707f0...4dd2f8d9e0da6' == '1455587707f0...4dd2f8d9e0da6'
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → '1455587707f0...4dd2f8d9e0da6' == '1455587707f0...4dd2f8d9e0da6'
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → '6e7b5ae6ea5f...c2f3a4dcef4ee' == '6e7b5ae6ea5f...c2f3a4dcef4ee'
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → '6e7b5ae6ea5f...c2f3a4dcef4ee' == '6e7b5ae6ea5f...c2f3a4dcef4ee'
L247 stored["published"] == revisions[published] → 'd7e27bb89539...a75b4fe46aa84' == 'd7e27bb89539...a75b4fe46aa84'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7e27bb8953...75b4fe46aa84'} == {'d7e27bb8953...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6e7b5ae6ea5f...c2f3a4dcef4ee' == '6e7b5ae6ea5f...c2f3a4dcef4ee'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e7b5ae6ea5...75b4fe46aa84'} == {'6e7b5ae6ea5...75b4fe46aa84'}
L246 stored["draft"] == revisions[draft] → '2b4873749981...39cab9dc1e72c' == '2b4873749981...39cab9dc1e72c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2b4873749981...39cab9dc1e72c' == '2b4873749981...39cab9dc1e72c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4b0b3015d8a0...91cdda712d3c7' == '4b0b3015d8a0...91cdda712d3c7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4b0b3015d8a0...91cdda712d3c7' == '4b0b3015d8a0...91cdda712d3c7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
