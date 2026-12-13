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
L240 stored["published"] == revisions[published] → 'c476e3bbbd3d...50dd2a07f1201' == 'c476e3bbbd3d...50dd2a07f1201'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c476e3bbbd3...0dd2a07f1201'} == {'c476e3bbbd3...0dd2a07f1201'}
L239 stored["draft"] == revisions[draft] → '00e2d9c4512b...fd79b0f60dc94' == '00e2d9c4512b...fd79b0f60dc94'
L240 stored["published"] == revisions[published] → 'c476e3bbbd3d...50dd2a07f1201' == 'c476e3bbbd3d...50dd2a07f1201'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c476e3bbbd3...0dd2a07f1201'} == {'c476e3bbbd3...0dd2a07f1201'}
L239 stored["draft"] == revisions[draft] → '00e2d9c4512b...fd79b0f60dc94' == '00e2d9c4512b...fd79b0f60dc94'
L240 stored["published"] == revisions[published] → 'c476e3bbbd3d...50dd2a07f1201' == 'c476e3bbbd3d...50dd2a07f1201'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c476e3bbbd3...0dd2a07f1201'} == {'c476e3bbbd3...0dd2a07f1201'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '00e2d9c4512b...fd79b0f60dc94' == '00e2d9c4512b...fd79b0f60dc94'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00e2d9c4512...0dd2a07f1201'} == {'00e2d9c4512...0dd2a07f1201'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → '8a28f4970535...b5ed7850aef9d' == '8a28f4970535...b5ed7850aef9d'
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → '8a28f4970535...b5ed7850aef9d' == '8a28f4970535...b5ed7850aef9d'
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → '4a5582726066...b354565885b2b' == '4a5582726066...b354565885b2b'
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → '4a5582726066...b354565885b2b' == '4a5582726066...b354565885b2b'
L240 stored["published"] == revisions[published] → 'bd6f53c871c3...2d627445f5aa6' == 'bd6f53c871c3...2d627445f5aa6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd6f53c871c...d627445f5aa6'} == {'bd6f53c871c...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4a5582726066...b354565885b2b' == '4a5582726066...b354565885b2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a558272606...d627445f5aa6'} == {'4a558272606...d627445f5aa6'}
L239 stored["draft"] == revisions[draft] → '48685499e590...1b4379e975172' == '48685499e590...1b4379e975172'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '48685499e590...1b4379e975172' == '48685499e590...1b4379e975172'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '52f830a3c394...f7c0c2fab81b0' == '52f830a3c394...f7c0c2fab81b0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '52f830a3c394...f7c0c2fab81b0' == '52f830a3c394...f7c0c2fab81b0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
