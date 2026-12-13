# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '05d00dc482e4...0bcd5e82c8f3d' == '05d00dc482e4...0bcd5e82c8f3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05d00dc482e...bcd5e82c8f3d'} == {'05d00dc482e...bcd5e82c8f3d'}
L239 stored["draft"] == revisions[draft] → '1419e0f64669...dc55cdbce5edb' == '1419e0f64669...dc55cdbce5edb'
L240 stored["published"] == revisions[published] → '05d00dc482e4...0bcd5e82c8f3d' == '05d00dc482e4...0bcd5e82c8f3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05d00dc482e...bcd5e82c8f3d'} == {'05d00dc482e...bcd5e82c8f3d'}
L239 stored["draft"] == revisions[draft] → '1419e0f64669...dc55cdbce5edb' == '1419e0f64669...dc55cdbce5edb'
L240 stored["published"] == revisions[published] → '05d00dc482e4...0bcd5e82c8f3d' == '05d00dc482e4...0bcd5e82c8f3d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05d00dc482e...bcd5e82c8f3d'} == {'05d00dc482e...bcd5e82c8f3d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1419e0f64669...dc55cdbce5edb' == '1419e0f64669...dc55cdbce5edb'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'05d00dc482e...c55cdbce5edb'} == {'05d00dc482e...c55cdbce5edb'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → '346edf500041...6d3de29407541' == '346edf500041...6d3de29407541'
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → '346edf500041...6d3de29407541' == '346edf500041...6d3de29407541'
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → '7c9780a99d08...4e40a3e87c0b2' == '7c9780a99d08...4e40a3e87c0b2'
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → '7c9780a99d08...4e40a3e87c0b2' == '7c9780a99d08...4e40a3e87c0b2'
L240 stored["published"] == revisions[published] → '529201ecef97...98fd3a79ccf9f' == '529201ecef97...98fd3a79ccf9f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...8fd3a79ccf9f'} == {'529201ecef9...8fd3a79ccf9f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7c9780a99d08...4e40a3e87c0b2' == '7c9780a99d08...4e40a3e87c0b2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'529201ecef9...e40a3e87c0b2'} == {'529201ecef9...e40a3e87c0b2'}
L239 stored["draft"] == revisions[draft] → 'c11581581521...19c6e1779d9f2' == 'c11581581521...19c6e1779d9f2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c11581581521...19c6e1779d9f2' == 'c11581581521...19c6e1779d9f2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0974c7e3a924...a9d92fc7994ae' == '0974c7e3a924...a9d92fc7994ae'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0974c7e3a924...a9d92fc7994ae' == '0974c7e3a924...a9d92fc7994ae'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
