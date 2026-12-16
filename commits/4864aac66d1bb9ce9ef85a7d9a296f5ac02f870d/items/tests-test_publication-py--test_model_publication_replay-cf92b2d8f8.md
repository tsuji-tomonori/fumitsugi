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
L247 stored["published"] == revisions[published] → '97fe7e4614d0...116ad6b355138' == '97fe7e4614d0...116ad6b355138'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97fe7e4614d...16ad6b355138'} == {'97fe7e4614d...16ad6b355138'}
L246 stored["draft"] == revisions[draft] → 'dd8ebd24a2c2...9d51f5c8f1597' == 'dd8ebd24a2c2...9d51f5c8f1597'
L247 stored["published"] == revisions[published] → '97fe7e4614d0...116ad6b355138' == '97fe7e4614d0...116ad6b355138'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97fe7e4614d...16ad6b355138'} == {'97fe7e4614d...16ad6b355138'}
L246 stored["draft"] == revisions[draft] → 'dd8ebd24a2c2...9d51f5c8f1597' == 'dd8ebd24a2c2...9d51f5c8f1597'
L247 stored["published"] == revisions[published] → '97fe7e4614d0...116ad6b355138' == '97fe7e4614d0...116ad6b355138'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97fe7e4614d...16ad6b355138'} == {'97fe7e4614d...16ad6b355138'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dd8ebd24a2c2...9d51f5c8f1597' == 'dd8ebd24a2c2...9d51f5c8f1597'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97fe7e4614d...d51f5c8f1597'} == {'97fe7e4614d...d51f5c8f1597'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → '0cdbc014047d...252dfa5bebc2b' == '0cdbc014047d...252dfa5bebc2b'
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → '0cdbc014047d...252dfa5bebc2b' == '0cdbc014047d...252dfa5bebc2b'
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → '6c5e1967a75f...70e89fd765ea6' == '6c5e1967a75f...70e89fd765ea6'
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → '6c5e1967a75f...70e89fd765ea6' == '6c5e1967a75f...70e89fd765ea6'
L247 stored["published"] == revisions[published] → '55ef6538fc12...2d21153287542' == '55ef6538fc12...2d21153287542'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...d21153287542'} == {'55ef6538fc1...d21153287542'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6c5e1967a75f...70e89fd765ea6' == '6c5e1967a75f...70e89fd765ea6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55ef6538fc1...0e89fd765ea6'} == {'55ef6538fc1...0e89fd765ea6'}
L246 stored["draft"] == revisions[draft] → 'deac84b484ba...32cb0881c6f38' == 'deac84b484ba...32cb0881c6f38'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'deac84b484ba...32cb0881c6f38' == 'deac84b484ba...32cb0881c6f38'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd6db818a7d22...9e5bed694ddcf' == 'd6db818a7d22...9e5bed694ddcf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd6db818a7d22...9e5bed694ddcf' == 'd6db818a7d22...9e5bed694ddcf'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
