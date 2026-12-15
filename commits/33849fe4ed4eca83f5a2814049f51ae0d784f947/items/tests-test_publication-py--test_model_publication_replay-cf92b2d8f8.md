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
L247 stored["published"] == revisions[published] → 'ce7310d180ad...0eed799f42c2c' == 'ce7310d180ad...0eed799f42c2c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce7310d180a...eed799f42c2c'} == {'ce7310d180a...eed799f42c2c'}
L246 stored["draft"] == revisions[draft] → '5680974f9797...526f46ae4ffd8' == '5680974f9797...526f46ae4ffd8'
L247 stored["published"] == revisions[published] → 'ce7310d180ad...0eed799f42c2c' == 'ce7310d180ad...0eed799f42c2c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce7310d180a...eed799f42c2c'} == {'ce7310d180a...eed799f42c2c'}
L246 stored["draft"] == revisions[draft] → '5680974f9797...526f46ae4ffd8' == '5680974f9797...526f46ae4ffd8'
L247 stored["published"] == revisions[published] → 'ce7310d180ad...0eed799f42c2c' == 'ce7310d180ad...0eed799f42c2c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ce7310d180a...eed799f42c2c'} == {'ce7310d180a...eed799f42c2c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5680974f9797...526f46ae4ffd8' == '5680974f9797...526f46ae4ffd8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5680974f979...eed799f42c2c'} == {'5680974f979...eed799f42c2c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → '65db6b430f1a...c4777ebf5afae' == '65db6b430f1a...c4777ebf5afae'
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → '65db6b430f1a...c4777ebf5afae' == '65db6b430f1a...c4777ebf5afae'
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → '4f47acfb8d42...563fce1ed7c29' == '4f47acfb8d42...563fce1ed7c29'
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → '4f47acfb8d42...563fce1ed7c29' == '4f47acfb8d42...563fce1ed7c29'
L247 stored["published"] == revisions[published] → '53396f8931e1...be52eec6f1cb6' == '53396f8931e1...be52eec6f1cb6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'53396f8931e...e52eec6f1cb6'} == {'53396f8931e...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4f47acfb8d42...563fce1ed7c29' == '4f47acfb8d42...563fce1ed7c29'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4f47acfb8d4...e52eec6f1cb6'} == {'4f47acfb8d4...e52eec6f1cb6'}
L246 stored["draft"] == revisions[draft] → '1eb8d2240bc2...407b6ae84a753' == '1eb8d2240bc2...407b6ae84a753'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1eb8d2240bc2...407b6ae84a753' == '1eb8d2240bc2...407b6ae84a753'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd54f0e89d987...ac065a0db90e0' == 'd54f0e89d987...ac065a0db90e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd54f0e89d987...ac065a0db90e0' == 'd54f0e89d987...ac065a0db90e0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
