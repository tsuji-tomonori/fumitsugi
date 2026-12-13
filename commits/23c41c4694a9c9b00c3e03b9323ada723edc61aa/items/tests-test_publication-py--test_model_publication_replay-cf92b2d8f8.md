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
L240 stored["published"] == revisions[published] → '808df854195f...863b8df311a45' == '808df854195f...863b8df311a45'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'808df854195...63b8df311a45'} == {'808df854195...63b8df311a45'}
L239 stored["draft"] == revisions[draft] → '1aaaf77070cb...4a9918b4c18bc' == '1aaaf77070cb...4a9918b4c18bc'
L240 stored["published"] == revisions[published] → '808df854195f...863b8df311a45' == '808df854195f...863b8df311a45'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'808df854195...63b8df311a45'} == {'808df854195...63b8df311a45'}
L239 stored["draft"] == revisions[draft] → '1aaaf77070cb...4a9918b4c18bc' == '1aaaf77070cb...4a9918b4c18bc'
L240 stored["published"] == revisions[published] → '808df854195f...863b8df311a45' == '808df854195f...863b8df311a45'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'808df854195...63b8df311a45'} == {'808df854195...63b8df311a45'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1aaaf77070cb...4a9918b4c18bc' == '1aaaf77070cb...4a9918b4c18bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1aaaf77070c...63b8df311a45'} == {'1aaaf77070c...63b8df311a45'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → '7da9c346c5f0...4b7a9f6e6b87e' == '7da9c346c5f0...4b7a9f6e6b87e'
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → '7da9c346c5f0...4b7a9f6e6b87e' == '7da9c346c5f0...4b7a9f6e6b87e'
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → 'efc19f9fc4ac...0ad4c19c76f25' == 'efc19f9fc4ac...0ad4c19c76f25'
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → 'efc19f9fc4ac...0ad4c19c76f25' == 'efc19f9fc4ac...0ad4c19c76f25'
L240 stored["published"] == revisions[published] → 'b6e83fd1be69...70839e67fcee2' == 'b6e83fd1be69...70839e67fcee2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...0839e67fcee2'} == {'b6e83fd1be6...0839e67fcee2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'efc19f9fc4ac...0ad4c19c76f25' == 'efc19f9fc4ac...0ad4c19c76f25'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6e83fd1be6...ad4c19c76f25'} == {'b6e83fd1be6...ad4c19c76f25'}
L239 stored["draft"] == revisions[draft] → '72c2e756c0a0...caac384324baf' == '72c2e756c0a0...caac384324baf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '72c2e756c0a0...caac384324baf' == '72c2e756c0a0...caac384324baf'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f7f9efed5a09...b0b13c39b4a8c' == 'f7f9efed5a09...b0b13c39b4a8c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f7f9efed5a09...b0b13c39b4a8c' == 'f7f9efed5a09...b0b13c39b4a8c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
