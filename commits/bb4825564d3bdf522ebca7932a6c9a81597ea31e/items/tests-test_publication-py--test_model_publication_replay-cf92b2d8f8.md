# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '83bccfd4db3e...b0c0f0de31b35' == '83bccfd4db3e...b0c0f0de31b35'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83bccfd4db3...0c0f0de31b35'} == {'83bccfd4db3...0c0f0de31b35'}
L246 stored["draft"] == revisions[draft] → 'fb0e75c6f74e...fc682750d9f6b' == 'fb0e75c6f74e...fc682750d9f6b'
L247 stored["published"] == revisions[published] → '83bccfd4db3e...b0c0f0de31b35' == '83bccfd4db3e...b0c0f0de31b35'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83bccfd4db3...0c0f0de31b35'} == {'83bccfd4db3...0c0f0de31b35'}
L246 stored["draft"] == revisions[draft] → 'fb0e75c6f74e...fc682750d9f6b' == 'fb0e75c6f74e...fc682750d9f6b'
L247 stored["published"] == revisions[published] → '83bccfd4db3e...b0c0f0de31b35' == '83bccfd4db3e...b0c0f0de31b35'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83bccfd4db3...0c0f0de31b35'} == {'83bccfd4db3...0c0f0de31b35'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'fb0e75c6f74e...fc682750d9f6b' == 'fb0e75c6f74e...fc682750d9f6b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83bccfd4db3...c682750d9f6b'} == {'83bccfd4db3...c682750d9f6b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → 'eeab822fab5d...74351b18a33ea' == 'eeab822fab5d...74351b18a33ea'
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → 'eeab822fab5d...74351b18a33ea' == 'eeab822fab5d...74351b18a33ea'
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → '7e2839df3236...4dec600274581' == '7e2839df3236...4dec600274581'
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → '7e2839df3236...4dec600274581' == '7e2839df3236...4dec600274581'
L247 stored["published"] == revisions[published] → '83cecc923815...4d3740c369549' == '83cecc923815...4d3740c369549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'83cecc92381...d3740c369549'} == {'83cecc92381...d3740c369549'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7e2839df3236...4dec600274581' == '7e2839df3236...4dec600274581'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7e2839df323...d3740c369549'} == {'7e2839df323...d3740c369549'}
L246 stored["draft"] == revisions[draft] → '45e1992722e4...e2c2bd9705347' == '45e1992722e4...e2c2bd9705347'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '45e1992722e4...e2c2bd9705347' == '45e1992722e4...e2c2bd9705347'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cd03313d401c...2b22baaf0e6b0' == 'cd03313d401c...2b22baaf0e6b0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cd03313d401c...2b22baaf0e6b0' == 'cd03313d401c...2b22baaf0e6b0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
