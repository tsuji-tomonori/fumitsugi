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
L240 stored["published"] == revisions[published] → 'aefe28b21de7...70159cfab5c52' == 'aefe28b21de7...70159cfab5c52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aefe28b21de...0159cfab5c52'} == {'aefe28b21de...0159cfab5c52'}
L239 stored["draft"] == revisions[draft] → 'f1edc7517238...b238a0f11fd84' == 'f1edc7517238...b238a0f11fd84'
L240 stored["published"] == revisions[published] → 'aefe28b21de7...70159cfab5c52' == 'aefe28b21de7...70159cfab5c52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aefe28b21de...0159cfab5c52'} == {'aefe28b21de...0159cfab5c52'}
L239 stored["draft"] == revisions[draft] → 'f1edc7517238...b238a0f11fd84' == 'f1edc7517238...b238a0f11fd84'
L240 stored["published"] == revisions[published] → 'aefe28b21de7...70159cfab5c52' == 'aefe28b21de7...70159cfab5c52'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aefe28b21de...0159cfab5c52'} == {'aefe28b21de...0159cfab5c52'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'f1edc7517238...b238a0f11fd84' == 'f1edc7517238...b238a0f11fd84'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aefe28b21de...238a0f11fd84'} == {'aefe28b21de...238a0f11fd84'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → 'd892a1b415cb...7355cfa5d44d9' == 'd892a1b415cb...7355cfa5d44d9'
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → 'd892a1b415cb...7355cfa5d44d9' == 'd892a1b415cb...7355cfa5d44d9'
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → 'e70b6cb21b17...932877424b11c' == 'e70b6cb21b17...932877424b11c'
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → 'e70b6cb21b17...932877424b11c' == 'e70b6cb21b17...932877424b11c'
L240 stored["published"] == revisions[published] → '4a623f79b57e...70fdc188c4196' == '4a623f79b57e...70fdc188c4196'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...0fdc188c4196'} == {'4a623f79b57...0fdc188c4196'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e70b6cb21b17...932877424b11c' == 'e70b6cb21b17...932877424b11c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a623f79b57...32877424b11c'} == {'4a623f79b57...32877424b11c'}
L239 stored["draft"] == revisions[draft] → 'dd345c7dc535...1611a473700aa' == 'dd345c7dc535...1611a473700aa'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'dd345c7dc535...1611a473700aa' == 'dd345c7dc535...1611a473700aa'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '725c1dda273d...f83a0da2d4bf0' == '725c1dda273d...f83a0da2d4bf0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '725c1dda273d...f83a0da2d4bf0' == '725c1dda273d...f83a0da2d4bf0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
