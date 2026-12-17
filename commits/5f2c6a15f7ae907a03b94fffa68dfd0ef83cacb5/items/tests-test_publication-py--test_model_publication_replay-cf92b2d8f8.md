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
L247 stored["published"] == revisions[published] → '289f4044ccce...b0a973a5a3b85' == '289f4044ccce...b0a973a5a3b85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'289f4044ccc...0a973a5a3b85'} == {'289f4044ccc...0a973a5a3b85'}
L246 stored["draft"] == revisions[draft] → 'c3d793fcb524...a2438e4d9345d' == 'c3d793fcb524...a2438e4d9345d'
L247 stored["published"] == revisions[published] → '289f4044ccce...b0a973a5a3b85' == '289f4044ccce...b0a973a5a3b85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'289f4044ccc...0a973a5a3b85'} == {'289f4044ccc...0a973a5a3b85'}
L246 stored["draft"] == revisions[draft] → 'c3d793fcb524...a2438e4d9345d' == 'c3d793fcb524...a2438e4d9345d'
L247 stored["published"] == revisions[published] → '289f4044ccce...b0a973a5a3b85' == '289f4044ccce...b0a973a5a3b85'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'289f4044ccc...0a973a5a3b85'} == {'289f4044ccc...0a973a5a3b85'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c3d793fcb524...a2438e4d9345d' == 'c3d793fcb524...a2438e4d9345d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'289f4044ccc...2438e4d9345d'} == {'289f4044ccc...2438e4d9345d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → 'c3ca41e01b91...05da9dd8ee816' == 'c3ca41e01b91...05da9dd8ee816'
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → 'c3ca41e01b91...05da9dd8ee816' == 'c3ca41e01b91...05da9dd8ee816'
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → '97e301e4d7ce...6793c206ff78b' == '97e301e4d7ce...6793c206ff78b'
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → '97e301e4d7ce...6793c206ff78b' == '97e301e4d7ce...6793c206ff78b'
L247 stored["published"] == revisions[published] → '7c7b3209f9ef...b862c119c86f9' == '7c7b3209f9ef...b862c119c86f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...862c119c86f9'} == {'7c7b3209f9e...862c119c86f9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '97e301e4d7ce...6793c206ff78b' == '97e301e4d7ce...6793c206ff78b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7b3209f9e...793c206ff78b'} == {'7c7b3209f9e...793c206ff78b'}
L246 stored["draft"] == revisions[draft] → '5d1008c453b4...439062fb133a1' == '5d1008c453b4...439062fb133a1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5d1008c453b4...439062fb133a1' == '5d1008c453b4...439062fb133a1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '760f8cc1cdad...652dbdb7e9c56' == '760f8cc1cdad...652dbdb7e9c56'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '760f8cc1cdad...652dbdb7e9c56' == '760f8cc1cdad...652dbdb7e9c56'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
