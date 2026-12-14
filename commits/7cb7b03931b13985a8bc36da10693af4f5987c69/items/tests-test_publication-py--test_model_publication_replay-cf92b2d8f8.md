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
L240 stored["published"] == revisions[published] → 'a153e9050774...7c9fae6feb86a' == 'a153e9050774...7c9fae6feb86a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a153e905077...c9fae6feb86a'} == {'a153e905077...c9fae6feb86a'}
L239 stored["draft"] == revisions[draft] → 'df5979350599...fb9f1884a1959' == 'df5979350599...fb9f1884a1959'
L240 stored["published"] == revisions[published] → 'a153e9050774...7c9fae6feb86a' == 'a153e9050774...7c9fae6feb86a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a153e905077...c9fae6feb86a'} == {'a153e905077...c9fae6feb86a'}
L239 stored["draft"] == revisions[draft] → 'df5979350599...fb9f1884a1959' == 'df5979350599...fb9f1884a1959'
L240 stored["published"] == revisions[published] → 'a153e9050774...7c9fae6feb86a' == 'a153e9050774...7c9fae6feb86a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a153e905077...c9fae6feb86a'} == {'a153e905077...c9fae6feb86a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'df5979350599...fb9f1884a1959' == 'df5979350599...fb9f1884a1959'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a153e905077...b9f1884a1959'} == {'a153e905077...b9f1884a1959'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → 'ebbde16abdfb...8ef5b8a662fbf' == 'ebbde16abdfb...8ef5b8a662fbf'
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → 'ebbde16abdfb...8ef5b8a662fbf' == 'ebbde16abdfb...8ef5b8a662fbf'
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → 'd1c0ce77c7bc...8d57a3772f806' == 'd1c0ce77c7bc...8d57a3772f806'
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → 'd1c0ce77c7bc...8d57a3772f806' == 'd1c0ce77c7bc...8d57a3772f806'
L240 stored["published"] == revisions[published] → '2e85ebb088d3...1809c8e2fe2cd' == '2e85ebb088d3...1809c8e2fe2cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...809c8e2fe2cd'} == {'2e85ebb088d...809c8e2fe2cd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd1c0ce77c7bc...8d57a3772f806' == 'd1c0ce77c7bc...8d57a3772f806'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2e85ebb088d...d57a3772f806'} == {'2e85ebb088d...d57a3772f806'}
L239 stored["draft"] == revisions[draft] → '2546f6523697...143d72e082d64' == '2546f6523697...143d72e082d64'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '2546f6523697...143d72e082d64' == '2546f6523697...143d72e082d64'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7e2b8cdbda62...a7f3c0682ac31' == '7e2b8cdbda62...a7f3c0682ac31'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7e2b8cdbda62...a7f3c0682ac31' == '7e2b8cdbda62...a7f3c0682ac31'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
