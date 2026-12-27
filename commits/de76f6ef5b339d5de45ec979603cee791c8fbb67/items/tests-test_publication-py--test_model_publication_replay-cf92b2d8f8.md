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
L247 stored["published"] == revisions[published] → '549f11ab5d88...d29345ebbe478' == '549f11ab5d88...d29345ebbe478'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'549f11ab5d8...29345ebbe478'} == {'549f11ab5d8...29345ebbe478'}
L246 stored["draft"] == revisions[draft] → '4ea9ecb7381c...bcb9e631dc053' == '4ea9ecb7381c...bcb9e631dc053'
L247 stored["published"] == revisions[published] → '549f11ab5d88...d29345ebbe478' == '549f11ab5d88...d29345ebbe478'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'549f11ab5d8...29345ebbe478'} == {'549f11ab5d8...29345ebbe478'}
L246 stored["draft"] == revisions[draft] → '4ea9ecb7381c...bcb9e631dc053' == '4ea9ecb7381c...bcb9e631dc053'
L247 stored["published"] == revisions[published] → '549f11ab5d88...d29345ebbe478' == '549f11ab5d88...d29345ebbe478'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'549f11ab5d8...29345ebbe478'} == {'549f11ab5d8...29345ebbe478'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4ea9ecb7381c...bcb9e631dc053' == '4ea9ecb7381c...bcb9e631dc053'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4ea9ecb7381...29345ebbe478'} == {'4ea9ecb7381...29345ebbe478'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → 'aa01d060b9a7...c701213e3181c' == 'aa01d060b9a7...c701213e3181c'
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → 'aa01d060b9a7...c701213e3181c' == 'aa01d060b9a7...c701213e3181c'
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → '540af7aa90c4...6ce7fa47d96f9' == '540af7aa90c4...6ce7fa47d96f9'
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → '540af7aa90c4...6ce7fa47d96f9' == '540af7aa90c4...6ce7fa47d96f9'
L247 stored["published"] == revisions[published] → 'ccddf97a820e...e84bdf8e66c96' == 'ccddf97a820e...e84bdf8e66c96'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ccddf97a820...84bdf8e66c96'} == {'ccddf97a820...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '540af7aa90c4...6ce7fa47d96f9' == '540af7aa90c4...6ce7fa47d96f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'540af7aa90c...84bdf8e66c96'} == {'540af7aa90c...84bdf8e66c96'}
L246 stored["draft"] == revisions[draft] → '7c5d4dc6dfc4...8b513da14d800' == '7c5d4dc6dfc4...8b513da14d800'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7c5d4dc6dfc4...8b513da14d800' == '7c5d4dc6dfc4...8b513da14d800'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3fc94bcf6a58...d27c57724a6f4' == '3fc94bcf6a58...d27c57724a6f4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3fc94bcf6a58...d27c57724a6f4' == '3fc94bcf6a58...d27c57724a6f4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
