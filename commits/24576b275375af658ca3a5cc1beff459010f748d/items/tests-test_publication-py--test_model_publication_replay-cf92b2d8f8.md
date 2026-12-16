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
L247 stored["published"] == revisions[published] → 'd4184343c75e...c939012e00be2' == 'd4184343c75e...c939012e00be2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4184343c75...939012e00be2'} == {'d4184343c75...939012e00be2'}
L246 stored["draft"] == revisions[draft] → '4af1fa276afe...055180cc7d757' == '4af1fa276afe...055180cc7d757'
L247 stored["published"] == revisions[published] → 'd4184343c75e...c939012e00be2' == 'd4184343c75e...c939012e00be2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4184343c75...939012e00be2'} == {'d4184343c75...939012e00be2'}
L246 stored["draft"] == revisions[draft] → '4af1fa276afe...055180cc7d757' == '4af1fa276afe...055180cc7d757'
L247 stored["published"] == revisions[published] → 'd4184343c75e...c939012e00be2' == 'd4184343c75e...c939012e00be2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4184343c75...939012e00be2'} == {'d4184343c75...939012e00be2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4af1fa276afe...055180cc7d757' == '4af1fa276afe...055180cc7d757'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4af1fa276af...939012e00be2'} == {'4af1fa276af...939012e00be2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → '0efcf9d8b676...9e6f81a436569' == '0efcf9d8b676...9e6f81a436569'
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → '0efcf9d8b676...9e6f81a436569' == '0efcf9d8b676...9e6f81a436569'
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → '979bae420c18...2bfd8f96f805e' == '979bae420c18...2bfd8f96f805e'
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → '979bae420c18...2bfd8f96f805e' == '979bae420c18...2bfd8f96f805e'
L247 stored["published"] == revisions[published] → 'da6bf180f901...0de7a2dd29123' == 'da6bf180f901...0de7a2dd29123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'da6bf180f90...de7a2dd29123'} == {'da6bf180f90...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '979bae420c18...2bfd8f96f805e' == '979bae420c18...2bfd8f96f805e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'979bae420c1...de7a2dd29123'} == {'979bae420c1...de7a2dd29123'}
L246 stored["draft"] == revisions[draft] → 'aaf453b62c20...68f0a56d8a956' == 'aaf453b62c20...68f0a56d8a956'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'aaf453b62c20...68f0a56d8a956' == 'aaf453b62c20...68f0a56d8a956'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a09683730063...d57a90210fdb8' == 'a09683730063...d57a90210fdb8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a09683730063...d57a90210fdb8' == 'a09683730063...d57a90210fdb8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
