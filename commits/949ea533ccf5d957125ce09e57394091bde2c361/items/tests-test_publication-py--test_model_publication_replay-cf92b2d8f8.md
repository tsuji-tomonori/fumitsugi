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
L247 stored["published"] == revisions[published] → '9043e68b1520...637713a4088d5' == '9043e68b1520...637713a4088d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9043e68b152...37713a4088d5'} == {'9043e68b152...37713a4088d5'}
L246 stored["draft"] == revisions[draft] → '4345afd53b14...6cd91d727ac07' == '4345afd53b14...6cd91d727ac07'
L247 stored["published"] == revisions[published] → '9043e68b1520...637713a4088d5' == '9043e68b1520...637713a4088d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9043e68b152...37713a4088d5'} == {'9043e68b152...37713a4088d5'}
L246 stored["draft"] == revisions[draft] → '4345afd53b14...6cd91d727ac07' == '4345afd53b14...6cd91d727ac07'
L247 stored["published"] == revisions[published] → '9043e68b1520...637713a4088d5' == '9043e68b1520...637713a4088d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9043e68b152...37713a4088d5'} == {'9043e68b152...37713a4088d5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '4345afd53b14...6cd91d727ac07' == '4345afd53b14...6cd91d727ac07'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4345afd53b1...37713a4088d5'} == {'4345afd53b1...37713a4088d5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → 'cb617eff86b9...a91fc4bf2bafb' == 'cb617eff86b9...a91fc4bf2bafb'
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → 'cb617eff86b9...a91fc4bf2bafb' == 'cb617eff86b9...a91fc4bf2bafb'
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → 'cca0c5b5bc9f...81fe44262ff66' == 'cca0c5b5bc9f...81fe44262ff66'
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → 'cca0c5b5bc9f...81fe44262ff66' == 'cca0c5b5bc9f...81fe44262ff66'
L247 stored["published"] == revisions[published] → 'e49f73a27275...41df9db4da560' == 'e49f73a27275...41df9db4da560'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e49f73a2727...1df9db4da560'} == {'e49f73a2727...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cca0c5b5bc9f...81fe44262ff66' == 'cca0c5b5bc9f...81fe44262ff66'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cca0c5b5bc9...1df9db4da560'} == {'cca0c5b5bc9...1df9db4da560'}
L246 stored["draft"] == revisions[draft] → '07413221b893...4589aef2f70d0' == '07413221b893...4589aef2f70d0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '07413221b893...4589aef2f70d0' == '07413221b893...4589aef2f70d0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '120d3975ec9b...a8e5edb2fe864' == '120d3975ec9b...a8e5edb2fe864'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '120d3975ec9b...a8e5edb2fe864' == '120d3975ec9b...a8e5edb2fe864'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
