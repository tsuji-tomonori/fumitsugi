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
L247 stored["published"] == revisions[published] → '35be6d0a31eb...0636dadf8ef6c' == '35be6d0a31eb...0636dadf8ef6c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35be6d0a31e...636dadf8ef6c'} == {'35be6d0a31e...636dadf8ef6c'}
L246 stored["draft"] == revisions[draft] → '7f5c7ac5e211...56d924bd00c61' == '7f5c7ac5e211...56d924bd00c61'
L247 stored["published"] == revisions[published] → '35be6d0a31eb...0636dadf8ef6c' == '35be6d0a31eb...0636dadf8ef6c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35be6d0a31e...636dadf8ef6c'} == {'35be6d0a31e...636dadf8ef6c'}
L246 stored["draft"] == revisions[draft] → '7f5c7ac5e211...56d924bd00c61' == '7f5c7ac5e211...56d924bd00c61'
L247 stored["published"] == revisions[published] → '35be6d0a31eb...0636dadf8ef6c' == '35be6d0a31eb...0636dadf8ef6c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35be6d0a31e...636dadf8ef6c'} == {'35be6d0a31e...636dadf8ef6c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7f5c7ac5e211...56d924bd00c61' == '7f5c7ac5e211...56d924bd00c61'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35be6d0a31e...6d924bd00c61'} == {'35be6d0a31e...6d924bd00c61'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → '8731febb77f5...da59e386c23e6' == '8731febb77f5...da59e386c23e6'
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → '8731febb77f5...da59e386c23e6' == '8731febb77f5...da59e386c23e6'
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → '1a5702fb0976...a194cc3b54ef6' == '1a5702fb0976...a194cc3b54ef6'
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → '1a5702fb0976...a194cc3b54ef6' == '1a5702fb0976...a194cc3b54ef6'
L247 stored["published"] == revisions[published] → 'e4be883a7420...0b0a7e4f58e72' == 'e4be883a7420...0b0a7e4f58e72'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4be883a742...b0a7e4f58e72'} == {'e4be883a742...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1a5702fb0976...a194cc3b54ef6' == '1a5702fb0976...a194cc3b54ef6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1a5702fb097...b0a7e4f58e72'} == {'1a5702fb097...b0a7e4f58e72'}
L246 stored["draft"] == revisions[draft] → '6d7d49166ba4...8e110de6ea677' == '6d7d49166ba4...8e110de6ea677'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '6d7d49166ba4...8e110de6ea677' == '6d7d49166ba4...8e110de6ea677'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'de45cd87f665...8b2ef4af78351' == 'de45cd87f665...8b2ef4af78351'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'de45cd87f665...8b2ef4af78351' == 'de45cd87f665...8b2ef4af78351'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
