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
L247 stored["published"] == revisions[published] → '6a8c53f823d1...0c0d626031ed7' == '6a8c53f823d1...0c0d626031ed7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a8c53f823d...c0d626031ed7'} == {'6a8c53f823d...c0d626031ed7'}
L246 stored["draft"] == revisions[draft] → '0b8ac8eb21c6...0231a258c1956' == '0b8ac8eb21c6...0231a258c1956'
L247 stored["published"] == revisions[published] → '6a8c53f823d1...0c0d626031ed7' == '6a8c53f823d1...0c0d626031ed7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a8c53f823d...c0d626031ed7'} == {'6a8c53f823d...c0d626031ed7'}
L246 stored["draft"] == revisions[draft] → '0b8ac8eb21c6...0231a258c1956' == '0b8ac8eb21c6...0231a258c1956'
L247 stored["published"] == revisions[published] → '6a8c53f823d1...0c0d626031ed7' == '6a8c53f823d1...0c0d626031ed7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6a8c53f823d...c0d626031ed7'} == {'6a8c53f823d...c0d626031ed7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0b8ac8eb21c6...0231a258c1956' == '0b8ac8eb21c6...0231a258c1956'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b8ac8eb21c...c0d626031ed7'} == {'0b8ac8eb21c...c0d626031ed7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → '9d20f33e73d8...ad08ff1d4e996' == '9d20f33e73d8...ad08ff1d4e996'
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → '9d20f33e73d8...ad08ff1d4e996' == '9d20f33e73d8...ad08ff1d4e996'
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → '17bee67f2bb9...fb30356472802' == '17bee67f2bb9...fb30356472802'
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → '17bee67f2bb9...fb30356472802' == '17bee67f2bb9...fb30356472802'
L247 stored["published"] == revisions[published] → 'e4abfcf24d82...aecaa55383a33' == 'e4abfcf24d82...aecaa55383a33'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e4abfcf24d8...ecaa55383a33'} == {'e4abfcf24d8...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '17bee67f2bb9...fb30356472802' == '17bee67f2bb9...fb30356472802'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17bee67f2bb...ecaa55383a33'} == {'17bee67f2bb...ecaa55383a33'}
L246 stored["draft"] == revisions[draft] → '452ea85efb0a...e7c48ae67d1e1' == '452ea85efb0a...e7c48ae67d1e1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '452ea85efb0a...e7c48ae67d1e1' == '452ea85efb0a...e7c48ae67d1e1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3c6bfb169e3a...2c0ec17a133e7' == '3c6bfb169e3a...2c0ec17a133e7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '3c6bfb169e3a...2c0ec17a133e7' == '3c6bfb169e3a...2c0ec17a133e7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
