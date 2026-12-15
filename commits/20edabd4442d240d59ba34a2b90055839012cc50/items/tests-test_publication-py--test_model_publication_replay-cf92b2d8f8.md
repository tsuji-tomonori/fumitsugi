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
L247 stored["published"] == revisions[published] → '85b713794c94...d852a2bf2c3d0' == '85b713794c94...d852a2bf2c3d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85b713794c9...852a2bf2c3d0'} == {'85b713794c9...852a2bf2c3d0'}
L246 stored["draft"] == revisions[draft] → '424889436de2...2706f0e8a8467' == '424889436de2...2706f0e8a8467'
L247 stored["published"] == revisions[published] → '85b713794c94...d852a2bf2c3d0' == '85b713794c94...d852a2bf2c3d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85b713794c9...852a2bf2c3d0'} == {'85b713794c9...852a2bf2c3d0'}
L246 stored["draft"] == revisions[draft] → '424889436de2...2706f0e8a8467' == '424889436de2...2706f0e8a8467'
L247 stored["published"] == revisions[published] → '85b713794c94...d852a2bf2c3d0' == '85b713794c94...d852a2bf2c3d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'85b713794c9...852a2bf2c3d0'} == {'85b713794c9...852a2bf2c3d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '424889436de2...2706f0e8a8467' == '424889436de2...2706f0e8a8467'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'424889436de...852a2bf2c3d0'} == {'424889436de...852a2bf2c3d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → '6b4ff0ba6a03...39c79088e2b86' == '6b4ff0ba6a03...39c79088e2b86'
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → '6b4ff0ba6a03...39c79088e2b86' == '6b4ff0ba6a03...39c79088e2b86'
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → '5ff6e4112205...ba49d3ad53f70' == '5ff6e4112205...ba49d3ad53f70'
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → '5ff6e4112205...ba49d3ad53f70' == '5ff6e4112205...ba49d3ad53f70'
L247 stored["published"] == revisions[published] → '4a1b1ecb87c3...72d47de956048' == '4a1b1ecb87c3...72d47de956048'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...2d47de956048'} == {'4a1b1ecb87c...2d47de956048'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5ff6e4112205...ba49d3ad53f70' == '5ff6e4112205...ba49d3ad53f70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a1b1ecb87c...a49d3ad53f70'} == {'4a1b1ecb87c...a49d3ad53f70'}
L246 stored["draft"] == revisions[draft] → 'afeee833e41c...afc0bb50c99f7' == 'afeee833e41c...afc0bb50c99f7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'afeee833e41c...afc0bb50c99f7' == 'afeee833e41c...afc0bb50c99f7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f71b10911b8a...8851f7ff1be57' == 'f71b10911b8a...8851f7ff1be57'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f71b10911b8a...8851f7ff1be57' == 'f71b10911b8a...8851f7ff1be57'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
