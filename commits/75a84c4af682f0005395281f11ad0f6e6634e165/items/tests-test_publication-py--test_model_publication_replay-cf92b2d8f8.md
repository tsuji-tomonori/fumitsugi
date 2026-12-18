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
L247 stored["published"] == revisions[published] → '6beddb9c79ed...1929f7e85e7ec' == '6beddb9c79ed...1929f7e85e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6beddb9c79e...929f7e85e7ec'} == {'6beddb9c79e...929f7e85e7ec'}
L246 stored["draft"] == revisions[draft] → '194ee10f2afb...d46b314c8d177' == '194ee10f2afb...d46b314c8d177'
L247 stored["published"] == revisions[published] → '6beddb9c79ed...1929f7e85e7ec' == '6beddb9c79ed...1929f7e85e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6beddb9c79e...929f7e85e7ec'} == {'6beddb9c79e...929f7e85e7ec'}
L246 stored["draft"] == revisions[draft] → '194ee10f2afb...d46b314c8d177' == '194ee10f2afb...d46b314c8d177'
L247 stored["published"] == revisions[published] → '6beddb9c79ed...1929f7e85e7ec' == '6beddb9c79ed...1929f7e85e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6beddb9c79e...929f7e85e7ec'} == {'6beddb9c79e...929f7e85e7ec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '194ee10f2afb...d46b314c8d177' == '194ee10f2afb...d46b314c8d177'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'194ee10f2af...929f7e85e7ec'} == {'194ee10f2af...929f7e85e7ec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → '37c27f669bd4...d25e59fd67907' == '37c27f669bd4...d25e59fd67907'
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → '37c27f669bd4...d25e59fd67907' == '37c27f669bd4...d25e59fd67907'
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → '7ba309860b49...395771a59d274' == '7ba309860b49...395771a59d274'
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → '7ba309860b49...395771a59d274' == '7ba309860b49...395771a59d274'
L247 stored["published"] == revisions[published] → 'ec52ea0db7d5...203b0a93e59b7' == 'ec52ea0db7d5...203b0a93e59b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ec52ea0db7d...03b0a93e59b7'} == {'ec52ea0db7d...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7ba309860b49...395771a59d274' == '7ba309860b49...395771a59d274'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7ba309860b4...03b0a93e59b7'} == {'7ba309860b4...03b0a93e59b7'}
L246 stored["draft"] == revisions[draft] → '3f04117171b0...c6aeaf05d7442' == '3f04117171b0...c6aeaf05d7442'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3f04117171b0...c6aeaf05d7442' == '3f04117171b0...c6aeaf05d7442'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4cae97c3373f...b8748ef90d7ef' == '4cae97c3373f...b8748ef90d7ef'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4cae97c3373f...b8748ef90d7ef' == '4cae97c3373f...b8748ef90d7ef'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
