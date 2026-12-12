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
L205 stored["published"] == revisions[published] → '41490d622aa0...b8014f7122cc1' == '41490d622aa0...b8014f7122cc1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41490d622aa...8014f7122cc1'} == {'41490d622aa...8014f7122cc1'}
L204 stored["draft"] == revisions[draft] → '60be57dc9c8c...08d98de44f16b' == '60be57dc9c8c...08d98de44f16b'
L205 stored["published"] == revisions[published] → '41490d622aa0...b8014f7122cc1' == '41490d622aa0...b8014f7122cc1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41490d622aa...8014f7122cc1'} == {'41490d622aa...8014f7122cc1'}
L204 stored["draft"] == revisions[draft] → '60be57dc9c8c...08d98de44f16b' == '60be57dc9c8c...08d98de44f16b'
L205 stored["published"] == revisions[published] → '41490d622aa0...b8014f7122cc1' == '41490d622aa0...b8014f7122cc1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41490d622aa...8014f7122cc1'} == {'41490d622aa...8014f7122cc1'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '60be57dc9c8c...08d98de44f16b' == '60be57dc9c8c...08d98de44f16b'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'41490d622aa...8d98de44f16b'} == {'41490d622aa...8d98de44f16b'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → '5c26e6f57965...9963170822299' == '5c26e6f57965...9963170822299'
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → '5c26e6f57965...9963170822299' == '5c26e6f57965...9963170822299'
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → 'f5d20735b7a5...a37fd4357a731' == 'f5d20735b7a5...a37fd4357a731'
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → 'f5d20735b7a5...a37fd4357a731' == 'f5d20735b7a5...a37fd4357a731'
L205 stored["published"] == revisions[published] → '7078d981d0d9...3e38db81d0551' == '7078d981d0d9...3e38db81d0551'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...e38db81d0551'} == {'7078d981d0d...e38db81d0551'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'f5d20735b7a5...a37fd4357a731' == 'f5d20735b7a5...a37fd4357a731'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7078d981d0d...37fd4357a731'} == {'7078d981d0d...37fd4357a731'}
L204 stored["draft"] == revisions[draft] → '7b3e0b03a53f...07da967fccffc' == '7b3e0b03a53f...07da967fccffc'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '7b3e0b03a53f...07da967fccffc' == '7b3e0b03a53f...07da967fccffc'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '456f43d24403...1885d7ab14cf1' == '456f43d24403...1885d7ab14cf1'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '456f43d24403...1885d7ab14cf1' == '456f43d24403...1885d7ab14cf1'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
