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
L240 stored["published"] == revisions[published] → '17149ba7f6be...e00eacca98c8e' == '17149ba7f6be...e00eacca98c8e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17149ba7f6b...00eacca98c8e'} == {'17149ba7f6b...00eacca98c8e'}
L239 stored["draft"] == revisions[draft] → '2e19c089786d...64cc0dbb88e38' == '2e19c089786d...64cc0dbb88e38'
L240 stored["published"] == revisions[published] → '17149ba7f6be...e00eacca98c8e' == '17149ba7f6be...e00eacca98c8e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17149ba7f6b...00eacca98c8e'} == {'17149ba7f6b...00eacca98c8e'}
L239 stored["draft"] == revisions[draft] → '2e19c089786d...64cc0dbb88e38' == '2e19c089786d...64cc0dbb88e38'
L240 stored["published"] == revisions[published] → '17149ba7f6be...e00eacca98c8e' == '17149ba7f6be...e00eacca98c8e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17149ba7f6b...00eacca98c8e'} == {'17149ba7f6b...00eacca98c8e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2e19c089786d...64cc0dbb88e38' == '2e19c089786d...64cc0dbb88e38'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17149ba7f6b...4cc0dbb88e38'} == {'17149ba7f6b...4cc0dbb88e38'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → '99d1402baa6b...d7a81b5832f14' == '99d1402baa6b...d7a81b5832f14'
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → '99d1402baa6b...d7a81b5832f14' == '99d1402baa6b...d7a81b5832f14'
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → 'd3520648cbb8...a03f806adbe1a' == 'd3520648cbb8...a03f806adbe1a'
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → 'd3520648cbb8...a03f806adbe1a' == 'd3520648cbb8...a03f806adbe1a'
L240 stored["published"] == revisions[published] → 'a5c928b96dd9...afe7efa84e79c' == 'a5c928b96dd9...afe7efa84e79c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...fe7efa84e79c'} == {'a5c928b96dd...fe7efa84e79c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd3520648cbb8...a03f806adbe1a' == 'd3520648cbb8...a03f806adbe1a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a5c928b96dd...03f806adbe1a'} == {'a5c928b96dd...03f806adbe1a'}
L239 stored["draft"] == revisions[draft] → 'f7f21ed34319...d1f187cc9e779' == 'f7f21ed34319...d1f187cc9e779'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f7f21ed34319...d1f187cc9e779' == 'f7f21ed34319...d1f187cc9e779'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'adf3f64b694b...8c562c4138ee0' == 'adf3f64b694b...8c562c4138ee0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'adf3f64b694b...8c562c4138ee0' == 'adf3f64b694b...8c562c4138ee0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
