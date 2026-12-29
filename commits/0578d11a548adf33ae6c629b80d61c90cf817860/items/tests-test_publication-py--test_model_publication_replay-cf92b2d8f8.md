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
L247 stored["published"] == revisions[published] → '2469a5e4b16a...213eef7d951e6' == '2469a5e4b16a...213eef7d951e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2469a5e4b16...13eef7d951e6'} == {'2469a5e4b16...13eef7d951e6'}
L246 stored["draft"] == revisions[draft] → '1893c5cb245a...304a2bce418ca' == '1893c5cb245a...304a2bce418ca'
L247 stored["published"] == revisions[published] → '2469a5e4b16a...213eef7d951e6' == '2469a5e4b16a...213eef7d951e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2469a5e4b16...13eef7d951e6'} == {'2469a5e4b16...13eef7d951e6'}
L246 stored["draft"] == revisions[draft] → '1893c5cb245a...304a2bce418ca' == '1893c5cb245a...304a2bce418ca'
L247 stored["published"] == revisions[published] → '2469a5e4b16a...213eef7d951e6' == '2469a5e4b16a...213eef7d951e6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2469a5e4b16...13eef7d951e6'} == {'2469a5e4b16...13eef7d951e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1893c5cb245a...304a2bce418ca' == '1893c5cb245a...304a2bce418ca'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1893c5cb245...13eef7d951e6'} == {'1893c5cb245...13eef7d951e6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → '710257d881ac...6f25eeb406f44' == '710257d881ac...6f25eeb406f44'
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → '710257d881ac...6f25eeb406f44' == '710257d881ac...6f25eeb406f44'
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → 'df402cabdc0d...ca88889fa71d7' == 'df402cabdc0d...ca88889fa71d7'
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → 'df402cabdc0d...ca88889fa71d7' == 'df402cabdc0d...ca88889fa71d7'
L247 stored["published"] == revisions[published] → '4c48f920df0a...7fabb055680bc' == '4c48f920df0a...7fabb055680bc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...fabb055680bc'} == {'4c48f920df0...fabb055680bc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'df402cabdc0d...ca88889fa71d7' == 'df402cabdc0d...ca88889fa71d7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c48f920df0...a88889fa71d7'} == {'4c48f920df0...a88889fa71d7'}
L246 stored["draft"] == revisions[draft] → '75f6435f4fa8...ab8c4ed7dd096' == '75f6435f4fa8...ab8c4ed7dd096'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '75f6435f4fa8...ab8c4ed7dd096' == '75f6435f4fa8...ab8c4ed7dd096'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '078f8d230e6a...51b1e9cb4b5a9' == '078f8d230e6a...51b1e9cb4b5a9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '078f8d230e6a...51b1e9cb4b5a9' == '078f8d230e6a...51b1e9cb4b5a9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
