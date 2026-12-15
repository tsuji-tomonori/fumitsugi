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
L247 stored["published"] == revisions[published] → 'd2290271a2aa...efe15371f0709' == 'd2290271a2aa...efe15371f0709'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2290271a2a...fe15371f0709'} == {'d2290271a2a...fe15371f0709'}
L246 stored["draft"] == revisions[draft] → 'dcc289b05b6b...44e7e16585e6b' == 'dcc289b05b6b...44e7e16585e6b'
L247 stored["published"] == revisions[published] → 'd2290271a2aa...efe15371f0709' == 'd2290271a2aa...efe15371f0709'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2290271a2a...fe15371f0709'} == {'d2290271a2a...fe15371f0709'}
L246 stored["draft"] == revisions[draft] → 'dcc289b05b6b...44e7e16585e6b' == 'dcc289b05b6b...44e7e16585e6b'
L247 stored["published"] == revisions[published] → 'd2290271a2aa...efe15371f0709' == 'd2290271a2aa...efe15371f0709'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2290271a2a...fe15371f0709'} == {'d2290271a2a...fe15371f0709'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dcc289b05b6b...44e7e16585e6b' == 'dcc289b05b6b...44e7e16585e6b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d2290271a2a...4e7e16585e6b'} == {'d2290271a2a...4e7e16585e6b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → '660f697ad0fe...0f96c2562c863' == '660f697ad0fe...0f96c2562c863'
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → '660f697ad0fe...0f96c2562c863' == '660f697ad0fe...0f96c2562c863'
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → 'a0038ad89ddd...7b48924415aaa' == 'a0038ad89ddd...7b48924415aaa'
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → 'a0038ad89ddd...7b48924415aaa' == 'a0038ad89ddd...7b48924415aaa'
L247 stored["published"] == revisions[published] → '43b1cea4887d...b1c2f7cdc0cfc' == '43b1cea4887d...b1c2f7cdc0cfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...1c2f7cdc0cfc'} == {'43b1cea4887...1c2f7cdc0cfc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a0038ad89ddd...7b48924415aaa' == 'a0038ad89ddd...7b48924415aaa'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43b1cea4887...b48924415aaa'} == {'43b1cea4887...b48924415aaa'}
L246 stored["draft"] == revisions[draft] → '4f4b39de49f2...28bba15d24250' == '4f4b39de49f2...28bba15d24250'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4f4b39de49f2...28bba15d24250' == '4f4b39de49f2...28bba15d24250'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd60cdc26fd1d...7d8989dfba327' == 'd60cdc26fd1d...7d8989dfba327'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd60cdc26fd1d...7d8989dfba327' == 'd60cdc26fd1d...7d8989dfba327'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
