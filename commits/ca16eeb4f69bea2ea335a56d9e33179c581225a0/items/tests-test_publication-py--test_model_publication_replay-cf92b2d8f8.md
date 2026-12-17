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
L247 stored["published"] == revisions[published] → 'fc30dd900231...937abe5907e3a' == 'fc30dd900231...937abe5907e3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fc30dd90023...37abe5907e3a'} == {'fc30dd90023...37abe5907e3a'}
L246 stored["draft"] == revisions[draft] → '5e52de36285f...bb663a9e4cda3' == '5e52de36285f...bb663a9e4cda3'
L247 stored["published"] == revisions[published] → 'fc30dd900231...937abe5907e3a' == 'fc30dd900231...937abe5907e3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fc30dd90023...37abe5907e3a'} == {'fc30dd90023...37abe5907e3a'}
L246 stored["draft"] == revisions[draft] → '5e52de36285f...bb663a9e4cda3' == '5e52de36285f...bb663a9e4cda3'
L247 stored["published"] == revisions[published] → 'fc30dd900231...937abe5907e3a' == 'fc30dd900231...937abe5907e3a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fc30dd90023...37abe5907e3a'} == {'fc30dd90023...37abe5907e3a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5e52de36285f...bb663a9e4cda3' == '5e52de36285f...bb663a9e4cda3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5e52de36285...37abe5907e3a'} == {'5e52de36285...37abe5907e3a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → '3b8474540ef6...1c5fb1898d2a8' == '3b8474540ef6...1c5fb1898d2a8'
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → '3b8474540ef6...1c5fb1898d2a8' == '3b8474540ef6...1c5fb1898d2a8'
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → 'e82dada6272a...6c17a3f37ab4f' == 'e82dada6272a...6c17a3f37ab4f'
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → 'e82dada6272a...6c17a3f37ab4f' == 'e82dada6272a...6c17a3f37ab4f'
L247 stored["published"] == revisions[published] → 'f70fd84fa835...4464d7579fe20' == 'f70fd84fa835...4464d7579fe20'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f70fd84fa83...464d7579fe20'} == {'f70fd84fa83...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e82dada6272a...6c17a3f37ab4f' == 'e82dada6272a...6c17a3f37ab4f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e82dada6272...464d7579fe20'} == {'e82dada6272...464d7579fe20'}
L246 stored["draft"] == revisions[draft] → 'c592c41cff1b...c73448c571c06' == 'c592c41cff1b...c73448c571c06'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c592c41cff1b...c73448c571c06' == 'c592c41cff1b...c73448c571c06'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ec5cccf28353...349c4a816cba7' == 'ec5cccf28353...349c4a816cba7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ec5cccf28353...349c4a816cba7' == 'ec5cccf28353...349c4a816cba7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
