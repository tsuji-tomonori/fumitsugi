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
L247 stored["published"] == revisions[published] → '834f8b382325...5cbcd33eaecd0' == '834f8b382325...5cbcd33eaecd0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'834f8b38232...cbcd33eaecd0'} == {'834f8b38232...cbcd33eaecd0'}
L246 stored["draft"] == revisions[draft] → 'd0a61b48789a...5fb13c0f3f5a1' == 'd0a61b48789a...5fb13c0f3f5a1'
L247 stored["published"] == revisions[published] → '834f8b382325...5cbcd33eaecd0' == '834f8b382325...5cbcd33eaecd0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'834f8b38232...cbcd33eaecd0'} == {'834f8b38232...cbcd33eaecd0'}
L246 stored["draft"] == revisions[draft] → 'd0a61b48789a...5fb13c0f3f5a1' == 'd0a61b48789a...5fb13c0f3f5a1'
L247 stored["published"] == revisions[published] → '834f8b382325...5cbcd33eaecd0' == '834f8b382325...5cbcd33eaecd0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'834f8b38232...cbcd33eaecd0'} == {'834f8b38232...cbcd33eaecd0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd0a61b48789a...5fb13c0f3f5a1' == 'd0a61b48789a...5fb13c0f3f5a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'834f8b38232...fb13c0f3f5a1'} == {'834f8b38232...fb13c0f3f5a1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → 'aa7424fdf88d...1aea3531baf41' == 'aa7424fdf88d...1aea3531baf41'
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → 'aa7424fdf88d...1aea3531baf41' == 'aa7424fdf88d...1aea3531baf41'
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → 'bc3245eb0db5...aeace799e42da' == 'bc3245eb0db5...aeace799e42da'
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → 'bc3245eb0db5...aeace799e42da' == 'bc3245eb0db5...aeace799e42da'
L247 stored["published"] == revisions[published] → 'c3bb72726ec9...434e9fa9290a8' == 'c3bb72726ec9...434e9fa9290a8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3bb72726ec...34e9fa9290a8'} == {'c3bb72726ec...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bc3245eb0db5...aeace799e42da' == 'bc3245eb0db5...aeace799e42da'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bc3245eb0db...34e9fa9290a8'} == {'bc3245eb0db...34e9fa9290a8'}
L246 stored["draft"] == revisions[draft] → '200d80c6e75d...0796c9d824476' == '200d80c6e75d...0796c9d824476'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '200d80c6e75d...0796c9d824476' == '200d80c6e75d...0796c9d824476'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ce9a42410d8c...a46da92ae5574' == 'ce9a42410d8c...a46da92ae5574'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ce9a42410d8c...a46da92ae5574' == 'ce9a42410d8c...a46da92ae5574'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
