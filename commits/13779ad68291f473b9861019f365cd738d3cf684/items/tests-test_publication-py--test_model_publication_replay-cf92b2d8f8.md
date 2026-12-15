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
L247 stored["published"] == revisions[published] → '9da565f66bd0...d9cababf14c01' == '9da565f66bd0...d9cababf14c01'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9da565f66bd...9cababf14c01'} == {'9da565f66bd...9cababf14c01'}
L246 stored["draft"] == revisions[draft] → '73cad86d2ea0...7d9048e59a9f3' == '73cad86d2ea0...7d9048e59a9f3'
L247 stored["published"] == revisions[published] → '9da565f66bd0...d9cababf14c01' == '9da565f66bd0...d9cababf14c01'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9da565f66bd...9cababf14c01'} == {'9da565f66bd...9cababf14c01'}
L246 stored["draft"] == revisions[draft] → '73cad86d2ea0...7d9048e59a9f3' == '73cad86d2ea0...7d9048e59a9f3'
L247 stored["published"] == revisions[published] → '9da565f66bd0...d9cababf14c01' == '9da565f66bd0...d9cababf14c01'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9da565f66bd...9cababf14c01'} == {'9da565f66bd...9cababf14c01'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '73cad86d2ea0...7d9048e59a9f3' == '73cad86d2ea0...7d9048e59a9f3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'73cad86d2ea...9cababf14c01'} == {'73cad86d2ea...9cababf14c01'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → 'b27f9b16825b...0645bacc305c6' == 'b27f9b16825b...0645bacc305c6'
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → 'b27f9b16825b...0645bacc305c6' == 'b27f9b16825b...0645bacc305c6'
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → '55f2723f4e20...4f816450ef0f8' == '55f2723f4e20...4f816450ef0f8'
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → '55f2723f4e20...4f816450ef0f8' == '55f2723f4e20...4f816450ef0f8'
L247 stored["published"] == revisions[published] → 'de5091e3bae2...a7ea0dd70e0d9' == 'de5091e3bae2...a7ea0dd70e0d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5091e3bae...7ea0dd70e0d9'} == {'de5091e3bae...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '55f2723f4e20...4f816450ef0f8' == '55f2723f4e20...4f816450ef0f8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'55f2723f4e2...7ea0dd70e0d9'} == {'55f2723f4e2...7ea0dd70e0d9'}
L246 stored["draft"] == revisions[draft] → '611f9075fa1b...f56c634057cbd' == '611f9075fa1b...f56c634057cbd'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '611f9075fa1b...f56c634057cbd' == '611f9075fa1b...f56c634057cbd'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bf1ae58f7e7e...d0b17dc6848ac' == 'bf1ae58f7e7e...d0b17dc6848ac'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bf1ae58f7e7e...d0b17dc6848ac' == 'bf1ae58f7e7e...d0b17dc6848ac'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
