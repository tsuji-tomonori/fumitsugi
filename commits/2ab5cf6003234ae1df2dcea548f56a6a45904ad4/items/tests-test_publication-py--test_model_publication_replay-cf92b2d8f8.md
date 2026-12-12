# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'b2f24c73f0c8...5d73a44ac4506' == 'b2f24c73f0c8...5d73a44ac4506'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b2f24c73f0c...d73a44ac4506'} == {'b2f24c73f0c...d73a44ac4506'}
L204 stored["draft"] == revisions[draft] → '2371c465f793...4d118fee02adc' == '2371c465f793...4d118fee02adc'
L205 stored["published"] == revisions[published] → 'b2f24c73f0c8...5d73a44ac4506' == 'b2f24c73f0c8...5d73a44ac4506'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b2f24c73f0c...d73a44ac4506'} == {'b2f24c73f0c...d73a44ac4506'}
L204 stored["draft"] == revisions[draft] → '2371c465f793...4d118fee02adc' == '2371c465f793...4d118fee02adc'
L205 stored["published"] == revisions[published] → 'b2f24c73f0c8...5d73a44ac4506' == 'b2f24c73f0c8...5d73a44ac4506'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b2f24c73f0c...d73a44ac4506'} == {'b2f24c73f0c...d73a44ac4506'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2371c465f793...4d118fee02adc' == '2371c465f793...4d118fee02adc'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2371c465f79...d73a44ac4506'} == {'2371c465f79...d73a44ac4506'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → '9be7f72ff7f6...a1c3fb974e70f' == '9be7f72ff7f6...a1c3fb974e70f'
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → '9be7f72ff7f6...a1c3fb974e70f' == '9be7f72ff7f6...a1c3fb974e70f'
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → '2e544efa20b1...b94ff8f75207d' == '2e544efa20b1...b94ff8f75207d'
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → '2e544efa20b1...b94ff8f75207d' == '2e544efa20b1...b94ff8f75207d'
L205 stored["published"] == revisions[published] → 'f17aa189151c...7cc036155eb77' == 'f17aa189151c...7cc036155eb77'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f17aa189151...cc036155eb77'} == {'f17aa189151...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '2e544efa20b1...b94ff8f75207d' == '2e544efa20b1...b94ff8f75207d'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e544efa20b...cc036155eb77'} == {'2e544efa20b...cc036155eb77'}
L204 stored["draft"] == revisions[draft] → 'f11353554536...85dd333a37406' == 'f11353554536...85dd333a37406'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → 'f11353554536...85dd333a37406' == 'f11353554536...85dd333a37406'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '4a7a0deca9f5...b5118e83726ef' == '4a7a0deca9f5...b5118e83726ef'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '4a7a0deca9f5...b5118e83726ef' == '4a7a0deca9f5...b5118e83726ef'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
