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
L247 stored["published"] == revisions[published] → '1317d4e59569...4ebed9cc1d474' == '1317d4e59569...4ebed9cc1d474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1317d4e5956...ebed9cc1d474'} == {'1317d4e5956...ebed9cc1d474'}
L246 stored["draft"] == revisions[draft] → 'ec377edcae73...b13be097480ba' == 'ec377edcae73...b13be097480ba'
L247 stored["published"] == revisions[published] → '1317d4e59569...4ebed9cc1d474' == '1317d4e59569...4ebed9cc1d474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1317d4e5956...ebed9cc1d474'} == {'1317d4e5956...ebed9cc1d474'}
L246 stored["draft"] == revisions[draft] → 'ec377edcae73...b13be097480ba' == 'ec377edcae73...b13be097480ba'
L247 stored["published"] == revisions[published] → '1317d4e59569...4ebed9cc1d474' == '1317d4e59569...4ebed9cc1d474'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1317d4e5956...ebed9cc1d474'} == {'1317d4e5956...ebed9cc1d474'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ec377edcae73...b13be097480ba' == 'ec377edcae73...b13be097480ba'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1317d4e5956...13be097480ba'} == {'1317d4e5956...13be097480ba'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → 'fc5b62f53880...c042422d52793' == 'fc5b62f53880...c042422d52793'
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → 'fc5b62f53880...c042422d52793' == 'fc5b62f53880...c042422d52793'
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → '680c24ed870f...64ce7f40ad6db' == '680c24ed870f...64ce7f40ad6db'
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → '680c24ed870f...64ce7f40ad6db' == '680c24ed870f...64ce7f40ad6db'
L247 stored["published"] == revisions[published] → '35a2b7c70de0...79324866cdec6' == '35a2b7c70de0...79324866cdec6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...9324866cdec6'} == {'35a2b7c70de...9324866cdec6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '680c24ed870f...64ce7f40ad6db' == '680c24ed870f...64ce7f40ad6db'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35a2b7c70de...4ce7f40ad6db'} == {'35a2b7c70de...4ce7f40ad6db'}
L246 stored["draft"] == revisions[draft] → 'cbd6faae72dd...a641cced0c51e' == 'cbd6faae72dd...a641cced0c51e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cbd6faae72dd...a641cced0c51e' == 'cbd6faae72dd...a641cced0c51e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '41eb4a68c2ef...fdc05122e6075' == '41eb4a68c2ef...fdc05122e6075'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '41eb4a68c2ef...fdc05122e6075' == '41eb4a68c2ef...fdc05122e6075'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
