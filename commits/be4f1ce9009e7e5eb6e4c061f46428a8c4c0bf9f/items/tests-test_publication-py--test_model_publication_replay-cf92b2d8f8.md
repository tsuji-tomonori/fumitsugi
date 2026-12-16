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
L247 stored["published"] == revisions[published] → '84b75ca7eb04...3655f2242b2f6' == '84b75ca7eb04...3655f2242b2f6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84b75ca7eb0...655f2242b2f6'} == {'84b75ca7eb0...655f2242b2f6'}
L246 stored["draft"] == revisions[draft] → '971482ecdccb...27599ad4ae530' == '971482ecdccb...27599ad4ae530'
L247 stored["published"] == revisions[published] → '84b75ca7eb04...3655f2242b2f6' == '84b75ca7eb04...3655f2242b2f6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84b75ca7eb0...655f2242b2f6'} == {'84b75ca7eb0...655f2242b2f6'}
L246 stored["draft"] == revisions[draft] → '971482ecdccb...27599ad4ae530' == '971482ecdccb...27599ad4ae530'
L247 stored["published"] == revisions[published] → '84b75ca7eb04...3655f2242b2f6' == '84b75ca7eb04...3655f2242b2f6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84b75ca7eb0...655f2242b2f6'} == {'84b75ca7eb0...655f2242b2f6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '971482ecdccb...27599ad4ae530' == '971482ecdccb...27599ad4ae530'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'84b75ca7eb0...7599ad4ae530'} == {'84b75ca7eb0...7599ad4ae530'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → '92c62e01454c...bc665333d0319' == '92c62e01454c...bc665333d0319'
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → '92c62e01454c...bc665333d0319' == '92c62e01454c...bc665333d0319'
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → '78e94303b66a...d777329a2d168' == '78e94303b66a...d777329a2d168'
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → '78e94303b66a...d777329a2d168' == '78e94303b66a...d777329a2d168'
L247 stored["published"] == revisions[published] → 'e3f40dd16462...7a11c86320f4b' == 'e3f40dd16462...7a11c86320f4b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e3f40dd1646...a11c86320f4b'} == {'e3f40dd1646...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '78e94303b66a...d777329a2d168' == '78e94303b66a...d777329a2d168'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'78e94303b66...a11c86320f4b'} == {'78e94303b66...a11c86320f4b'}
L246 stored["draft"] == revisions[draft] → '869a9bdc3640...4839a4706733e' == '869a9bdc3640...4839a4706733e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '869a9bdc3640...4839a4706733e' == '869a9bdc3640...4839a4706733e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba6733671fb0...af8c73384594e' == 'ba6733671fb0...af8c73384594e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ba6733671fb0...af8c73384594e' == 'ba6733671fb0...af8c73384594e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
