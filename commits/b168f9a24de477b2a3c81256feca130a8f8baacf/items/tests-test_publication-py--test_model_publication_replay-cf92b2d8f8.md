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
L247 stored["published"] == revisions[published] → '7e613efe2f92...2046c8c3beb68' == '7e613efe2f92...2046c8c3beb68'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e613efe2f9...046c8c3beb68'} == {'7e613efe2f9...046c8c3beb68'}
L246 stored["draft"] == revisions[draft] → '51684bb833f4...f25239fbcf34b' == '51684bb833f4...f25239fbcf34b'
L247 stored["published"] == revisions[published] → '7e613efe2f92...2046c8c3beb68' == '7e613efe2f92...2046c8c3beb68'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e613efe2f9...046c8c3beb68'} == {'7e613efe2f9...046c8c3beb68'}
L246 stored["draft"] == revisions[draft] → '51684bb833f4...f25239fbcf34b' == '51684bb833f4...f25239fbcf34b'
L247 stored["published"] == revisions[published] → '7e613efe2f92...2046c8c3beb68' == '7e613efe2f92...2046c8c3beb68'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e613efe2f9...046c8c3beb68'} == {'7e613efe2f9...046c8c3beb68'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '51684bb833f4...f25239fbcf34b' == '51684bb833f4...f25239fbcf34b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'51684bb833f...046c8c3beb68'} == {'51684bb833f...046c8c3beb68'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → '8b5917e1980d...40a938bf3adb7' == '8b5917e1980d...40a938bf3adb7'
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → '8b5917e1980d...40a938bf3adb7' == '8b5917e1980d...40a938bf3adb7'
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → '270ae0d7bba9...463ca3649fff9' == '270ae0d7bba9...463ca3649fff9'
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → '270ae0d7bba9...463ca3649fff9' == '270ae0d7bba9...463ca3649fff9'
L247 stored["published"] == revisions[published] → '455efe5bc6cd...5460492e4fbff' == '455efe5bc6cd...5460492e4fbff'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'455efe5bc6c...460492e4fbff'} == {'455efe5bc6c...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '270ae0d7bba9...463ca3649fff9' == '270ae0d7bba9...463ca3649fff9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'270ae0d7bba...460492e4fbff'} == {'270ae0d7bba...460492e4fbff'}
L246 stored["draft"] == revisions[draft] → '970e415ad5e7...5a7af2db5b841' == '970e415ad5e7...5a7af2db5b841'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '970e415ad5e7...5a7af2db5b841' == '970e415ad5e7...5a7af2db5b841'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '852c3a9aaafe...67fd7e41e6884' == '852c3a9aaafe...67fd7e41e6884'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '852c3a9aaafe...67fd7e41e6884' == '852c3a9aaafe...67fd7e41e6884'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
