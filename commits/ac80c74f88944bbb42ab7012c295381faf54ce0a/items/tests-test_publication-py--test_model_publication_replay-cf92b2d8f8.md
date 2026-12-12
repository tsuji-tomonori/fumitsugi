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
L240 stored["published"] == revisions[published] → '2fe8bc5a6432...ca2ae330c9f21' == '2fe8bc5a6432...ca2ae330c9f21'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2fe8bc5a643...a2ae330c9f21'} == {'2fe8bc5a643...a2ae330c9f21'}
L239 stored["draft"] == revisions[draft] → '44d0e94b8ee9...a578962cdc5c3' == '44d0e94b8ee9...a578962cdc5c3'
L240 stored["published"] == revisions[published] → '2fe8bc5a6432...ca2ae330c9f21' == '2fe8bc5a6432...ca2ae330c9f21'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2fe8bc5a643...a2ae330c9f21'} == {'2fe8bc5a643...a2ae330c9f21'}
L239 stored["draft"] == revisions[draft] → '44d0e94b8ee9...a578962cdc5c3' == '44d0e94b8ee9...a578962cdc5c3'
L240 stored["published"] == revisions[published] → '2fe8bc5a6432...ca2ae330c9f21' == '2fe8bc5a6432...ca2ae330c9f21'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2fe8bc5a643...a2ae330c9f21'} == {'2fe8bc5a643...a2ae330c9f21'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '44d0e94b8ee9...a578962cdc5c3' == '44d0e94b8ee9...a578962cdc5c3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2fe8bc5a643...578962cdc5c3'} == {'2fe8bc5a643...578962cdc5c3'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → 'e22af9ce7d70...37e1f6f44652f' == 'e22af9ce7d70...37e1f6f44652f'
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → 'e22af9ce7d70...37e1f6f44652f' == 'e22af9ce7d70...37e1f6f44652f'
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → '2caade767dd4...fee12fc7ad043' == '2caade767dd4...fee12fc7ad043'
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → '2caade767dd4...fee12fc7ad043' == '2caade767dd4...fee12fc7ad043'
L240 stored["published"] == revisions[published] → '97d194a910ce...3cb1c8c8ac24f' == '97d194a910ce...3cb1c8c8ac24f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97d194a910c...cb1c8c8ac24f'} == {'97d194a910c...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2caade767dd4...fee12fc7ad043' == '2caade767dd4...fee12fc7ad043'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2caade767dd...cb1c8c8ac24f'} == {'2caade767dd...cb1c8c8ac24f'}
L239 stored["draft"] == revisions[draft] → '5924a6a6dbaa...a066533a9fe0b' == '5924a6a6dbaa...a066533a9fe0b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5924a6a6dbaa...a066533a9fe0b' == '5924a6a6dbaa...a066533a9fe0b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '35977718291e...ac6c5234f03b0' == '35977718291e...ac6c5234f03b0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '35977718291e...ac6c5234f03b0' == '35977718291e...ac6c5234f03b0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
