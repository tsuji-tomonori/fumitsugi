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
L240 stored["published"] == revisions[published] → 'bb73a3bd7fd3...9de76231b33fd' == 'bb73a3bd7fd3...9de76231b33fd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb73a3bd7fd...de76231b33fd'} == {'bb73a3bd7fd...de76231b33fd'}
L239 stored["draft"] == revisions[draft] → 'b7803337bf56...da162727ceda8' == 'b7803337bf56...da162727ceda8'
L240 stored["published"] == revisions[published] → 'bb73a3bd7fd3...9de76231b33fd' == 'bb73a3bd7fd3...9de76231b33fd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb73a3bd7fd...de76231b33fd'} == {'bb73a3bd7fd...de76231b33fd'}
L239 stored["draft"] == revisions[draft] → 'b7803337bf56...da162727ceda8' == 'b7803337bf56...da162727ceda8'
L240 stored["published"] == revisions[published] → 'bb73a3bd7fd3...9de76231b33fd' == 'bb73a3bd7fd3...9de76231b33fd'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bb73a3bd7fd...de76231b33fd'} == {'bb73a3bd7fd...de76231b33fd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'b7803337bf56...da162727ceda8' == 'b7803337bf56...da162727ceda8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b7803337bf5...de76231b33fd'} == {'b7803337bf5...de76231b33fd'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → 'bfd437abf4a3...28caf826bab0c' == 'bfd437abf4a3...28caf826bab0c'
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → 'bfd437abf4a3...28caf826bab0c' == 'bfd437abf4a3...28caf826bab0c'
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → '1e87f9a9468f...752d81e550211' == '1e87f9a9468f...752d81e550211'
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → '1e87f9a9468f...752d81e550211' == '1e87f9a9468f...752d81e550211'
L240 stored["published"] == revisions[published] → 'aa51b5201a11...1cd75b17e859c' == 'aa51b5201a11...1cd75b17e859c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'aa51b5201a1...cd75b17e859c'} == {'aa51b5201a1...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '1e87f9a9468f...752d81e550211' == '1e87f9a9468f...752d81e550211'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1e87f9a9468...cd75b17e859c'} == {'1e87f9a9468...cd75b17e859c'}
L239 stored["draft"] == revisions[draft] → '181c6d68461e...0313c733e3d74' == '181c6d68461e...0313c733e3d74'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '181c6d68461e...0313c733e3d74' == '181c6d68461e...0313c733e3d74'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '83d857650bd5...abc3aefbaa196' == '83d857650bd5...abc3aefbaa196'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '83d857650bd5...abc3aefbaa196' == '83d857650bd5...abc3aefbaa196'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
