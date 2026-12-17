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
L247 stored["published"] == revisions[published] → '8836f9c20198...efa7c12c11ab0' == '8836f9c20198...efa7c12c11ab0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8836f9c2019...fa7c12c11ab0'} == {'8836f9c2019...fa7c12c11ab0'}
L246 stored["draft"] == revisions[draft] → '092723689f24...3e137cd210b58' == '092723689f24...3e137cd210b58'
L247 stored["published"] == revisions[published] → '8836f9c20198...efa7c12c11ab0' == '8836f9c20198...efa7c12c11ab0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8836f9c2019...fa7c12c11ab0'} == {'8836f9c2019...fa7c12c11ab0'}
L246 stored["draft"] == revisions[draft] → '092723689f24...3e137cd210b58' == '092723689f24...3e137cd210b58'
L247 stored["published"] == revisions[published] → '8836f9c20198...efa7c12c11ab0' == '8836f9c20198...efa7c12c11ab0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8836f9c2019...fa7c12c11ab0'} == {'8836f9c2019...fa7c12c11ab0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '092723689f24...3e137cd210b58' == '092723689f24...3e137cd210b58'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'092723689f2...fa7c12c11ab0'} == {'092723689f2...fa7c12c11ab0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → 'eefe0b9e9405...952566d9815da' == 'eefe0b9e9405...952566d9815da'
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → 'eefe0b9e9405...952566d9815da' == 'eefe0b9e9405...952566d9815da'
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → 'c58e40292ca2...9a5e0b0fc6753' == 'c58e40292ca2...9a5e0b0fc6753'
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → 'c58e40292ca2...9a5e0b0fc6753' == 'c58e40292ca2...9a5e0b0fc6753'
L247 stored["published"] == revisions[published] → '60c28cfb9aee...5b94703da1d21' == '60c28cfb9aee...5b94703da1d21'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...b94703da1d21'} == {'60c28cfb9ae...b94703da1d21'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c58e40292ca2...9a5e0b0fc6753' == 'c58e40292ca2...9a5e0b0fc6753'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'60c28cfb9ae...a5e0b0fc6753'} == {'60c28cfb9ae...a5e0b0fc6753'}
L246 stored["draft"] == revisions[draft] → 'c544ebfc17a2...dc275a4c07a74' == 'c544ebfc17a2...dc275a4c07a74'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c544ebfc17a2...dc275a4c07a74' == 'c544ebfc17a2...dc275a4c07a74'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '429e2e4adc0c...5849f1050de23' == '429e2e4adc0c...5849f1050de23'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '429e2e4adc0c...5849f1050de23' == '429e2e4adc0c...5849f1050de23'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
