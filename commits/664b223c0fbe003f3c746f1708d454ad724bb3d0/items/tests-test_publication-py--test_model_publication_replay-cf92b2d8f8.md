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
L240 stored["published"] == revisions[published] → 'db072d1d0537...28b5b7477716c' == 'db072d1d0537...28b5b7477716c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db072d1d053...8b5b7477716c'} == {'db072d1d053...8b5b7477716c'}
L239 stored["draft"] == revisions[draft] → '918050db0897...c0b412738ff11' == '918050db0897...c0b412738ff11'
L240 stored["published"] == revisions[published] → 'db072d1d0537...28b5b7477716c' == 'db072d1d0537...28b5b7477716c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db072d1d053...8b5b7477716c'} == {'db072d1d053...8b5b7477716c'}
L239 stored["draft"] == revisions[draft] → '918050db0897...c0b412738ff11' == '918050db0897...c0b412738ff11'
L240 stored["published"] == revisions[published] → 'db072d1d0537...28b5b7477716c' == 'db072d1d0537...28b5b7477716c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'db072d1d053...8b5b7477716c'} == {'db072d1d053...8b5b7477716c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '918050db0897...c0b412738ff11' == '918050db0897...c0b412738ff11'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'918050db089...8b5b7477716c'} == {'918050db089...8b5b7477716c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → 'c0867e4e910c...c15a9b760cf6c' == 'c0867e4e910c...c15a9b760cf6c'
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → 'c0867e4e910c...c15a9b760cf6c' == 'c0867e4e910c...c15a9b760cf6c'
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → '432c4a4e1e1b...8656bca864b27' == '432c4a4e1e1b...8656bca864b27'
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → '432c4a4e1e1b...8656bca864b27' == '432c4a4e1e1b...8656bca864b27'
L240 stored["published"] == revisions[published] → 'efa5f9697387...60e5c51f79bec' == 'efa5f9697387...60e5c51f79bec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa5f969738...0e5c51f79bec'} == {'efa5f969738...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '432c4a4e1e1b...8656bca864b27' == '432c4a4e1e1b...8656bca864b27'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'432c4a4e1e1...0e5c51f79bec'} == {'432c4a4e1e1...0e5c51f79bec'}
L239 stored["draft"] == revisions[draft] → 'a95df0b78271...a8e20f2c6f6ff' == 'a95df0b78271...a8e20f2c6f6ff'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a95df0b78271...a8e20f2c6f6ff' == 'a95df0b78271...a8e20f2c6f6ff'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '89da53f2146f...5392128224603' == '89da53f2146f...5392128224603'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '89da53f2146f...5392128224603' == '89da53f2146f...5392128224603'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
