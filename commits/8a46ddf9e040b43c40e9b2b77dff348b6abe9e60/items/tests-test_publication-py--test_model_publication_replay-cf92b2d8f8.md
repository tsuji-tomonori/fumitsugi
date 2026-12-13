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
L240 stored["published"] == revisions[published] → '5644471feefb...b866ebca20858' == '5644471feefb...b866ebca20858'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5644471feef...866ebca20858'} == {'5644471feef...866ebca20858'}
L239 stored["draft"] == revisions[draft] → '50a5d09cd133...688233b0bb167' == '50a5d09cd133...688233b0bb167'
L240 stored["published"] == revisions[published] → '5644471feefb...b866ebca20858' == '5644471feefb...b866ebca20858'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5644471feef...866ebca20858'} == {'5644471feef...866ebca20858'}
L239 stored["draft"] == revisions[draft] → '50a5d09cd133...688233b0bb167' == '50a5d09cd133...688233b0bb167'
L240 stored["published"] == revisions[published] → '5644471feefb...b866ebca20858' == '5644471feefb...b866ebca20858'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5644471feef...866ebca20858'} == {'5644471feef...866ebca20858'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '50a5d09cd133...688233b0bb167' == '50a5d09cd133...688233b0bb167'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'50a5d09cd13...866ebca20858'} == {'50a5d09cd13...866ebca20858'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → '3f15afadf732...5d92cd561de51' == '3f15afadf732...5d92cd561de51'
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → '3f15afadf732...5d92cd561de51' == '3f15afadf732...5d92cd561de51'
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → 'b337245f2ee7...614dfdc1e6da0' == 'b337245f2ee7...614dfdc1e6da0'
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → 'b337245f2ee7...614dfdc1e6da0' == 'b337245f2ee7...614dfdc1e6da0'
L240 stored["published"] == revisions[published] → '8b7f1d5e8da9...c0ffdb3d3392e' == '8b7f1d5e8da9...c0ffdb3d3392e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...0ffdb3d3392e'} == {'8b7f1d5e8da...0ffdb3d3392e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b337245f2ee7...614dfdc1e6da0' == 'b337245f2ee7...614dfdc1e6da0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8b7f1d5e8da...14dfdc1e6da0'} == {'8b7f1d5e8da...14dfdc1e6da0'}
L239 stored["draft"] == revisions[draft] → 'e21234c666ed...82f5a80d3893e' == 'e21234c666ed...82f5a80d3893e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e21234c666ed...82f5a80d3893e' == 'e21234c666ed...82f5a80d3893e'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '91d5f790a7db...8f3643ffb12b7' == '91d5f790a7db...8f3643ffb12b7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '91d5f790a7db...8f3643ffb12b7' == '91d5f790a7db...8f3643ffb12b7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
