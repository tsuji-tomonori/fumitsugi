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
L247 stored["published"] == revisions[published] → '68c29acadf07...27b92738c3d2d' == '68c29acadf07...27b92738c3d2d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68c29acadf0...7b92738c3d2d'} == {'68c29acadf0...7b92738c3d2d'}
L246 stored["draft"] == revisions[draft] → 'eb21fa4af5ab...f2e08bed47750' == 'eb21fa4af5ab...f2e08bed47750'
L247 stored["published"] == revisions[published] → '68c29acadf07...27b92738c3d2d' == '68c29acadf07...27b92738c3d2d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68c29acadf0...7b92738c3d2d'} == {'68c29acadf0...7b92738c3d2d'}
L246 stored["draft"] == revisions[draft] → 'eb21fa4af5ab...f2e08bed47750' == 'eb21fa4af5ab...f2e08bed47750'
L247 stored["published"] == revisions[published] → '68c29acadf07...27b92738c3d2d' == '68c29acadf07...27b92738c3d2d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68c29acadf0...7b92738c3d2d'} == {'68c29acadf0...7b92738c3d2d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'eb21fa4af5ab...f2e08bed47750' == 'eb21fa4af5ab...f2e08bed47750'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'68c29acadf0...2e08bed47750'} == {'68c29acadf0...2e08bed47750'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → '5e72dc24b9fa...f13adc3add1ee' == '5e72dc24b9fa...f13adc3add1ee'
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → '5e72dc24b9fa...f13adc3add1ee' == '5e72dc24b9fa...f13adc3add1ee'
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → 'c9841d7e89f6...b4270da6f1b07' == 'c9841d7e89f6...b4270da6f1b07'
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → 'c9841d7e89f6...b4270da6f1b07' == 'c9841d7e89f6...b4270da6f1b07'
L247 stored["published"] == revisions[published] → '992b19bb8780...22f059f2d541c' == '992b19bb8780...22f059f2d541c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...2f059f2d541c'} == {'992b19bb878...2f059f2d541c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c9841d7e89f6...b4270da6f1b07' == 'c9841d7e89f6...b4270da6f1b07'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'992b19bb878...4270da6f1b07'} == {'992b19bb878...4270da6f1b07'}
L246 stored["draft"] == revisions[draft] → 'cef64f0255aa...54337f1f63d03' == 'cef64f0255aa...54337f1f63d03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cef64f0255aa...54337f1f63d03' == 'cef64f0255aa...54337f1f63d03'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a04e336cc5c1...93e359dcfeea4' == 'a04e336cc5c1...93e359dcfeea4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a04e336cc5c1...93e359dcfeea4' == 'a04e336cc5c1...93e359dcfeea4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
