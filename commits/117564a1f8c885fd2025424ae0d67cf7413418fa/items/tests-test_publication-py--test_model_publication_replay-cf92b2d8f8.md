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
L240 stored["published"] == revisions[published] → 'f28e3bfbd529...39eddac9b8b8d' == 'f28e3bfbd529...39eddac9b8b8d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f28e3bfbd52...9eddac9b8b8d'} == {'f28e3bfbd52...9eddac9b8b8d'}
L239 stored["draft"] == revisions[draft] → '7c9459fcef63...488f3880e72ff' == '7c9459fcef63...488f3880e72ff'
L240 stored["published"] == revisions[published] → 'f28e3bfbd529...39eddac9b8b8d' == 'f28e3bfbd529...39eddac9b8b8d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f28e3bfbd52...9eddac9b8b8d'} == {'f28e3bfbd52...9eddac9b8b8d'}
L239 stored["draft"] == revisions[draft] → '7c9459fcef63...488f3880e72ff' == '7c9459fcef63...488f3880e72ff'
L240 stored["published"] == revisions[published] → 'f28e3bfbd529...39eddac9b8b8d' == 'f28e3bfbd529...39eddac9b8b8d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f28e3bfbd52...9eddac9b8b8d'} == {'f28e3bfbd52...9eddac9b8b8d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7c9459fcef63...488f3880e72ff' == '7c9459fcef63...488f3880e72ff'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c9459fcef6...9eddac9b8b8d'} == {'7c9459fcef6...9eddac9b8b8d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → 'c0c71f7d3d2a...63274d1c3ebf8' == 'c0c71f7d3d2a...63274d1c3ebf8'
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → 'c0c71f7d3d2a...63274d1c3ebf8' == 'c0c71f7d3d2a...63274d1c3ebf8'
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → '5f8ee819474d...f99a1e54c040a' == '5f8ee819474d...f99a1e54c040a'
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → '5f8ee819474d...f99a1e54c040a' == '5f8ee819474d...f99a1e54c040a'
L240 stored["published"] == revisions[published] → 'c03d44c3d89b...bcf76d25dfbb6' == 'c03d44c3d89b...bcf76d25dfbb6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c03d44c3d89...cf76d25dfbb6'} == {'c03d44c3d89...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5f8ee819474d...f99a1e54c040a' == '5f8ee819474d...f99a1e54c040a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f8ee819474...cf76d25dfbb6'} == {'5f8ee819474...cf76d25dfbb6'}
L239 stored["draft"] == revisions[draft] → '0aa8b1d28293...04b9e31543a15' == '0aa8b1d28293...04b9e31543a15'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0aa8b1d28293...04b9e31543a15' == '0aa8b1d28293...04b9e31543a15'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '95acd5be2c72...7f67c97e3fb17' == '95acd5be2c72...7f67c97e3fb17'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '95acd5be2c72...7f67c97e3fb17' == '95acd5be2c72...7f67c97e3fb17'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
