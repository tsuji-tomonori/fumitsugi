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
L240 stored["published"] == revisions[published] → '416838b4a980...8466c2282c86f' == '416838b4a980...8466c2282c86f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'416838b4a98...466c2282c86f'} == {'416838b4a98...466c2282c86f'}
L239 stored["draft"] == revisions[draft] → 'd7f84f679325...a541a0f3d0fb8' == 'd7f84f679325...a541a0f3d0fb8'
L240 stored["published"] == revisions[published] → '416838b4a980...8466c2282c86f' == '416838b4a980...8466c2282c86f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'416838b4a98...466c2282c86f'} == {'416838b4a98...466c2282c86f'}
L239 stored["draft"] == revisions[draft] → 'd7f84f679325...a541a0f3d0fb8' == 'd7f84f679325...a541a0f3d0fb8'
L240 stored["published"] == revisions[published] → '416838b4a980...8466c2282c86f' == '416838b4a980...8466c2282c86f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'416838b4a98...466c2282c86f'} == {'416838b4a98...466c2282c86f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd7f84f679325...a541a0f3d0fb8' == 'd7f84f679325...a541a0f3d0fb8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'416838b4a98...541a0f3d0fb8'} == {'416838b4a98...541a0f3d0fb8'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → '4db69d58e043...3bdabde1dc95b' == '4db69d58e043...3bdabde1dc95b'
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → '4db69d58e043...3bdabde1dc95b' == '4db69d58e043...3bdabde1dc95b'
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → '18f2e7ae9e88...fce68cea448cc' == '18f2e7ae9e88...fce68cea448cc'
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → '18f2e7ae9e88...fce68cea448cc' == '18f2e7ae9e88...fce68cea448cc'
L240 stored["published"] == revisions[published] → '358d967713e3...2e6dc272288cf' == '358d967713e3...2e6dc272288cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'358d967713e...e6dc272288cf'} == {'358d967713e...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '18f2e7ae9e88...fce68cea448cc' == '18f2e7ae9e88...fce68cea448cc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'18f2e7ae9e8...e6dc272288cf'} == {'18f2e7ae9e8...e6dc272288cf'}
L239 stored["draft"] == revisions[draft] → 'd8527e81b1b7...bf2815c6189da' == 'd8527e81b1b7...bf2815c6189da'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'd8527e81b1b7...bf2815c6189da' == 'd8527e81b1b7...bf2815c6189da'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8dd37df91581...a38e463c6616c' == '8dd37df91581...a38e463c6616c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8dd37df91581...a38e463c6616c' == '8dd37df91581...a38e463c6616c'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
