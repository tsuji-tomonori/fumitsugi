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
L247 stored["published"] == revisions[published] → '96089bb02773...2ecda8e9353f2' == '96089bb02773...2ecda8e9353f2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'96089bb0277...ecda8e9353f2'} == {'96089bb0277...ecda8e9353f2'}
L246 stored["draft"] == revisions[draft] → '707cfc467238...d88795e7977e8' == '707cfc467238...d88795e7977e8'
L247 stored["published"] == revisions[published] → '96089bb02773...2ecda8e9353f2' == '96089bb02773...2ecda8e9353f2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'96089bb0277...ecda8e9353f2'} == {'96089bb0277...ecda8e9353f2'}
L246 stored["draft"] == revisions[draft] → '707cfc467238...d88795e7977e8' == '707cfc467238...d88795e7977e8'
L247 stored["published"] == revisions[published] → '96089bb02773...2ecda8e9353f2' == '96089bb02773...2ecda8e9353f2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'96089bb0277...ecda8e9353f2'} == {'96089bb0277...ecda8e9353f2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '707cfc467238...d88795e7977e8' == '707cfc467238...d88795e7977e8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'707cfc46723...ecda8e9353f2'} == {'707cfc46723...ecda8e9353f2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → 'ef228f559443...cc7fe73ba98e1' == 'ef228f559443...cc7fe73ba98e1'
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → 'ef228f559443...cc7fe73ba98e1' == 'ef228f559443...cc7fe73ba98e1'
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → '3c92f82c927f...78f1033a85e8f' == '3c92f82c927f...78f1033a85e8f'
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → '3c92f82c927f...78f1033a85e8f' == '3c92f82c927f...78f1033a85e8f'
L247 stored["published"] == revisions[published] → 'a995260ddab1...453ecf018c7e7' == 'a995260ddab1...453ecf018c7e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a995260ddab...53ecf018c7e7'} == {'a995260ddab...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3c92f82c927f...78f1033a85e8f' == '3c92f82c927f...78f1033a85e8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c92f82c927...53ecf018c7e7'} == {'3c92f82c927...53ecf018c7e7'}
L246 stored["draft"] == revisions[draft] → '296779f3ee83...49ef6a83a5dc9' == '296779f3ee83...49ef6a83a5dc9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '296779f3ee83...49ef6a83a5dc9' == '296779f3ee83...49ef6a83a5dc9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '187f5e92c00f...58334b0a9a11b' == '187f5e92c00f...58334b0a9a11b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '187f5e92c00f...58334b0a9a11b' == '187f5e92c00f...58334b0a9a11b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
