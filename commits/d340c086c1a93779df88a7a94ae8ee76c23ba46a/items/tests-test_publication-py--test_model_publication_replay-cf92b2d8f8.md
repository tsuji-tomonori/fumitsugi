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
L240 stored["published"] == revisions[published] → 'dd5ee6986e67...4a0a73c300fad' == 'dd5ee6986e67...4a0a73c300fad'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd5ee6986e6...a0a73c300fad'} == {'dd5ee6986e6...a0a73c300fad'}
L239 stored["draft"] == revisions[draft] → 'b547e2a4bcfe...3ce571b4e1e76' == 'b547e2a4bcfe...3ce571b4e1e76'
L240 stored["published"] == revisions[published] → 'dd5ee6986e67...4a0a73c300fad' == 'dd5ee6986e67...4a0a73c300fad'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd5ee6986e6...a0a73c300fad'} == {'dd5ee6986e6...a0a73c300fad'}
L239 stored["draft"] == revisions[draft] → 'b547e2a4bcfe...3ce571b4e1e76' == 'b547e2a4bcfe...3ce571b4e1e76'
L240 stored["published"] == revisions[published] → 'dd5ee6986e67...4a0a73c300fad' == 'dd5ee6986e67...4a0a73c300fad'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'dd5ee6986e6...a0a73c300fad'} == {'dd5ee6986e6...a0a73c300fad'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b547e2a4bcfe...3ce571b4e1e76' == 'b547e2a4bcfe...3ce571b4e1e76'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b547e2a4bcf...a0a73c300fad'} == {'b547e2a4bcf...a0a73c300fad'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → 'bdd85711cf97...50887aead5f4d' == 'bdd85711cf97...50887aead5f4d'
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → 'bdd85711cf97...50887aead5f4d' == 'bdd85711cf97...50887aead5f4d'
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → '8dd4e205777e...b861e810e589b' == '8dd4e205777e...b861e810e589b'
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → '8dd4e205777e...b861e810e589b' == '8dd4e205777e...b861e810e589b'
L240 stored["published"] == revisions[published] → 'c80e7da8b035...ee68eea5169bc' == 'c80e7da8b035...ee68eea5169bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c80e7da8b03...e68eea5169bc'} == {'c80e7da8b03...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8dd4e205777e...b861e810e589b' == '8dd4e205777e...b861e810e589b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8dd4e205777...e68eea5169bc'} == {'8dd4e205777...e68eea5169bc'}
L239 stored["draft"] == revisions[draft] → '95098329bf83...b09c120e3d199' == '95098329bf83...b09c120e3d199'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '95098329bf83...b09c120e3d199' == '95098329bf83...b09c120e3d199'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3a78bb055f65...8733852d7a203' == '3a78bb055f65...8733852d7a203'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3a78bb055f65...8733852d7a203' == '3a78bb055f65...8733852d7a203'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
