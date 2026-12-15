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
L247 stored["published"] == revisions[published] → '8074bce17781...cfdcaba4a66c9' == '8074bce17781...cfdcaba4a66c9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8074bce1778...fdcaba4a66c9'} == {'8074bce1778...fdcaba4a66c9'}
L246 stored["draft"] == revisions[draft] → 'a0939973dc80...f6f79c045decd' == 'a0939973dc80...f6f79c045decd'
L247 stored["published"] == revisions[published] → '8074bce17781...cfdcaba4a66c9' == '8074bce17781...cfdcaba4a66c9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8074bce1778...fdcaba4a66c9'} == {'8074bce1778...fdcaba4a66c9'}
L246 stored["draft"] == revisions[draft] → 'a0939973dc80...f6f79c045decd' == 'a0939973dc80...f6f79c045decd'
L247 stored["published"] == revisions[published] → '8074bce17781...cfdcaba4a66c9' == '8074bce17781...cfdcaba4a66c9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8074bce1778...fdcaba4a66c9'} == {'8074bce1778...fdcaba4a66c9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a0939973dc80...f6f79c045decd' == 'a0939973dc80...f6f79c045decd'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8074bce1778...6f79c045decd'} == {'8074bce1778...6f79c045decd'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → 'eb7095aadde4...fd5a3a3a5a845' == 'eb7095aadde4...fd5a3a3a5a845'
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → 'eb7095aadde4...fd5a3a3a5a845' == 'eb7095aadde4...fd5a3a3a5a845'
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → '88d638d2942f...804dc960e5536' == '88d638d2942f...804dc960e5536'
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → '88d638d2942f...804dc960e5536' == '88d638d2942f...804dc960e5536'
L247 stored["published"] == revisions[published] → '7997d5e1806b...26beceb28e9c5' == '7997d5e1806b...26beceb28e9c5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...6beceb28e9c5'} == {'7997d5e1806...6beceb28e9c5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '88d638d2942f...804dc960e5536' == '88d638d2942f...804dc960e5536'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7997d5e1806...04dc960e5536'} == {'7997d5e1806...04dc960e5536'}
L246 stored["draft"] == revisions[draft] → 'ec89fe3a3821...e6c99b67985d1' == 'ec89fe3a3821...e6c99b67985d1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ec89fe3a3821...e6c99b67985d1' == 'ec89fe3a3821...e6c99b67985d1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4797786cac6d...a671246fa39f8' == '4797786cac6d...a671246fa39f8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4797786cac6d...a671246fa39f8' == '4797786cac6d...a671246fa39f8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
