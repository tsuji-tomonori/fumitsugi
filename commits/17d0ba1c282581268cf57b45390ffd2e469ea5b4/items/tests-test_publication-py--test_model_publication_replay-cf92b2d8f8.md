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
L247 stored["published"] == revisions[published] → '3e96a3fb7ace...6a4582269680e' == '3e96a3fb7ace...6a4582269680e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e96a3fb7ac...a4582269680e'} == {'3e96a3fb7ac...a4582269680e'}
L246 stored["draft"] == revisions[draft] → 'b2e37853b74e...0c6c87fa4cd4b' == 'b2e37853b74e...0c6c87fa4cd4b'
L247 stored["published"] == revisions[published] → '3e96a3fb7ace...6a4582269680e' == '3e96a3fb7ace...6a4582269680e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e96a3fb7ac...a4582269680e'} == {'3e96a3fb7ac...a4582269680e'}
L246 stored["draft"] == revisions[draft] → 'b2e37853b74e...0c6c87fa4cd4b' == 'b2e37853b74e...0c6c87fa4cd4b'
L247 stored["published"] == revisions[published] → '3e96a3fb7ace...6a4582269680e' == '3e96a3fb7ace...6a4582269680e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e96a3fb7ac...a4582269680e'} == {'3e96a3fb7ac...a4582269680e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b2e37853b74e...0c6c87fa4cd4b' == 'b2e37853b74e...0c6c87fa4cd4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e96a3fb7ac...c6c87fa4cd4b'} == {'3e96a3fb7ac...c6c87fa4cd4b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → '2c477b51da82...e3b27c37c5a53' == '2c477b51da82...e3b27c37c5a53'
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → '2c477b51da82...e3b27c37c5a53' == '2c477b51da82...e3b27c37c5a53'
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → 'be42df42e12c...348df0dc8c074' == 'be42df42e12c...348df0dc8c074'
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → 'be42df42e12c...348df0dc8c074' == 'be42df42e12c...348df0dc8c074'
L247 stored["published"] == revisions[published] → 'a992893e6a17...b350e09618bec' == 'a992893e6a17...b350e09618bec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...350e09618bec'} == {'a992893e6a1...350e09618bec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'be42df42e12c...348df0dc8c074' == 'be42df42e12c...348df0dc8c074'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a992893e6a1...48df0dc8c074'} == {'a992893e6a1...48df0dc8c074'}
L246 stored["draft"] == revisions[draft] → 'abfe380c7ede...355ee43141f77' == 'abfe380c7ede...355ee43141f77'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'abfe380c7ede...355ee43141f77' == 'abfe380c7ede...355ee43141f77'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd63a4c6a6aa2...6d4b8c365eaec' == 'd63a4c6a6aa2...6d4b8c365eaec'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd63a4c6a6aa2...6d4b8c365eaec' == 'd63a4c6a6aa2...6d4b8c365eaec'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
