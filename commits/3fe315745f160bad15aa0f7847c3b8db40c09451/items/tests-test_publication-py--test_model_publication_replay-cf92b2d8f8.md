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
L247 stored["published"] == revisions[published] → '1da747d02ae1...b4aa6644886f0' == '1da747d02ae1...b4aa6644886f0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1da747d02ae...4aa6644886f0'} == {'1da747d02ae...4aa6644886f0'}
L246 stored["draft"] == revisions[draft] → 'febf7c1c1a69...0c2a2155212dc' == 'febf7c1c1a69...0c2a2155212dc'
L247 stored["published"] == revisions[published] → '1da747d02ae1...b4aa6644886f0' == '1da747d02ae1...b4aa6644886f0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1da747d02ae...4aa6644886f0'} == {'1da747d02ae...4aa6644886f0'}
L246 stored["draft"] == revisions[draft] → 'febf7c1c1a69...0c2a2155212dc' == 'febf7c1c1a69...0c2a2155212dc'
L247 stored["published"] == revisions[published] → '1da747d02ae1...b4aa6644886f0' == '1da747d02ae1...b4aa6644886f0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1da747d02ae...4aa6644886f0'} == {'1da747d02ae...4aa6644886f0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'febf7c1c1a69...0c2a2155212dc' == 'febf7c1c1a69...0c2a2155212dc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1da747d02ae...c2a2155212dc'} == {'1da747d02ae...c2a2155212dc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → '8499f0b62e68...0b04779fd5475' == '8499f0b62e68...0b04779fd5475'
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → '8499f0b62e68...0b04779fd5475' == '8499f0b62e68...0b04779fd5475'
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → 'e305de847481...6034e9bac4661' == 'e305de847481...6034e9bac4661'
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → 'e305de847481...6034e9bac4661' == 'e305de847481...6034e9bac4661'
L247 stored["published"] == revisions[published] → 'e6223e6f0158...1d98bb21d9a59' == 'e6223e6f0158...1d98bb21d9a59'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e6223e6f015...d98bb21d9a59'} == {'e6223e6f015...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e305de847481...6034e9bac4661' == 'e305de847481...6034e9bac4661'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e305de84748...d98bb21d9a59'} == {'e305de84748...d98bb21d9a59'}
L246 stored["draft"] == revisions[draft] → '98a676e1c5e0...1010bb9fc4830' == '98a676e1c5e0...1010bb9fc4830'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '98a676e1c5e0...1010bb9fc4830' == '98a676e1c5e0...1010bb9fc4830'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd90eeeba0a16...33a62608aaca3' == 'd90eeeba0a16...33a62608aaca3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd90eeeba0a16...33a62608aaca3' == 'd90eeeba0a16...33a62608aaca3'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
