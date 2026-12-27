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
L247 stored["published"] == revisions[published] → '856a4b376e30...55c3d2342e7ec' == '856a4b376e30...55c3d2342e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'856a4b376e3...5c3d2342e7ec'} == {'856a4b376e3...5c3d2342e7ec'}
L246 stored["draft"] == revisions[draft] → '5f4a914de363...a8146e4029f7e' == '5f4a914de363...a8146e4029f7e'
L247 stored["published"] == revisions[published] → '856a4b376e30...55c3d2342e7ec' == '856a4b376e30...55c3d2342e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'856a4b376e3...5c3d2342e7ec'} == {'856a4b376e3...5c3d2342e7ec'}
L246 stored["draft"] == revisions[draft] → '5f4a914de363...a8146e4029f7e' == '5f4a914de363...a8146e4029f7e'
L247 stored["published"] == revisions[published] → '856a4b376e30...55c3d2342e7ec' == '856a4b376e30...55c3d2342e7ec'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'856a4b376e3...5c3d2342e7ec'} == {'856a4b376e3...5c3d2342e7ec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5f4a914de363...a8146e4029f7e' == '5f4a914de363...a8146e4029f7e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f4a914de36...5c3d2342e7ec'} == {'5f4a914de36...5c3d2342e7ec'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → 'ba4b9a7b5a47...5e7d133ff1a06' == 'ba4b9a7b5a47...5e7d133ff1a06'
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → 'ba4b9a7b5a47...5e7d133ff1a06' == 'ba4b9a7b5a47...5e7d133ff1a06'
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → 'c589dc3508eb...a116beb9d7c78' == 'c589dc3508eb...a116beb9d7c78'
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → 'c589dc3508eb...a116beb9d7c78' == 'c589dc3508eb...a116beb9d7c78'
L247 stored["published"] == revisions[published] → '52943ff089df...101dd83ba0b58' == '52943ff089df...101dd83ba0b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...01dd83ba0b58'} == {'52943ff089d...01dd83ba0b58'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c589dc3508eb...a116beb9d7c78' == 'c589dc3508eb...a116beb9d7c78'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'52943ff089d...116beb9d7c78'} == {'52943ff089d...116beb9d7c78'}
L246 stored["draft"] == revisions[draft] → 'd95a1c1056d5...25bae358c4554' == 'd95a1c1056d5...25bae358c4554'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'd95a1c1056d5...25bae358c4554' == 'd95a1c1056d5...25bae358c4554'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '497b2b141136...4b88b4cc26677' == '497b2b141136...4b88b4cc26677'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '497b2b141136...4b88b4cc26677' == '497b2b141136...4b88b4cc26677'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
