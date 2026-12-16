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
L247 stored["published"] == revisions[published] → 'ac2322e47bef...5c5341b1d812c' == 'ac2322e47bef...5c5341b1d812c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac2322e47be...c5341b1d812c'} == {'ac2322e47be...c5341b1d812c'}
L246 stored["draft"] == revisions[draft] → '49450dd93e25...b221d19fc2ad0' == '49450dd93e25...b221d19fc2ad0'
L247 stored["published"] == revisions[published] → 'ac2322e47bef...5c5341b1d812c' == 'ac2322e47bef...5c5341b1d812c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac2322e47be...c5341b1d812c'} == {'ac2322e47be...c5341b1d812c'}
L246 stored["draft"] == revisions[draft] → '49450dd93e25...b221d19fc2ad0' == '49450dd93e25...b221d19fc2ad0'
L247 stored["published"] == revisions[published] → 'ac2322e47bef...5c5341b1d812c' == 'ac2322e47bef...5c5341b1d812c'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ac2322e47be...c5341b1d812c'} == {'ac2322e47be...c5341b1d812c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '49450dd93e25...b221d19fc2ad0' == '49450dd93e25...b221d19fc2ad0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49450dd93e2...c5341b1d812c'} == {'49450dd93e2...c5341b1d812c'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → '80727ee12291...a09026b87c4fc' == '80727ee12291...a09026b87c4fc'
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → '80727ee12291...a09026b87c4fc' == '80727ee12291...a09026b87c4fc'
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → 'b390f197457f...3640eebc249db' == 'b390f197457f...3640eebc249db'
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → 'b390f197457f...3640eebc249db' == 'b390f197457f...3640eebc249db'
L247 stored["published"] == revisions[published] → '4eaa75c2f6b4...1ad5ac0cfce36' == '4eaa75c2f6b4...1ad5ac0cfce36'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...ad5ac0cfce36'} == {'4eaa75c2f6b...ad5ac0cfce36'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b390f197457f...3640eebc249db' == 'b390f197457f...3640eebc249db'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaa75c2f6b...640eebc249db'} == {'4eaa75c2f6b...640eebc249db'}
L246 stored["draft"] == revisions[draft] → 'bf33613a1243...f8f55c5f18424' == 'bf33613a1243...f8f55c5f18424'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bf33613a1243...f8f55c5f18424' == 'bf33613a1243...f8f55c5f18424'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a45b59bccfad...97242c65040ad' == 'a45b59bccfad...97242c65040ad'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a45b59bccfad...97242c65040ad' == 'a45b59bccfad...97242c65040ad'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
