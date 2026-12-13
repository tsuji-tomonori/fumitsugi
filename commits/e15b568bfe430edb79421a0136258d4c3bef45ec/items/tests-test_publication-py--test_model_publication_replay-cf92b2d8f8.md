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
L240 stored["published"] == revisions[published] → '56625dc3279c...b9130ed21b94b' == '56625dc3279c...b9130ed21b94b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'56625dc3279...9130ed21b94b'} == {'56625dc3279...9130ed21b94b'}
L239 stored["draft"] == revisions[draft] → '836321ac1893...438b07528f28e' == '836321ac1893...438b07528f28e'
L240 stored["published"] == revisions[published] → '56625dc3279c...b9130ed21b94b' == '56625dc3279c...b9130ed21b94b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'56625dc3279...9130ed21b94b'} == {'56625dc3279...9130ed21b94b'}
L239 stored["draft"] == revisions[draft] → '836321ac1893...438b07528f28e' == '836321ac1893...438b07528f28e'
L240 stored["published"] == revisions[published] → '56625dc3279c...b9130ed21b94b' == '56625dc3279c...b9130ed21b94b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'56625dc3279...9130ed21b94b'} == {'56625dc3279...9130ed21b94b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '836321ac1893...438b07528f28e' == '836321ac1893...438b07528f28e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'56625dc3279...38b07528f28e'} == {'56625dc3279...38b07528f28e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → 'a9c26e8b99e0...fdee9bffbf81e' == 'a9c26e8b99e0...fdee9bffbf81e'
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → 'a9c26e8b99e0...fdee9bffbf81e' == 'a9c26e8b99e0...fdee9bffbf81e'
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → '6a44bcaa2792...86cba5afba7a0' == '6a44bcaa2792...86cba5afba7a0'
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → '6a44bcaa2792...86cba5afba7a0' == '6a44bcaa2792...86cba5afba7a0'
L240 stored["published"] == revisions[published] → '59583301973a...4db3fa227cb55' == '59583301973a...4db3fa227cb55'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...db3fa227cb55'} == {'59583301973...db3fa227cb55'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6a44bcaa2792...86cba5afba7a0' == '6a44bcaa2792...86cba5afba7a0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'59583301973...6cba5afba7a0'} == {'59583301973...6cba5afba7a0'}
L239 stored["draft"] == revisions[draft] → 'b8b3a78fd1d9...e30a62584e63a' == 'b8b3a78fd1d9...e30a62584e63a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'b8b3a78fd1d9...e30a62584e63a' == 'b8b3a78fd1d9...e30a62584e63a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ea9dc5907117...663f96199837e' == 'ea9dc5907117...663f96199837e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ea9dc5907117...663f96199837e' == 'ea9dc5907117...663f96199837e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
