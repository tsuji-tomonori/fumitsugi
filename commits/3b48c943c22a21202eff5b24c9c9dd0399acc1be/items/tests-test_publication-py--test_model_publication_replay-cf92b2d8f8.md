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
L247 stored["published"] == revisions[published] → 'b9f258727695...b249307ef7b1f' == 'b9f258727695...b249307ef7b1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b9f25872769...249307ef7b1f'} == {'b9f25872769...249307ef7b1f'}
L246 stored["draft"] == revisions[draft] → '97b67a03c03a...1062ca43a21cb' == '97b67a03c03a...1062ca43a21cb'
L247 stored["published"] == revisions[published] → 'b9f258727695...b249307ef7b1f' == 'b9f258727695...b249307ef7b1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b9f25872769...249307ef7b1f'} == {'b9f25872769...249307ef7b1f'}
L246 stored["draft"] == revisions[draft] → '97b67a03c03a...1062ca43a21cb' == '97b67a03c03a...1062ca43a21cb'
L247 stored["published"] == revisions[published] → 'b9f258727695...b249307ef7b1f' == 'b9f258727695...b249307ef7b1f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b9f25872769...249307ef7b1f'} == {'b9f25872769...249307ef7b1f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '97b67a03c03a...1062ca43a21cb' == '97b67a03c03a...1062ca43a21cb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'97b67a03c03...249307ef7b1f'} == {'97b67a03c03...249307ef7b1f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → 'bab169a809ed...31bf599274f2d' == 'bab169a809ed...31bf599274f2d'
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → 'bab169a809ed...31bf599274f2d' == 'bab169a809ed...31bf599274f2d'
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → '2da50fd72aff...6cd62ecaeec04' == '2da50fd72aff...6cd62ecaeec04'
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → '2da50fd72aff...6cd62ecaeec04' == '2da50fd72aff...6cd62ecaeec04'
L247 stored["published"] == revisions[published] → '06466eeda478...36a3e3f7f887e' == '06466eeda478...36a3e3f7f887e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...6a3e3f7f887e'} == {'06466eeda47...6a3e3f7f887e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2da50fd72aff...6cd62ecaeec04' == '2da50fd72aff...6cd62ecaeec04'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'06466eeda47...cd62ecaeec04'} == {'06466eeda47...cd62ecaeec04'}
L246 stored["draft"] == revisions[draft] → '5cb2bf74b665...0dcb043f71263' == '5cb2bf74b665...0dcb043f71263'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5cb2bf74b665...0dcb043f71263' == '5cb2bf74b665...0dcb043f71263'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'eef836f3c46b...0eed4c3f159d1' == 'eef836f3c46b...0eed4c3f159d1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'eef836f3c46b...0eed4c3f159d1' == 'eef836f3c46b...0eed4c3f159d1'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
