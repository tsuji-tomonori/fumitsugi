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
L247 stored["published"] == revisions[published] → '5a3a13bce846...971c785281815' == '5a3a13bce846...971c785281815'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a3a13bce84...71c785281815'} == {'5a3a13bce84...71c785281815'}
L246 stored["draft"] == revisions[draft] → '2c2021445e87...89a03636f3b1e' == '2c2021445e87...89a03636f3b1e'
L247 stored["published"] == revisions[published] → '5a3a13bce846...971c785281815' == '5a3a13bce846...971c785281815'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a3a13bce84...71c785281815'} == {'5a3a13bce84...71c785281815'}
L246 stored["draft"] == revisions[draft] → '2c2021445e87...89a03636f3b1e' == '2c2021445e87...89a03636f3b1e'
L247 stored["published"] == revisions[published] → '5a3a13bce846...971c785281815' == '5a3a13bce846...971c785281815'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a3a13bce84...71c785281815'} == {'5a3a13bce84...71c785281815'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2c2021445e87...89a03636f3b1e' == '2c2021445e87...89a03636f3b1e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2c2021445e8...71c785281815'} == {'2c2021445e8...71c785281815'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → '0c75e475268c...631efd5e8fc7c' == '0c75e475268c...631efd5e8fc7c'
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → '0c75e475268c...631efd5e8fc7c' == '0c75e475268c...631efd5e8fc7c'
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → '86101c3cce12...874eae8b9c1cf' == '86101c3cce12...874eae8b9c1cf'
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → '86101c3cce12...874eae8b9c1cf' == '86101c3cce12...874eae8b9c1cf'
L247 stored["published"] == revisions[published] → '81b8f6289778...7acc609d10582' == '81b8f6289778...7acc609d10582'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...acc609d10582'} == {'81b8f628977...acc609d10582'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '86101c3cce12...874eae8b9c1cf' == '86101c3cce12...874eae8b9c1cf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'81b8f628977...74eae8b9c1cf'} == {'81b8f628977...74eae8b9c1cf'}
L246 stored["draft"] == revisions[draft] → '4ddb163e211b...7f38f7a865da7' == '4ddb163e211b...7f38f7a865da7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4ddb163e211b...7f38f7a865da7' == '4ddb163e211b...7f38f7a865da7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f45914fea393...5801073464595' == 'f45914fea393...5801073464595'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f45914fea393...5801073464595' == 'f45914fea393...5801073464595'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
