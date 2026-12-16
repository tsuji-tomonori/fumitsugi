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
L247 stored["published"] == revisions[published] → '1d843a15ab4a...02e43fff2bd52' == '1d843a15ab4a...02e43fff2bd52'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d843a15ab4...2e43fff2bd52'} == {'1d843a15ab4...2e43fff2bd52'}
L246 stored["draft"] == revisions[draft] → 'eea1582ee149...c0f262a26d359' == 'eea1582ee149...c0f262a26d359'
L247 stored["published"] == revisions[published] → '1d843a15ab4a...02e43fff2bd52' == '1d843a15ab4a...02e43fff2bd52'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d843a15ab4...2e43fff2bd52'} == {'1d843a15ab4...2e43fff2bd52'}
L246 stored["draft"] == revisions[draft] → 'eea1582ee149...c0f262a26d359' == 'eea1582ee149...c0f262a26d359'
L247 stored["published"] == revisions[published] → '1d843a15ab4a...02e43fff2bd52' == '1d843a15ab4a...02e43fff2bd52'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d843a15ab4...2e43fff2bd52'} == {'1d843a15ab4...2e43fff2bd52'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'eea1582ee149...c0f262a26d359' == 'eea1582ee149...c0f262a26d359'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d843a15ab4...0f262a26d359'} == {'1d843a15ab4...0f262a26d359'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → 'a139c2b6ec91...749ad2e0aadad' == 'a139c2b6ec91...749ad2e0aadad'
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → 'a139c2b6ec91...749ad2e0aadad' == 'a139c2b6ec91...749ad2e0aadad'
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → '9ebe7b6ffb0e...3f441929465e7' == '9ebe7b6ffb0e...3f441929465e7'
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → '9ebe7b6ffb0e...3f441929465e7' == '9ebe7b6ffb0e...3f441929465e7'
L247 stored["published"] == revisions[published] → 'da4b6cd36c5a...7e4c03bd9e78a' == 'da4b6cd36c5a...7e4c03bd9e78a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da4b6cd36c5...e4c03bd9e78a'} == {'da4b6cd36c5...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9ebe7b6ffb0e...3f441929465e7' == '9ebe7b6ffb0e...3f441929465e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9ebe7b6ffb0...e4c03bd9e78a'} == {'9ebe7b6ffb0...e4c03bd9e78a'}
L246 stored["draft"] == revisions[draft] → '1061f525b3e0...11b3e60f8db78' == '1061f525b3e0...11b3e60f8db78'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1061f525b3e0...11b3e60f8db78' == '1061f525b3e0...11b3e60f8db78'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f5d8607d5a27...ad13d622f33a6' == 'f5d8607d5a27...ad13d622f33a6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f5d8607d5a27...ad13d622f33a6' == 'f5d8607d5a27...ad13d622f33a6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
