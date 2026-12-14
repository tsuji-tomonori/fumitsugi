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
L240 stored["published"] == revisions[published] → '9b007ad4e666...6bcd793295006' == '9b007ad4e666...6bcd793295006'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b007ad4e66...bcd793295006'} == {'9b007ad4e66...bcd793295006'}
L239 stored["draft"] == revisions[draft] → '2df50feea0c7...fe2c28e1376a6' == '2df50feea0c7...fe2c28e1376a6'
L240 stored["published"] == revisions[published] → '9b007ad4e666...6bcd793295006' == '9b007ad4e666...6bcd793295006'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b007ad4e66...bcd793295006'} == {'9b007ad4e66...bcd793295006'}
L239 stored["draft"] == revisions[draft] → '2df50feea0c7...fe2c28e1376a6' == '2df50feea0c7...fe2c28e1376a6'
L240 stored["published"] == revisions[published] → '9b007ad4e666...6bcd793295006' == '9b007ad4e666...6bcd793295006'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b007ad4e66...bcd793295006'} == {'9b007ad4e66...bcd793295006'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2df50feea0c7...fe2c28e1376a6' == '2df50feea0c7...fe2c28e1376a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2df50feea0c...bcd793295006'} == {'2df50feea0c...bcd793295006'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → 'e48e804265e7...ff50b0b71dbf1' == 'e48e804265e7...ff50b0b71dbf1'
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → 'e48e804265e7...ff50b0b71dbf1' == 'e48e804265e7...ff50b0b71dbf1'
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → '97d1f15da0b4...09f0a8586d149' == '97d1f15da0b4...09f0a8586d149'
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → '97d1f15da0b4...09f0a8586d149' == '97d1f15da0b4...09f0a8586d149'
L240 stored["published"] == revisions[published] → '754afad521da...1e83631503e44' == '754afad521da...1e83631503e44'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...e83631503e44'} == {'754afad521d...e83631503e44'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '97d1f15da0b4...09f0a8586d149' == '97d1f15da0b4...09f0a8586d149'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'754afad521d...9f0a8586d149'} == {'754afad521d...9f0a8586d149'}
L239 stored["draft"] == revisions[draft] → 'b14d538b443f...2b8e67682c13e' == 'b14d538b443f...2b8e67682c13e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b14d538b443f...2b8e67682c13e' == 'b14d538b443f...2b8e67682c13e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'edfa669ffa11...315fb01eff15d' == 'edfa669ffa11...315fb01eff15d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'edfa669ffa11...315fb01eff15d' == 'edfa669ffa11...315fb01eff15d'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
