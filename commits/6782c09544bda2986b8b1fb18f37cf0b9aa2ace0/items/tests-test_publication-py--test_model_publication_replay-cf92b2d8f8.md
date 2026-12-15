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
L247 stored["published"] == revisions[published] → '4c4d385774e2...e6f249f3020d0' == '4c4d385774e2...e6f249f3020d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c4d385774e...6f249f3020d0'} == {'4c4d385774e...6f249f3020d0'}
L246 stored["draft"] == revisions[draft] → '33b2c0278f62...a41c24be80ccf' == '33b2c0278f62...a41c24be80ccf'
L247 stored["published"] == revisions[published] → '4c4d385774e2...e6f249f3020d0' == '4c4d385774e2...e6f249f3020d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c4d385774e...6f249f3020d0'} == {'4c4d385774e...6f249f3020d0'}
L246 stored["draft"] == revisions[draft] → '33b2c0278f62...a41c24be80ccf' == '33b2c0278f62...a41c24be80ccf'
L247 stored["published"] == revisions[published] → '4c4d385774e2...e6f249f3020d0' == '4c4d385774e2...e6f249f3020d0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4c4d385774e...6f249f3020d0'} == {'4c4d385774e...6f249f3020d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '33b2c0278f62...a41c24be80ccf' == '33b2c0278f62...a41c24be80ccf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'33b2c0278f6...6f249f3020d0'} == {'33b2c0278f6...6f249f3020d0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → '829ac3343590...cd156d432f0dd' == '829ac3343590...cd156d432f0dd'
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → '829ac3343590...cd156d432f0dd' == '829ac3343590...cd156d432f0dd'
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → 'bd04b4f0337b...9a7a04be60ae8' == 'bd04b4f0337b...9a7a04be60ae8'
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → 'bd04b4f0337b...9a7a04be60ae8' == 'bd04b4f0337b...9a7a04be60ae8'
L247 stored["published"] == revisions[published] → 'f0a620a828ab...cb6c3fb9f4d70' == 'f0a620a828ab...cb6c3fb9f4d70'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f0a620a828a...b6c3fb9f4d70'} == {'f0a620a828a...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bd04b4f0337b...9a7a04be60ae8' == 'bd04b4f0337b...9a7a04be60ae8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bd04b4f0337...b6c3fb9f4d70'} == {'bd04b4f0337...b6c3fb9f4d70'}
L246 stored["draft"] == revisions[draft] → '77860296af50...7d6cd93d4e6df' == '77860296af50...7d6cd93d4e6df'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '77860296af50...7d6cd93d4e6df' == '77860296af50...7d6cd93d4e6df'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '21d87f387052...5eee1605ff52f' == '21d87f387052...5eee1605ff52f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '21d87f387052...5eee1605ff52f' == '21d87f387052...5eee1605ff52f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
