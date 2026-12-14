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
L240 stored["published"] == revisions[published] → '16b6da291802...3a9585380c79f' == '16b6da291802...3a9585380c79f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16b6da29180...a9585380c79f'} == {'16b6da29180...a9585380c79f'}
L239 stored["draft"] == revisions[draft] → '10cb62d9b67d...390b26b223f50' == '10cb62d9b67d...390b26b223f50'
L240 stored["published"] == revisions[published] → '16b6da291802...3a9585380c79f' == '16b6da291802...3a9585380c79f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16b6da29180...a9585380c79f'} == {'16b6da29180...a9585380c79f'}
L239 stored["draft"] == revisions[draft] → '10cb62d9b67d...390b26b223f50' == '10cb62d9b67d...390b26b223f50'
L240 stored["published"] == revisions[published] → '16b6da291802...3a9585380c79f' == '16b6da291802...3a9585380c79f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16b6da29180...a9585380c79f'} == {'16b6da29180...a9585380c79f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '10cb62d9b67d...390b26b223f50' == '10cb62d9b67d...390b26b223f50'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'10cb62d9b67...a9585380c79f'} == {'10cb62d9b67...a9585380c79f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → 'b747052f3dc6...8f28915a1dbae' == 'b747052f3dc6...8f28915a1dbae'
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → 'b747052f3dc6...8f28915a1dbae' == 'b747052f3dc6...8f28915a1dbae'
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → 'ae21d874167b...d2628daca149f' == 'ae21d874167b...d2628daca149f'
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → 'ae21d874167b...d2628daca149f' == 'ae21d874167b...d2628daca149f'
L240 stored["published"] == revisions[published] → '8ae2ef1a61b8...a19f11afd92e5' == '8ae2ef1a61b8...a19f11afd92e5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...19f11afd92e5'} == {'8ae2ef1a61b...19f11afd92e5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ae21d874167b...d2628daca149f' == 'ae21d874167b...d2628daca149f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8ae2ef1a61b...2628daca149f'} == {'8ae2ef1a61b...2628daca149f'}
L239 stored["draft"] == revisions[draft] → 'a77f0171c923...9d6da2ea00242' == 'a77f0171c923...9d6da2ea00242'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a77f0171c923...9d6da2ea00242' == 'a77f0171c923...9d6da2ea00242'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8d81fe4dff4b...7250afa7c8578' == '8d81fe4dff4b...7250afa7c8578'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8d81fe4dff4b...7250afa7c8578' == '8d81fe4dff4b...7250afa7c8578'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
