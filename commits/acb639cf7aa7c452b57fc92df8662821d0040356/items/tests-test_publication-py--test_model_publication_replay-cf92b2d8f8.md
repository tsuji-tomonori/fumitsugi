# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'f7f4abda93cc...86e76625368bd' == 'f7f4abda93cc...86e76625368bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7f4abda93c...6e76625368bd'} == {'f7f4abda93c...6e76625368bd'}
L239 stored["draft"] == revisions[draft] → '4b2a3235199a...f20f02d496305' == '4b2a3235199a...f20f02d496305'
L240 stored["published"] == revisions[published] → 'f7f4abda93cc...86e76625368bd' == 'f7f4abda93cc...86e76625368bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7f4abda93c...6e76625368bd'} == {'f7f4abda93c...6e76625368bd'}
L239 stored["draft"] == revisions[draft] → '4b2a3235199a...f20f02d496305' == '4b2a3235199a...f20f02d496305'
L240 stored["published"] == revisions[published] → 'f7f4abda93cc...86e76625368bd' == 'f7f4abda93cc...86e76625368bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7f4abda93c...6e76625368bd'} == {'f7f4abda93c...6e76625368bd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4b2a3235199a...f20f02d496305' == '4b2a3235199a...f20f02d496305'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4b2a3235199...6e76625368bd'} == {'4b2a3235199...6e76625368bd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → 'cfa4c9eda1e3...7bb63db9feb58' == 'cfa4c9eda1e3...7bb63db9feb58'
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → 'cfa4c9eda1e3...7bb63db9feb58' == 'cfa4c9eda1e3...7bb63db9feb58'
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → '017e5258684a...db8574cd9df30' == '017e5258684a...db8574cd9df30'
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → '017e5258684a...db8574cd9df30' == '017e5258684a...db8574cd9df30'
L240 stored["published"] == revisions[published] → '64ce79ffe886...084a2501d1435' == '64ce79ffe886...084a2501d1435'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64ce79ffe88...84a2501d1435'} == {'64ce79ffe88...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '017e5258684a...db8574cd9df30' == '017e5258684a...db8574cd9df30'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'017e5258684...84a2501d1435'} == {'017e5258684...84a2501d1435'}
L239 stored["draft"] == revisions[draft] → '93211369ef13...85cda359ad583' == '93211369ef13...85cda359ad583'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '93211369ef13...85cda359ad583' == '93211369ef13...85cda359ad583'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '696cd0a70508...d604f96c4264b' == '696cd0a70508...d604f96c4264b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '696cd0a70508...d604f96c4264b' == '696cd0a70508...d604f96c4264b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
