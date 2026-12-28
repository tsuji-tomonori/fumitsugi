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
L247 stored["published"] == revisions[published] → '685badb4d5e8...f023588a3768a' == '685badb4d5e8...f023588a3768a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'685badb4d5e...023588a3768a'} == {'685badb4d5e...023588a3768a'}
L246 stored["draft"] == revisions[draft] → '583ae8be86d4...2392d6ff89fd7' == '583ae8be86d4...2392d6ff89fd7'
L247 stored["published"] == revisions[published] → '685badb4d5e8...f023588a3768a' == '685badb4d5e8...f023588a3768a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'685badb4d5e...023588a3768a'} == {'685badb4d5e...023588a3768a'}
L246 stored["draft"] == revisions[draft] → '583ae8be86d4...2392d6ff89fd7' == '583ae8be86d4...2392d6ff89fd7'
L247 stored["published"] == revisions[published] → '685badb4d5e8...f023588a3768a' == '685badb4d5e8...f023588a3768a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'685badb4d5e...023588a3768a'} == {'685badb4d5e...023588a3768a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '583ae8be86d4...2392d6ff89fd7' == '583ae8be86d4...2392d6ff89fd7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'583ae8be86d...023588a3768a'} == {'583ae8be86d...023588a3768a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → '1c0f5ffe4af6...c3d3ca09e0a84' == '1c0f5ffe4af6...c3d3ca09e0a84'
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → '1c0f5ffe4af6...c3d3ca09e0a84' == '1c0f5ffe4af6...c3d3ca09e0a84'
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → '5dda9dac6ded...d9018d087bca4' == '5dda9dac6ded...d9018d087bca4'
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → '5dda9dac6ded...d9018d087bca4' == '5dda9dac6ded...d9018d087bca4'
L247 stored["published"] == revisions[published] → 'f7424ae63671...9ca70cdd93355' == 'f7424ae63671...9ca70cdd93355'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f7424ae6367...ca70cdd93355'} == {'f7424ae6367...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5dda9dac6ded...d9018d087bca4' == '5dda9dac6ded...d9018d087bca4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5dda9dac6de...ca70cdd93355'} == {'5dda9dac6de...ca70cdd93355'}
L246 stored["draft"] == revisions[draft] → '2e0a7dc17d7c...559123ef0cf98' == '2e0a7dc17d7c...559123ef0cf98'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2e0a7dc17d7c...559123ef0cf98' == '2e0a7dc17d7c...559123ef0cf98'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '19da4e76ad37...198caca8a3dcf' == '19da4e76ad37...198caca8a3dcf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '19da4e76ad37...198caca8a3dcf' == '19da4e76ad37...198caca8a3dcf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
