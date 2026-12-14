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
L247 stored["published"] == revisions[published] → 'd55d08866195...3c298d1a1a200' == 'd55d08866195...3c298d1a1a200'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d55d0886619...c298d1a1a200'} == {'d55d0886619...c298d1a1a200'}
L246 stored["draft"] == revisions[draft] → '016618590e4a...655a19578a878' == '016618590e4a...655a19578a878'
L247 stored["published"] == revisions[published] → 'd55d08866195...3c298d1a1a200' == 'd55d08866195...3c298d1a1a200'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d55d0886619...c298d1a1a200'} == {'d55d0886619...c298d1a1a200'}
L246 stored["draft"] == revisions[draft] → '016618590e4a...655a19578a878' == '016618590e4a...655a19578a878'
L247 stored["published"] == revisions[published] → 'd55d08866195...3c298d1a1a200' == 'd55d08866195...3c298d1a1a200'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d55d0886619...c298d1a1a200'} == {'d55d0886619...c298d1a1a200'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '016618590e4a...655a19578a878' == '016618590e4a...655a19578a878'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'016618590e4...c298d1a1a200'} == {'016618590e4...c298d1a1a200'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → 'eeca2af0b935...b48ae154a90dc' == 'eeca2af0b935...b48ae154a90dc'
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → 'eeca2af0b935...b48ae154a90dc' == 'eeca2af0b935...b48ae154a90dc'
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → '54bd0726112b...0323b7a60c88d' == '54bd0726112b...0323b7a60c88d'
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → '54bd0726112b...0323b7a60c88d' == '54bd0726112b...0323b7a60c88d'
L247 stored["published"] == revisions[published] → '901f0f749867...67976ebc521d0' == '901f0f749867...67976ebc521d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'901f0f74986...7976ebc521d0'} == {'901f0f74986...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '54bd0726112b...0323b7a60c88d' == '54bd0726112b...0323b7a60c88d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'54bd0726112...7976ebc521d0'} == {'54bd0726112...7976ebc521d0'}
L246 stored["draft"] == revisions[draft] → '2e7c8205290b...78bdb4d6e19d6' == '2e7c8205290b...78bdb4d6e19d6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2e7c8205290b...78bdb4d6e19d6' == '2e7c8205290b...78bdb4d6e19d6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd648577992b8...5520cf3c3e295' == 'd648577992b8...5520cf3c3e295'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd648577992b8...5520cf3c3e295' == 'd648577992b8...5520cf3c3e295'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
