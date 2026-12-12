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
L240 stored["published"] == revisions[published] → '15a89f3e9211...2ffcae13d94d2' == '15a89f3e9211...2ffcae13d94d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15a89f3e921...ffcae13d94d2'} == {'15a89f3e921...ffcae13d94d2'}
L239 stored["draft"] == revisions[draft] → '60b20acbd2ea...1c42ac374001f' == '60b20acbd2ea...1c42ac374001f'
L240 stored["published"] == revisions[published] → '15a89f3e9211...2ffcae13d94d2' == '15a89f3e9211...2ffcae13d94d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15a89f3e921...ffcae13d94d2'} == {'15a89f3e921...ffcae13d94d2'}
L239 stored["draft"] == revisions[draft] → '60b20acbd2ea...1c42ac374001f' == '60b20acbd2ea...1c42ac374001f'
L240 stored["published"] == revisions[published] → '15a89f3e9211...2ffcae13d94d2' == '15a89f3e9211...2ffcae13d94d2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15a89f3e921...ffcae13d94d2'} == {'15a89f3e921...ffcae13d94d2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '60b20acbd2ea...1c42ac374001f' == '60b20acbd2ea...1c42ac374001f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15a89f3e921...c42ac374001f'} == {'15a89f3e921...c42ac374001f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → 'fe8608ea88fd...441f36125f28a' == 'fe8608ea88fd...441f36125f28a'
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → 'fe8608ea88fd...441f36125f28a' == 'fe8608ea88fd...441f36125f28a'
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → '0d30d136db39...445399dcfdd7b' == '0d30d136db39...445399dcfdd7b'
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → '0d30d136db39...445399dcfdd7b' == '0d30d136db39...445399dcfdd7b'
L240 stored["published"] == revisions[published] → '6500f09602fa...3fc0dcb150b14' == '6500f09602fa...3fc0dcb150b14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6500f09602f...fc0dcb150b14'} == {'6500f09602f...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0d30d136db39...445399dcfdd7b' == '0d30d136db39...445399dcfdd7b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d30d136db3...fc0dcb150b14'} == {'0d30d136db3...fc0dcb150b14'}
L239 stored["draft"] == revisions[draft] → '0507cddb1a96...706bdd2a220d9' == '0507cddb1a96...706bdd2a220d9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0507cddb1a96...706bdd2a220d9' == '0507cddb1a96...706bdd2a220d9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '09a38772ff01...2dcb0b2de4bd0' == '09a38772ff01...2dcb0b2de4bd0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '09a38772ff01...2dcb0b2de4bd0' == '09a38772ff01...2dcb0b2de4bd0'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
