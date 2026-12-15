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
L247 stored["published"] == revisions[published] → '5a491ea6f2fe...d79cd25b30221' == '5a491ea6f2fe...d79cd25b30221'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a491ea6f2f...79cd25b30221'} == {'5a491ea6f2f...79cd25b30221'}
L246 stored["draft"] == revisions[draft] → 'b2b01b683fb3...b87d6761f53f9' == 'b2b01b683fb3...b87d6761f53f9'
L247 stored["published"] == revisions[published] → '5a491ea6f2fe...d79cd25b30221' == '5a491ea6f2fe...d79cd25b30221'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a491ea6f2f...79cd25b30221'} == {'5a491ea6f2f...79cd25b30221'}
L246 stored["draft"] == revisions[draft] → 'b2b01b683fb3...b87d6761f53f9' == 'b2b01b683fb3...b87d6761f53f9'
L247 stored["published"] == revisions[published] → '5a491ea6f2fe...d79cd25b30221' == '5a491ea6f2fe...d79cd25b30221'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a491ea6f2f...79cd25b30221'} == {'5a491ea6f2f...79cd25b30221'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b2b01b683fb3...b87d6761f53f9' == 'b2b01b683fb3...b87d6761f53f9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a491ea6f2f...87d6761f53f9'} == {'5a491ea6f2f...87d6761f53f9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → 'e16e7e787408...54be5c227fcb1' == 'e16e7e787408...54be5c227fcb1'
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → 'e16e7e787408...54be5c227fcb1' == 'e16e7e787408...54be5c227fcb1'
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → '3e988c2ce18b...4599042fd718f' == '3e988c2ce18b...4599042fd718f'
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → '3e988c2ce18b...4599042fd718f' == '3e988c2ce18b...4599042fd718f'
L247 stored["published"] == revisions[published] → '697296b710ac...d99f94efb0245' == '697296b710ac...d99f94efb0245'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'697296b710a...99f94efb0245'} == {'697296b710a...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3e988c2ce18b...4599042fd718f' == '3e988c2ce18b...4599042fd718f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e988c2ce18...99f94efb0245'} == {'3e988c2ce18...99f94efb0245'}
L246 stored["draft"] == revisions[draft] → '086cdef02545...54921ee900250' == '086cdef02545...54921ee900250'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '086cdef02545...54921ee900250' == '086cdef02545...54921ee900250'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '15d03e3b4c38...fe50aad6c1beb' == '15d03e3b4c38...fe50aad6c1beb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '15d03e3b4c38...fe50aad6c1beb' == '15d03e3b4c38...fe50aad6c1beb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
