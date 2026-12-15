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
L247 stored["published"] == revisions[published] → 'ffb3520d965f...65b4de459f00e' == 'ffb3520d965f...65b4de459f00e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ffb3520d965...5b4de459f00e'} == {'ffb3520d965...5b4de459f00e'}
L246 stored["draft"] == revisions[draft] → '25157a637fbe...e0d35df3b95cc' == '25157a637fbe...e0d35df3b95cc'
L247 stored["published"] == revisions[published] → 'ffb3520d965f...65b4de459f00e' == 'ffb3520d965f...65b4de459f00e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ffb3520d965...5b4de459f00e'} == {'ffb3520d965...5b4de459f00e'}
L246 stored["draft"] == revisions[draft] → '25157a637fbe...e0d35df3b95cc' == '25157a637fbe...e0d35df3b95cc'
L247 stored["published"] == revisions[published] → 'ffb3520d965f...65b4de459f00e' == 'ffb3520d965f...65b4de459f00e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ffb3520d965...5b4de459f00e'} == {'ffb3520d965...5b4de459f00e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '25157a637fbe...e0d35df3b95cc' == '25157a637fbe...e0d35df3b95cc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'25157a637fb...5b4de459f00e'} == {'25157a637fb...5b4de459f00e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → '7ec3ff82339e...4c62041559c83' == '7ec3ff82339e...4c62041559c83'
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → '7ec3ff82339e...4c62041559c83' == '7ec3ff82339e...4c62041559c83'
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → '94d0363ee2d7...7151a96b65e24' == '94d0363ee2d7...7151a96b65e24'
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → '94d0363ee2d7...7151a96b65e24' == '94d0363ee2d7...7151a96b65e24'
L247 stored["published"] == revisions[published] → 'a8df8ff32906...c296b73344fa1' == 'a8df8ff32906...c296b73344fa1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a8df8ff3290...296b73344fa1'} == {'a8df8ff3290...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '94d0363ee2d7...7151a96b65e24' == '94d0363ee2d7...7151a96b65e24'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'94d0363ee2d...296b73344fa1'} == {'94d0363ee2d...296b73344fa1'}
L246 stored["draft"] == revisions[draft] → '93c92e3980cb...7172f044a3464' == '93c92e3980cb...7172f044a3464'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '93c92e3980cb...7172f044a3464' == '93c92e3980cb...7172f044a3464'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '616e292b2fd2...d2a8cfc56376b' == '616e292b2fd2...d2a8cfc56376b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '616e292b2fd2...d2a8cfc56376b' == '616e292b2fd2...d2a8cfc56376b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
