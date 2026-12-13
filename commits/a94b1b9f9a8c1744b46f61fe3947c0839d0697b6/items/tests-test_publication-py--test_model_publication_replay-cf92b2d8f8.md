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
L240 stored["published"] == revisions[published] → '913e2999a19c...69a92d4a4c52d' == '913e2999a19c...69a92d4a4c52d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'913e2999a19...9a92d4a4c52d'} == {'913e2999a19...9a92d4a4c52d'}
L239 stored["draft"] == revisions[draft] → '0da3d7170881...2cbce2a7f1e72' == '0da3d7170881...2cbce2a7f1e72'
L240 stored["published"] == revisions[published] → '913e2999a19c...69a92d4a4c52d' == '913e2999a19c...69a92d4a4c52d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'913e2999a19...9a92d4a4c52d'} == {'913e2999a19...9a92d4a4c52d'}
L239 stored["draft"] == revisions[draft] → '0da3d7170881...2cbce2a7f1e72' == '0da3d7170881...2cbce2a7f1e72'
L240 stored["published"] == revisions[published] → '913e2999a19c...69a92d4a4c52d' == '913e2999a19c...69a92d4a4c52d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'913e2999a19...9a92d4a4c52d'} == {'913e2999a19...9a92d4a4c52d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0da3d7170881...2cbce2a7f1e72' == '0da3d7170881...2cbce2a7f1e72'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0da3d717088...9a92d4a4c52d'} == {'0da3d717088...9a92d4a4c52d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → '2f737d84ba03...6ec95b7b98229' == '2f737d84ba03...6ec95b7b98229'
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → '2f737d84ba03...6ec95b7b98229' == '2f737d84ba03...6ec95b7b98229'
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → 'ccb6cb3da6c1...8f165ea51c8cd' == 'ccb6cb3da6c1...8f165ea51c8cd'
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → 'ccb6cb3da6c1...8f165ea51c8cd' == 'ccb6cb3da6c1...8f165ea51c8cd'
L240 stored["published"] == revisions[published] → 'c6fb2340ee51...daf9ddb7e01a6' == 'c6fb2340ee51...daf9ddb7e01a6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...af9ddb7e01a6'} == {'c6fb2340ee5...af9ddb7e01a6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'ccb6cb3da6c1...8f165ea51c8cd' == 'ccb6cb3da6c1...8f165ea51c8cd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c6fb2340ee5...f165ea51c8cd'} == {'c6fb2340ee5...f165ea51c8cd'}
L239 stored["draft"] == revisions[draft] → '06f6f09ab88f...8bf7a6ba11d8e' == '06f6f09ab88f...8bf7a6ba11d8e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '06f6f09ab88f...8bf7a6ba11d8e' == '06f6f09ab88f...8bf7a6ba11d8e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f5af64628ab5...bf62e5200b42b' == 'f5af64628ab5...bf62e5200b42b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'f5af64628ab5...bf62e5200b42b' == 'f5af64628ab5...bf62e5200b42b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
