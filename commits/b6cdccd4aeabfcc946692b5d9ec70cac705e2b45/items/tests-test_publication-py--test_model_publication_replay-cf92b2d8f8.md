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
L247 stored["published"] == revisions[published] → 'b862710181e4...e1bfe57aea3a5' == 'b862710181e4...e1bfe57aea3a5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b862710181e...1bfe57aea3a5'} == {'b862710181e...1bfe57aea3a5'}
L246 stored["draft"] == revisions[draft] → 'b0f0abecb453...7d1cd44042b88' == 'b0f0abecb453...7d1cd44042b88'
L247 stored["published"] == revisions[published] → 'b862710181e4...e1bfe57aea3a5' == 'b862710181e4...e1bfe57aea3a5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b862710181e...1bfe57aea3a5'} == {'b862710181e...1bfe57aea3a5'}
L246 stored["draft"] == revisions[draft] → 'b0f0abecb453...7d1cd44042b88' == 'b0f0abecb453...7d1cd44042b88'
L247 stored["published"] == revisions[published] → 'b862710181e4...e1bfe57aea3a5' == 'b862710181e4...e1bfe57aea3a5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b862710181e...1bfe57aea3a5'} == {'b862710181e...1bfe57aea3a5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b0f0abecb453...7d1cd44042b88' == 'b0f0abecb453...7d1cd44042b88'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b0f0abecb45...1bfe57aea3a5'} == {'b0f0abecb45...1bfe57aea3a5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → '45916e238ba6...ff7efd638b74b' == '45916e238ba6...ff7efd638b74b'
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → '45916e238ba6...ff7efd638b74b' == '45916e238ba6...ff7efd638b74b'
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → '5cc73587ec10...915af84f0a12e' == '5cc73587ec10...915af84f0a12e'
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → '5cc73587ec10...915af84f0a12e' == '5cc73587ec10...915af84f0a12e'
L247 stored["published"] == revisions[published] → '6fab9916ee53...5bbd96c267aa1' == '6fab9916ee53...5bbd96c267aa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6fab9916ee5...bbd96c267aa1'} == {'6fab9916ee5...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5cc73587ec10...915af84f0a12e' == '5cc73587ec10...915af84f0a12e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5cc73587ec1...bbd96c267aa1'} == {'5cc73587ec1...bbd96c267aa1'}
L246 stored["draft"] == revisions[draft] → 'eb59aa389aa9...04d9108283ab4' == 'eb59aa389aa9...04d9108283ab4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'eb59aa389aa9...04d9108283ab4' == 'eb59aa389aa9...04d9108283ab4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e3c75ebc5be1...1a543cfdf7b11' == 'e3c75ebc5be1...1a543cfdf7b11'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e3c75ebc5be1...1a543cfdf7b11' == 'e3c75ebc5be1...1a543cfdf7b11'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
