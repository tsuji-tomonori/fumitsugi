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
L240 stored["published"] == revisions[published] → '3adcb7634632...3d0df0df74b2c' == '3adcb7634632...3d0df0df74b2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3adcb763463...d0df0df74b2c'} == {'3adcb763463...d0df0df74b2c'}
L239 stored["draft"] == revisions[draft] → '7d47a2bbc270...ed84aadc56135' == '7d47a2bbc270...ed84aadc56135'
L240 stored["published"] == revisions[published] → '3adcb7634632...3d0df0df74b2c' == '3adcb7634632...3d0df0df74b2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3adcb763463...d0df0df74b2c'} == {'3adcb763463...d0df0df74b2c'}
L239 stored["draft"] == revisions[draft] → '7d47a2bbc270...ed84aadc56135' == '7d47a2bbc270...ed84aadc56135'
L240 stored["published"] == revisions[published] → '3adcb7634632...3d0df0df74b2c' == '3adcb7634632...3d0df0df74b2c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3adcb763463...d0df0df74b2c'} == {'3adcb763463...d0df0df74b2c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7d47a2bbc270...ed84aadc56135' == '7d47a2bbc270...ed84aadc56135'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3adcb763463...d84aadc56135'} == {'3adcb763463...d84aadc56135'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → '5e91dfe9c289...42517caa17423' == '5e91dfe9c289...42517caa17423'
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → '5e91dfe9c289...42517caa17423' == '5e91dfe9c289...42517caa17423'
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → 'bbc9c9fc4de2...2d597fbd693c6' == 'bbc9c9fc4de2...2d597fbd693c6'
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → 'bbc9c9fc4de2...2d597fbd693c6' == 'bbc9c9fc4de2...2d597fbd693c6'
L240 stored["published"] == revisions[published] → 'e7b088155d60...abff78e21eeda' == 'e7b088155d60...abff78e21eeda'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7b088155d6...bff78e21eeda'} == {'e7b088155d6...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'bbc9c9fc4de2...2d597fbd693c6' == 'bbc9c9fc4de2...2d597fbd693c6'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bbc9c9fc4de...bff78e21eeda'} == {'bbc9c9fc4de...bff78e21eeda'}
L239 stored["draft"] == revisions[draft] → '1488ba84ad33...a2d1f97628b33' == '1488ba84ad33...a2d1f97628b33'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1488ba84ad33...a2d1f97628b33' == '1488ba84ad33...a2d1f97628b33'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '419473f896d3...8ebe3795de584' == '419473f896d3...8ebe3795de584'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '419473f896d3...8ebe3795de584' == '419473f896d3...8ebe3795de584'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
