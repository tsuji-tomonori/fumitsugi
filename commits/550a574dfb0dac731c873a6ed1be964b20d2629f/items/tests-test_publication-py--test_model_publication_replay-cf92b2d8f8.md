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
L240 stored["published"] == revisions[published] → 'fbd66d7b8352...d5918b73d2833' == 'fbd66d7b8352...d5918b73d2833'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fbd66d7b835...5918b73d2833'} == {'fbd66d7b835...5918b73d2833'}
L239 stored["draft"] == revisions[draft] → '2951ef31ac83...a5992ce98ecc2' == '2951ef31ac83...a5992ce98ecc2'
L240 stored["published"] == revisions[published] → 'fbd66d7b8352...d5918b73d2833' == 'fbd66d7b8352...d5918b73d2833'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fbd66d7b835...5918b73d2833'} == {'fbd66d7b835...5918b73d2833'}
L239 stored["draft"] == revisions[draft] → '2951ef31ac83...a5992ce98ecc2' == '2951ef31ac83...a5992ce98ecc2'
L240 stored["published"] == revisions[published] → 'fbd66d7b8352...d5918b73d2833' == 'fbd66d7b8352...d5918b73d2833'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'fbd66d7b835...5918b73d2833'} == {'fbd66d7b835...5918b73d2833'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2951ef31ac83...a5992ce98ecc2' == '2951ef31ac83...a5992ce98ecc2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2951ef31ac8...5918b73d2833'} == {'2951ef31ac8...5918b73d2833'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → 'edb236220c85...8351512b80805' == 'edb236220c85...8351512b80805'
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → 'edb236220c85...8351512b80805' == 'edb236220c85...8351512b80805'
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → '39db9ab20cb9...2759fe62261a8' == '39db9ab20cb9...2759fe62261a8'
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → '39db9ab20cb9...2759fe62261a8' == '39db9ab20cb9...2759fe62261a8'
L240 stored["published"] == revisions[published] → 'eb65e5257171...98d61321a8469' == 'eb65e5257171...98d61321a8469'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'eb65e525717...8d61321a8469'} == {'eb65e525717...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '39db9ab20cb9...2759fe62261a8' == '39db9ab20cb9...2759fe62261a8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'39db9ab20cb...8d61321a8469'} == {'39db9ab20cb...8d61321a8469'}
L239 stored["draft"] == revisions[draft] → '0b73917c0912...bdafd1c231044' == '0b73917c0912...bdafd1c231044'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0b73917c0912...bdafd1c231044' == '0b73917c0912...bdafd1c231044'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ca16ab3bc780...fa03d9060b5a2' == 'ca16ab3bc780...fa03d9060b5a2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'ca16ab3bc780...fa03d9060b5a2' == 'ca16ab3bc780...fa03d9060b5a2'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
