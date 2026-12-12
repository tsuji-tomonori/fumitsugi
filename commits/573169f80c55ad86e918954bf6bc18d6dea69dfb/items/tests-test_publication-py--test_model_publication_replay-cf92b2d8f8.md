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
L240 stored["published"] == revisions[published] → '7725ad7d3bbc...87193c3f3f4f5' == '7725ad7d3bbc...87193c3f3f4f5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7725ad7d3bb...7193c3f3f4f5'} == {'7725ad7d3bb...7193c3f3f4f5'}
L239 stored["draft"] == revisions[draft] → 'd190b304223f...402cf7fd56579' == 'd190b304223f...402cf7fd56579'
L240 stored["published"] == revisions[published] → '7725ad7d3bbc...87193c3f3f4f5' == '7725ad7d3bbc...87193c3f3f4f5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7725ad7d3bb...7193c3f3f4f5'} == {'7725ad7d3bb...7193c3f3f4f5'}
L239 stored["draft"] == revisions[draft] → 'd190b304223f...402cf7fd56579' == 'd190b304223f...402cf7fd56579'
L240 stored["published"] == revisions[published] → '7725ad7d3bbc...87193c3f3f4f5' == '7725ad7d3bbc...87193c3f3f4f5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7725ad7d3bb...7193c3f3f4f5'} == {'7725ad7d3bb...7193c3f3f4f5'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd190b304223f...402cf7fd56579' == 'd190b304223f...402cf7fd56579'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7725ad7d3bb...02cf7fd56579'} == {'7725ad7d3bb...02cf7fd56579'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → 'dee2910d38d2...7726b1f99c258' == 'dee2910d38d2...7726b1f99c258'
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → 'dee2910d38d2...7726b1f99c258' == 'dee2910d38d2...7726b1f99c258'
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → '1783d9b9c862...6872f87e4a372' == '1783d9b9c862...6872f87e4a372'
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → '1783d9b9c862...6872f87e4a372' == '1783d9b9c862...6872f87e4a372'
L240 stored["published"] == revisions[published] → '5c8ac2b5cee1...ebc2dddf50830' == '5c8ac2b5cee1...ebc2dddf50830'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5c8ac2b5cee...bc2dddf50830'} == {'5c8ac2b5cee...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1783d9b9c862...6872f87e4a372' == '1783d9b9c862...6872f87e4a372'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1783d9b9c86...bc2dddf50830'} == {'1783d9b9c86...bc2dddf50830'}
L239 stored["draft"] == revisions[draft] → 'e4243c4f6a7f...b686d7316104c' == 'e4243c4f6a7f...b686d7316104c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e4243c4f6a7f...b686d7316104c' == 'e4243c4f6a7f...b686d7316104c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0d11895e25e2...fce56e6725b33' == '0d11895e25e2...fce56e6725b33'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0d11895e25e2...fce56e6725b33' == '0d11895e25e2...fce56e6725b33'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
