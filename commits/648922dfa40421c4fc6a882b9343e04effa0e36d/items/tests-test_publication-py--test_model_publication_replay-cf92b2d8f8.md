# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dd0843a9c9f9...daee8c7271efa' == 'dd0843a9c9f9...daee8c7271efa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd0843a9c9f...aee8c7271efa'} == {'dd0843a9c9f...aee8c7271efa'}
L246 stored["draft"] == revisions[draft] → 'cd5d99c6a01a...c28b63ace0259' == 'cd5d99c6a01a...c28b63ace0259'
L247 stored["published"] == revisions[published] → 'dd0843a9c9f9...daee8c7271efa' == 'dd0843a9c9f9...daee8c7271efa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd0843a9c9f...aee8c7271efa'} == {'dd0843a9c9f...aee8c7271efa'}
L246 stored["draft"] == revisions[draft] → 'cd5d99c6a01a...c28b63ace0259' == 'cd5d99c6a01a...c28b63ace0259'
L247 stored["published"] == revisions[published] → 'dd0843a9c9f9...daee8c7271efa' == 'dd0843a9c9f9...daee8c7271efa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd0843a9c9f...aee8c7271efa'} == {'dd0843a9c9f...aee8c7271efa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cd5d99c6a01a...c28b63ace0259' == 'cd5d99c6a01a...c28b63ace0259'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cd5d99c6a01...aee8c7271efa'} == {'cd5d99c6a01...aee8c7271efa'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → 'd7f75f71de4e...d057ff70d2587' == 'd7f75f71de4e...d057ff70d2587'
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → 'd7f75f71de4e...d057ff70d2587' == 'd7f75f71de4e...d057ff70d2587'
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → '22026de9257a...802d4489a76e1' == '22026de9257a...802d4489a76e1'
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → '22026de9257a...802d4489a76e1' == '22026de9257a...802d4489a76e1'
L247 stored["published"] == revisions[published] → '1bd2f8dcadbb...b1f9ac2235a39' == '1bd2f8dcadbb...b1f9ac2235a39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...1f9ac2235a39'} == {'1bd2f8dcadb...1f9ac2235a39'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '22026de9257a...802d4489a76e1' == '22026de9257a...802d4489a76e1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1bd2f8dcadb...02d4489a76e1'} == {'1bd2f8dcadb...02d4489a76e1'}
L246 stored["draft"] == revisions[draft] → 'aeb4b81f83ab...85ec178563019' == 'aeb4b81f83ab...85ec178563019'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'aeb4b81f83ab...85ec178563019' == 'aeb4b81f83ab...85ec178563019'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '02b14bbe799e...a712546f551cd' == '02b14bbe799e...a712546f551cd'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '02b14bbe799e...a712546f551cd' == '02b14bbe799e...a712546f551cd'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
