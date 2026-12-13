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
L240 stored["published"] == revisions[published] → 'd7c250dbc229...d3ab0b7bab61e' == 'd7c250dbc229...d3ab0b7bab61e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7c250dbc22...3ab0b7bab61e'} == {'d7c250dbc22...3ab0b7bab61e'}
L239 stored["draft"] == revisions[draft] → 'd68acc6e6a5c...3ba714cf0eb54' == 'd68acc6e6a5c...3ba714cf0eb54'
L240 stored["published"] == revisions[published] → 'd7c250dbc229...d3ab0b7bab61e' == 'd7c250dbc229...d3ab0b7bab61e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7c250dbc22...3ab0b7bab61e'} == {'d7c250dbc22...3ab0b7bab61e'}
L239 stored["draft"] == revisions[draft] → 'd68acc6e6a5c...3ba714cf0eb54' == 'd68acc6e6a5c...3ba714cf0eb54'
L240 stored["published"] == revisions[published] → 'd7c250dbc229...d3ab0b7bab61e' == 'd7c250dbc229...d3ab0b7bab61e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7c250dbc22...3ab0b7bab61e'} == {'d7c250dbc22...3ab0b7bab61e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd68acc6e6a5c...3ba714cf0eb54' == 'd68acc6e6a5c...3ba714cf0eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d68acc6e6a5...3ab0b7bab61e'} == {'d68acc6e6a5...3ab0b7bab61e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → '96ec815a522f...740fca58d9a5a' == '96ec815a522f...740fca58d9a5a'
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → '96ec815a522f...740fca58d9a5a' == '96ec815a522f...740fca58d9a5a'
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → '1b86246c1668...7fb26464079da' == '1b86246c1668...7fb26464079da'
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → '1b86246c1668...7fb26464079da' == '1b86246c1668...7fb26464079da'
L240 stored["published"] == revisions[published] → 'aa2f13984fec...e639e2a9c8dfa' == 'aa2f13984fec...e639e2a9c8dfa'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa2f13984fe...639e2a9c8dfa'} == {'aa2f13984fe...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1b86246c1668...7fb26464079da' == '1b86246c1668...7fb26464079da'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1b86246c166...639e2a9c8dfa'} == {'1b86246c166...639e2a9c8dfa'}
L239 stored["draft"] == revisions[draft] → 'bad28e36d816...d61573d45e718' == 'bad28e36d816...d61573d45e718'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bad28e36d816...d61573d45e718' == 'bad28e36d816...d61573d45e718'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3e2b0e0f5dc7...39bb885a8d71e' == '3e2b0e0f5dc7...39bb885a8d71e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3e2b0e0f5dc7...39bb885a8d71e' == '3e2b0e0f5dc7...39bb885a8d71e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
