# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a35532cfae11...8517c2cf18bfc' == 'a35532cfae11...8517c2cf18bfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a35532cfae1...517c2cf18bfc'} == {'a35532cfae1...517c2cf18bfc'}
L246 stored["draft"] == revisions[draft] → 'e63bf97c7443...b075838ef6235' == 'e63bf97c7443...b075838ef6235'
L247 stored["published"] == revisions[published] → 'a35532cfae11...8517c2cf18bfc' == 'a35532cfae11...8517c2cf18bfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a35532cfae1...517c2cf18bfc'} == {'a35532cfae1...517c2cf18bfc'}
L246 stored["draft"] == revisions[draft] → 'e63bf97c7443...b075838ef6235' == 'e63bf97c7443...b075838ef6235'
L247 stored["published"] == revisions[published] → 'a35532cfae11...8517c2cf18bfc' == 'a35532cfae11...8517c2cf18bfc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a35532cfae1...517c2cf18bfc'} == {'a35532cfae1...517c2cf18bfc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e63bf97c7443...b075838ef6235' == 'e63bf97c7443...b075838ef6235'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a35532cfae1...075838ef6235'} == {'a35532cfae1...075838ef6235'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → '049b6e70e5c1...52605eff392dd' == '049b6e70e5c1...52605eff392dd'
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → '049b6e70e5c1...52605eff392dd' == '049b6e70e5c1...52605eff392dd'
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → '79fecfef68b4...1fb9904704dcb' == '79fecfef68b4...1fb9904704dcb'
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → '79fecfef68b4...1fb9904704dcb' == '79fecfef68b4...1fb9904704dcb'
L247 stored["published"] == revisions[published] → 'ea91b981bd1d...aa3a3e77e2af4' == 'ea91b981bd1d...aa3a3e77e2af4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ea91b981bd1...a3a3e77e2af4'} == {'ea91b981bd1...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '79fecfef68b4...1fb9904704dcb' == '79fecfef68b4...1fb9904704dcb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'79fecfef68b...a3a3e77e2af4'} == {'79fecfef68b...a3a3e77e2af4'}
L246 stored["draft"] == revisions[draft] → 'f555cb8924d3...d70fb4b2faff1' == 'f555cb8924d3...d70fb4b2faff1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f555cb8924d3...d70fb4b2faff1' == 'f555cb8924d3...d70fb4b2faff1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c3114f0ffd3d...59e17a4292e29' == 'c3114f0ffd3d...59e17a4292e29'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c3114f0ffd3d...59e17a4292e29' == 'c3114f0ffd3d...59e17a4292e29'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
