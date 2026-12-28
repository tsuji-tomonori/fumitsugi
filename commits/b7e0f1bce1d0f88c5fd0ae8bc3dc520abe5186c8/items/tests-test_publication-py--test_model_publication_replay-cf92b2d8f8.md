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
L247 stored["published"] == revisions[published] → 'd19f65346536...3190c77cc4ff8' == 'd19f65346536...3190c77cc4ff8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d19f6534653...190c77cc4ff8'} == {'d19f6534653...190c77cc4ff8'}
L246 stored["draft"] == revisions[draft] → 'dfedcef55035...3819d9c9f9b54' == 'dfedcef55035...3819d9c9f9b54'
L247 stored["published"] == revisions[published] → 'd19f65346536...3190c77cc4ff8' == 'd19f65346536...3190c77cc4ff8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d19f6534653...190c77cc4ff8'} == {'d19f6534653...190c77cc4ff8'}
L246 stored["draft"] == revisions[draft] → 'dfedcef55035...3819d9c9f9b54' == 'dfedcef55035...3819d9c9f9b54'
L247 stored["published"] == revisions[published] → 'd19f65346536...3190c77cc4ff8' == 'd19f65346536...3190c77cc4ff8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d19f6534653...190c77cc4ff8'} == {'d19f6534653...190c77cc4ff8'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dfedcef55035...3819d9c9f9b54' == 'dfedcef55035...3819d9c9f9b54'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d19f6534653...819d9c9f9b54'} == {'d19f6534653...819d9c9f9b54'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → '3c868528206c...6914e7d79dd5a' == '3c868528206c...6914e7d79dd5a'
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → '3c868528206c...6914e7d79dd5a' == '3c868528206c...6914e7d79dd5a'
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → 'b7a9e15c1470...8cf424b5efd21' == 'b7a9e15c1470...8cf424b5efd21'
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → 'b7a9e15c1470...8cf424b5efd21' == 'b7a9e15c1470...8cf424b5efd21'
L247 stored["published"] == revisions[published] → 'bcf362392cec...c42f9124ca0ae' == 'bcf362392cec...c42f9124ca0ae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bcf362392ce...42f9124ca0ae'} == {'bcf362392ce...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b7a9e15c1470...8cf424b5efd21' == 'b7a9e15c1470...8cf424b5efd21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b7a9e15c147...42f9124ca0ae'} == {'b7a9e15c147...42f9124ca0ae'}
L246 stored["draft"] == revisions[draft] → '19ac293d70c3...61c51b5e962d6' == '19ac293d70c3...61c51b5e962d6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '19ac293d70c3...61c51b5e962d6' == '19ac293d70c3...61c51b5e962d6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '699082cc33de...80b4d58d3333b' == '699082cc33de...80b4d58d3333b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '699082cc33de...80b4d58d3333b' == '699082cc33de...80b4d58d3333b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
