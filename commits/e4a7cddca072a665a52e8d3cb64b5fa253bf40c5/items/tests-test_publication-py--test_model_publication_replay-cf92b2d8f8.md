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
L240 stored["published"] == revisions[published] → '031cd073e234...a037d12ef74ec' == '031cd073e234...a037d12ef74ec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'031cd073e23...037d12ef74ec'} == {'031cd073e23...037d12ef74ec'}
L239 stored["draft"] == revisions[draft] → '0f29c621b5cb...2e8fe09288195' == '0f29c621b5cb...2e8fe09288195'
L240 stored["published"] == revisions[published] → '031cd073e234...a037d12ef74ec' == '031cd073e234...a037d12ef74ec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'031cd073e23...037d12ef74ec'} == {'031cd073e23...037d12ef74ec'}
L239 stored["draft"] == revisions[draft] → '0f29c621b5cb...2e8fe09288195' == '0f29c621b5cb...2e8fe09288195'
L240 stored["published"] == revisions[published] → '031cd073e234...a037d12ef74ec' == '031cd073e234...a037d12ef74ec'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'031cd073e23...037d12ef74ec'} == {'031cd073e23...037d12ef74ec'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0f29c621b5cb...2e8fe09288195' == '0f29c621b5cb...2e8fe09288195'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'031cd073e23...e8fe09288195'} == {'031cd073e23...e8fe09288195'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → 'dd84367df8f6...8797b8d00d0ce' == 'dd84367df8f6...8797b8d00d0ce'
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → 'dd84367df8f6...8797b8d00d0ce' == 'dd84367df8f6...8797b8d00d0ce'
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → 'b3eb85a910de...dad9651f7e7bd' == 'b3eb85a910de...dad9651f7e7bd'
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → 'b3eb85a910de...dad9651f7e7bd' == 'b3eb85a910de...dad9651f7e7bd'
L240 stored["published"] == revisions[published] → '8f9ec38b742e...cbc0a9ed78e48' == '8f9ec38b742e...cbc0a9ed78e48'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...bc0a9ed78e48'} == {'8f9ec38b742...bc0a9ed78e48'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b3eb85a910de...dad9651f7e7bd' == 'b3eb85a910de...dad9651f7e7bd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8f9ec38b742...ad9651f7e7bd'} == {'8f9ec38b742...ad9651f7e7bd'}
L239 stored["draft"] == revisions[draft] → '11c24ac6638a...5c6d164d120d5' == '11c24ac6638a...5c6d164d120d5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '11c24ac6638a...5c6d164d120d5' == '11c24ac6638a...5c6d164d120d5'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7d4f6cc44287...7ef2870605663' == '7d4f6cc44287...7ef2870605663'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7d4f6cc44287...7ef2870605663' == '7d4f6cc44287...7ef2870605663'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
