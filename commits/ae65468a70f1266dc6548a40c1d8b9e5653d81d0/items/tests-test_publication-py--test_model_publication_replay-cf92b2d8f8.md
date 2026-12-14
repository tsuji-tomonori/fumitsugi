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
L240 stored["published"] == revisions[published] → '15cdf1755579...f42f54a746144' == '15cdf1755579...f42f54a746144'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15cdf175557...42f54a746144'} == {'15cdf175557...42f54a746144'}
L239 stored["draft"] == revisions[draft] → 'c918ce8a882a...d19d935fbcaa4' == 'c918ce8a882a...d19d935fbcaa4'
L240 stored["published"] == revisions[published] → '15cdf1755579...f42f54a746144' == '15cdf1755579...f42f54a746144'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15cdf175557...42f54a746144'} == {'15cdf175557...42f54a746144'}
L239 stored["draft"] == revisions[draft] → 'c918ce8a882a...d19d935fbcaa4' == 'c918ce8a882a...d19d935fbcaa4'
L240 stored["published"] == revisions[published] → '15cdf1755579...f42f54a746144' == '15cdf1755579...f42f54a746144'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15cdf175557...42f54a746144'} == {'15cdf175557...42f54a746144'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c918ce8a882a...d19d935fbcaa4' == 'c918ce8a882a...d19d935fbcaa4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'15cdf175557...19d935fbcaa4'} == {'15cdf175557...19d935fbcaa4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → '50ed0bb17dff...29592193d5ea6' == '50ed0bb17dff...29592193d5ea6'
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → '50ed0bb17dff...29592193d5ea6' == '50ed0bb17dff...29592193d5ea6'
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → '98df89c36c24...55aee73b76a60' == '98df89c36c24...55aee73b76a60'
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → '98df89c36c24...55aee73b76a60' == '98df89c36c24...55aee73b76a60'
L240 stored["published"] == revisions[published] → '2cd4080d8d7c...e39e6019a9389' == '2cd4080d8d7c...e39e6019a9389'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...39e6019a9389'} == {'2cd4080d8d7...39e6019a9389'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '98df89c36c24...55aee73b76a60' == '98df89c36c24...55aee73b76a60'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2cd4080d8d7...5aee73b76a60'} == {'2cd4080d8d7...5aee73b76a60'}
L239 stored["draft"] == revisions[draft] → '3b57dac2bb7c...8b465daaf01ee' == '3b57dac2bb7c...8b465daaf01ee'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '3b57dac2bb7c...8b465daaf01ee' == '3b57dac2bb7c...8b465daaf01ee'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9c827bd15dde...ab6463fcbb1c7' == '9c827bd15dde...ab6463fcbb1c7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '9c827bd15dde...ab6463fcbb1c7' == '9c827bd15dde...ab6463fcbb1c7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
