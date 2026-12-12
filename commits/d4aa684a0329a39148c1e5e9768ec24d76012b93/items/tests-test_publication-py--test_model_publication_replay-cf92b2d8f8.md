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
L240 stored["published"] == revisions[published] → '43fa1f4c463c...4c05458043800' == '43fa1f4c463c...4c05458043800'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43fa1f4c463...c05458043800'} == {'43fa1f4c463...c05458043800'}
L239 stored["draft"] == revisions[draft] → 'c07e7ecba424...81fe8e5d5723e' == 'c07e7ecba424...81fe8e5d5723e'
L240 stored["published"] == revisions[published] → '43fa1f4c463c...4c05458043800' == '43fa1f4c463c...4c05458043800'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43fa1f4c463...c05458043800'} == {'43fa1f4c463...c05458043800'}
L239 stored["draft"] == revisions[draft] → 'c07e7ecba424...81fe8e5d5723e' == 'c07e7ecba424...81fe8e5d5723e'
L240 stored["published"] == revisions[published] → '43fa1f4c463c...4c05458043800' == '43fa1f4c463c...4c05458043800'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43fa1f4c463...c05458043800'} == {'43fa1f4c463...c05458043800'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c07e7ecba424...81fe8e5d5723e' == 'c07e7ecba424...81fe8e5d5723e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'43fa1f4c463...1fe8e5d5723e'} == {'43fa1f4c463...1fe8e5d5723e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → 'ade240435505...8f0d93e66d1c7' == 'ade240435505...8f0d93e66d1c7'
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → 'ade240435505...8f0d93e66d1c7' == 'ade240435505...8f0d93e66d1c7'
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → 'a3d242ad4b23...4e632a71b888f' == 'a3d242ad4b23...4e632a71b888f'
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → 'a3d242ad4b23...4e632a71b888f' == 'a3d242ad4b23...4e632a71b888f'
L240 stored["published"] == revisions[published] → '265c852e7ab2...9cb6b0ed4eb54' == '265c852e7ab2...9cb6b0ed4eb54'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...cb6b0ed4eb54'} == {'265c852e7ab...cb6b0ed4eb54'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a3d242ad4b23...4e632a71b888f' == 'a3d242ad4b23...4e632a71b888f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'265c852e7ab...e632a71b888f'} == {'265c852e7ab...e632a71b888f'}
L239 stored["draft"] == revisions[draft] → 'a57332c9ab47...2a4ec333a85cb' == 'a57332c9ab47...2a4ec333a85cb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a57332c9ab47...2a4ec333a85cb' == 'a57332c9ab47...2a4ec333a85cb'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bcd890f5c51a...48eeee947a385' == 'bcd890f5c51a...48eeee947a385'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bcd890f5c51a...48eeee947a385' == 'bcd890f5c51a...48eeee947a385'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
