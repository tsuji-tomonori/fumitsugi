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
L247 stored["published"] == revisions[published] → 'ebfaa909aefd...d9b28efe3a537' == 'ebfaa909aefd...d9b28efe3a537'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ebfaa909aef...9b28efe3a537'} == {'ebfaa909aef...9b28efe3a537'}
L246 stored["draft"] == revisions[draft] → '4599fc7b2e10...5b447404049d0' == '4599fc7b2e10...5b447404049d0'
L247 stored["published"] == revisions[published] → 'ebfaa909aefd...d9b28efe3a537' == 'ebfaa909aefd...d9b28efe3a537'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ebfaa909aef...9b28efe3a537'} == {'ebfaa909aef...9b28efe3a537'}
L246 stored["draft"] == revisions[draft] → '4599fc7b2e10...5b447404049d0' == '4599fc7b2e10...5b447404049d0'
L247 stored["published"] == revisions[published] → 'ebfaa909aefd...d9b28efe3a537' == 'ebfaa909aefd...d9b28efe3a537'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ebfaa909aef...9b28efe3a537'} == {'ebfaa909aef...9b28efe3a537'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4599fc7b2e10...5b447404049d0' == '4599fc7b2e10...5b447404049d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4599fc7b2e1...9b28efe3a537'} == {'4599fc7b2e1...9b28efe3a537'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → 'b2d66ed702b8...22954112a29ff' == 'b2d66ed702b8...22954112a29ff'
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → 'b2d66ed702b8...22954112a29ff' == 'b2d66ed702b8...22954112a29ff'
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → '013442846d2f...83fb41f9170b8' == '013442846d2f...83fb41f9170b8'
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → '013442846d2f...83fb41f9170b8' == '013442846d2f...83fb41f9170b8'
L247 stored["published"] == revisions[published] → '4dc1ca65770c...2108324d333e9' == '4dc1ca65770c...2108324d333e9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4dc1ca65770...108324d333e9'} == {'4dc1ca65770...108324d333e9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '013442846d2f...83fb41f9170b8' == '013442846d2f...83fb41f9170b8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'013442846d2...108324d333e9'} == {'013442846d2...108324d333e9'}
L246 stored["draft"] == revisions[draft] → '2ec5f16340ae...85d5d965d68b8' == '2ec5f16340ae...85d5d965d68b8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2ec5f16340ae...85d5d965d68b8' == '2ec5f16340ae...85d5d965d68b8'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fe55cab491d2...0caefa362e02f' == 'fe55cab491d2...0caefa362e02f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fe55cab491d2...0caefa362e02f' == 'fe55cab491d2...0caefa362e02f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
