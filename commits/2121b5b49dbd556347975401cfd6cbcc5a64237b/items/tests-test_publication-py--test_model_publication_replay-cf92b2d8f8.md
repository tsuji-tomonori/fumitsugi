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
L240 stored["published"] == revisions[published] → '2924ea7be52c...76cbbca645e02' == '2924ea7be52c...76cbbca645e02'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2924ea7be52...6cbbca645e02'} == {'2924ea7be52...6cbbca645e02'}
L239 stored["draft"] == revisions[draft] → '088e415a1ee6...409bf67db19b5' == '088e415a1ee6...409bf67db19b5'
L240 stored["published"] == revisions[published] → '2924ea7be52c...76cbbca645e02' == '2924ea7be52c...76cbbca645e02'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2924ea7be52...6cbbca645e02'} == {'2924ea7be52...6cbbca645e02'}
L239 stored["draft"] == revisions[draft] → '088e415a1ee6...409bf67db19b5' == '088e415a1ee6...409bf67db19b5'
L240 stored["published"] == revisions[published] → '2924ea7be52c...76cbbca645e02' == '2924ea7be52c...76cbbca645e02'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2924ea7be52...6cbbca645e02'} == {'2924ea7be52...6cbbca645e02'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '088e415a1ee6...409bf67db19b5' == '088e415a1ee6...409bf67db19b5'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'088e415a1ee...6cbbca645e02'} == {'088e415a1ee...6cbbca645e02'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → '61a4fac26bd6...b4fa146043986' == '61a4fac26bd6...b4fa146043986'
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → '61a4fac26bd6...b4fa146043986' == '61a4fac26bd6...b4fa146043986'
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → '6ee237622a32...e00e79209a451' == '6ee237622a32...e00e79209a451'
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → '6ee237622a32...e00e79209a451' == '6ee237622a32...e00e79209a451'
L240 stored["published"] == revisions[published] → '1d58cb0fa7af...3b087ead64462' == '1d58cb0fa7af...3b087ead64462'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...b087ead64462'} == {'1d58cb0fa7a...b087ead64462'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6ee237622a32...e00e79209a451' == '6ee237622a32...e00e79209a451'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d58cb0fa7a...00e79209a451'} == {'1d58cb0fa7a...00e79209a451'}
L239 stored["draft"] == revisions[draft] → 'c7086c339fa6...e06bb309a5570' == 'c7086c339fa6...e06bb309a5570'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'c7086c339fa6...e06bb309a5570' == 'c7086c339fa6...e06bb309a5570'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '919dd70c6fce...e20aa49c36184' == '919dd70c6fce...e20aa49c36184'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '919dd70c6fce...e20aa49c36184' == '919dd70c6fce...e20aa49c36184'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
