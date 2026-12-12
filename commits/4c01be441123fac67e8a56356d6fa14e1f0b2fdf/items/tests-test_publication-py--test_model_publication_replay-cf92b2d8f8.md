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
L240 stored["published"] == revisions[published] → '543975daeaec...401b4d304890a' == '543975daeaec...401b4d304890a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543975daeae...01b4d304890a'} == {'543975daeae...01b4d304890a'}
L239 stored["draft"] == revisions[draft] → 'e0058012317e...6c55b8e25cbd6' == 'e0058012317e...6c55b8e25cbd6'
L240 stored["published"] == revisions[published] → '543975daeaec...401b4d304890a' == '543975daeaec...401b4d304890a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543975daeae...01b4d304890a'} == {'543975daeae...01b4d304890a'}
L239 stored["draft"] == revisions[draft] → 'e0058012317e...6c55b8e25cbd6' == 'e0058012317e...6c55b8e25cbd6'
L240 stored["published"] == revisions[published] → '543975daeaec...401b4d304890a' == '543975daeaec...401b4d304890a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543975daeae...01b4d304890a'} == {'543975daeae...01b4d304890a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e0058012317e...6c55b8e25cbd6' == 'e0058012317e...6c55b8e25cbd6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'543975daeae...c55b8e25cbd6'} == {'543975daeae...c55b8e25cbd6'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → 'ebc021654641...bc92dc56a4e4c' == 'ebc021654641...bc92dc56a4e4c'
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → 'ebc021654641...bc92dc56a4e4c' == 'ebc021654641...bc92dc56a4e4c'
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → '6e806bd56eae...39671abc8943d' == '6e806bd56eae...39671abc8943d'
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → '6e806bd56eae...39671abc8943d' == '6e806bd56eae...39671abc8943d'
L240 stored["published"] == revisions[published] → 'd200df286bcd...a1a613531f1a2' == 'd200df286bcd...a1a613531f1a2'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d200df286bc...1a613531f1a2'} == {'d200df286bc...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6e806bd56eae...39671abc8943d' == '6e806bd56eae...39671abc8943d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6e806bd56ea...1a613531f1a2'} == {'6e806bd56ea...1a613531f1a2'}
L239 stored["draft"] == revisions[draft] → '8aae2e0498ef...157ab3c7e1ec1' == '8aae2e0498ef...157ab3c7e1ec1'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8aae2e0498ef...157ab3c7e1ec1' == '8aae2e0498ef...157ab3c7e1ec1'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '197a9c00e8eb...fe5e57604a25a' == '197a9c00e8eb...fe5e57604a25a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '197a9c00e8eb...fe5e57604a25a' == '197a9c00e8eb...fe5e57604a25a'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
