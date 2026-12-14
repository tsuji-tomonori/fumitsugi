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
L240 stored["published"] == revisions[published] → 'd6fb522744f8...153377bec8ca3' == 'd6fb522744f8...153377bec8ca3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d6fb522744f...53377bec8ca3'} == {'d6fb522744f...53377bec8ca3'}
L239 stored["draft"] == revisions[draft] → '5eb47820c2ad...4a6628794e4d9' == '5eb47820c2ad...4a6628794e4d9'
L240 stored["published"] == revisions[published] → 'd6fb522744f8...153377bec8ca3' == 'd6fb522744f8...153377bec8ca3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d6fb522744f...53377bec8ca3'} == {'d6fb522744f...53377bec8ca3'}
L239 stored["draft"] == revisions[draft] → '5eb47820c2ad...4a6628794e4d9' == '5eb47820c2ad...4a6628794e4d9'
L240 stored["published"] == revisions[published] → 'd6fb522744f8...153377bec8ca3' == 'd6fb522744f8...153377bec8ca3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d6fb522744f...53377bec8ca3'} == {'d6fb522744f...53377bec8ca3'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5eb47820c2ad...4a6628794e4d9' == '5eb47820c2ad...4a6628794e4d9'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5eb47820c2a...53377bec8ca3'} == {'5eb47820c2a...53377bec8ca3'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → 'bbff7f07c873...807a4e40d4772' == 'bbff7f07c873...807a4e40d4772'
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → 'bbff7f07c873...807a4e40d4772' == 'bbff7f07c873...807a4e40d4772'
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → 'a367a4cca25c...09c917b4bd4ea' == 'a367a4cca25c...09c917b4bd4ea'
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → 'a367a4cca25c...09c917b4bd4ea' == 'a367a4cca25c...09c917b4bd4ea'
L240 stored["published"] == revisions[published] → '88237284cf1e...793fcef0ba65a' == '88237284cf1e...793fcef0ba65a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...93fcef0ba65a'} == {'88237284cf1...93fcef0ba65a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a367a4cca25c...09c917b4bd4ea' == 'a367a4cca25c...09c917b4bd4ea'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'88237284cf1...9c917b4bd4ea'} == {'88237284cf1...9c917b4bd4ea'}
L239 stored["draft"] == revisions[draft] → 'f972e50762ac...742c179bdcc8e' == 'f972e50762ac...742c179bdcc8e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f972e50762ac...742c179bdcc8e' == 'f972e50762ac...742c179bdcc8e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ecc0955ae67b...497fac909910b' == 'ecc0955ae67b...497fac909910b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ecc0955ae67b...497fac909910b' == 'ecc0955ae67b...497fac909910b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
