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
L240 stored["published"] == revisions[published] → '5bfc218b5210...e61794ebad489' == '5bfc218b5210...e61794ebad489'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bfc218b521...61794ebad489'} == {'5bfc218b521...61794ebad489'}
L239 stored["draft"] == revisions[draft] → 'b3e5b1c58bb3...6423ae159569a' == 'b3e5b1c58bb3...6423ae159569a'
L240 stored["published"] == revisions[published] → '5bfc218b5210...e61794ebad489' == '5bfc218b5210...e61794ebad489'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bfc218b521...61794ebad489'} == {'5bfc218b521...61794ebad489'}
L239 stored["draft"] == revisions[draft] → 'b3e5b1c58bb3...6423ae159569a' == 'b3e5b1c58bb3...6423ae159569a'
L240 stored["published"] == revisions[published] → '5bfc218b5210...e61794ebad489' == '5bfc218b5210...e61794ebad489'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bfc218b521...61794ebad489'} == {'5bfc218b521...61794ebad489'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b3e5b1c58bb3...6423ae159569a' == 'b3e5b1c58bb3...6423ae159569a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5bfc218b521...423ae159569a'} == {'5bfc218b521...423ae159569a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → '007ad1479aab...73c948842b109' == '007ad1479aab...73c948842b109'
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → '007ad1479aab...73c948842b109' == '007ad1479aab...73c948842b109'
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → '2a86856d33ef...85539c210aa49' == '2a86856d33ef...85539c210aa49'
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → '2a86856d33ef...85539c210aa49' == '2a86856d33ef...85539c210aa49'
L240 stored["published"] == revisions[published] → '3bb503eb374d...e6762bf9e2576' == '3bb503eb374d...e6762bf9e2576'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3bb503eb374...6762bf9e2576'} == {'3bb503eb374...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2a86856d33ef...85539c210aa49' == '2a86856d33ef...85539c210aa49'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2a86856d33e...6762bf9e2576'} == {'2a86856d33e...6762bf9e2576'}
L239 stored["draft"] == revisions[draft] → 'e24d9a7b1912...2e85d63230058' == 'e24d9a7b1912...2e85d63230058'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e24d9a7b1912...2e85d63230058' == 'e24d9a7b1912...2e85d63230058'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '884de07ecc54...13f6c20af03cc' == '884de07ecc54...13f6c20af03cc'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '884de07ecc54...13f6c20af03cc' == '884de07ecc54...13f6c20af03cc'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
