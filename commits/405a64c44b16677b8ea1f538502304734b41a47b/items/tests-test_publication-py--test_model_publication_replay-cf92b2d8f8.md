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
L247 stored["published"] == revisions[published] → '973f4b35afe4...697da1d4507a3' == '973f4b35afe4...697da1d4507a3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'973f4b35afe...97da1d4507a3'} == {'973f4b35afe...97da1d4507a3'}
L246 stored["draft"] == revisions[draft] → '8a492df1563a...65fcdaeda8a78' == '8a492df1563a...65fcdaeda8a78'
L247 stored["published"] == revisions[published] → '973f4b35afe4...697da1d4507a3' == '973f4b35afe4...697da1d4507a3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'973f4b35afe...97da1d4507a3'} == {'973f4b35afe...97da1d4507a3'}
L246 stored["draft"] == revisions[draft] → '8a492df1563a...65fcdaeda8a78' == '8a492df1563a...65fcdaeda8a78'
L247 stored["published"] == revisions[published] → '973f4b35afe4...697da1d4507a3' == '973f4b35afe4...697da1d4507a3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'973f4b35afe...97da1d4507a3'} == {'973f4b35afe...97da1d4507a3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8a492df1563a...65fcdaeda8a78' == '8a492df1563a...65fcdaeda8a78'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8a492df1563...97da1d4507a3'} == {'8a492df1563...97da1d4507a3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → '548d15e95022...837693dbddbde' == '548d15e95022...837693dbddbde'
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → '548d15e95022...837693dbddbde' == '548d15e95022...837693dbddbde'
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → 'a209d4a27cbf...76b40903d7ac6' == 'a209d4a27cbf...76b40903d7ac6'
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → 'a209d4a27cbf...76b40903d7ac6' == 'a209d4a27cbf...76b40903d7ac6'
L247 stored["published"] == revisions[published] → '095f6f6e2879...81c8189fca001' == '095f6f6e2879...81c8189fca001'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...1c8189fca001'} == {'095f6f6e287...1c8189fca001'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a209d4a27cbf...76b40903d7ac6' == 'a209d4a27cbf...76b40903d7ac6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'095f6f6e287...6b40903d7ac6'} == {'095f6f6e287...6b40903d7ac6'}
L246 stored["draft"] == revisions[draft] → 'c00171acf5ef...b21f7da72a41e' == 'c00171acf5ef...b21f7da72a41e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c00171acf5ef...b21f7da72a41e' == 'c00171acf5ef...b21f7da72a41e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7a43ea530e0b...40c4376553d6d' == '7a43ea530e0b...40c4376553d6d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '7a43ea530e0b...40c4376553d6d' == '7a43ea530e0b...40c4376553d6d'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
