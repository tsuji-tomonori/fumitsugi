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
L247 stored["published"] == revisions[published] → '490b0106ecac...cd468479bff51' == '490b0106ecac...cd468479bff51'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'490b0106eca...d468479bff51'} == {'490b0106eca...d468479bff51'}
L246 stored["draft"] == revisions[draft] → '68e0be69e401...0252dc2dface9' == '68e0be69e401...0252dc2dface9'
L247 stored["published"] == revisions[published] → '490b0106ecac...cd468479bff51' == '490b0106ecac...cd468479bff51'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'490b0106eca...d468479bff51'} == {'490b0106eca...d468479bff51'}
L246 stored["draft"] == revisions[draft] → '68e0be69e401...0252dc2dface9' == '68e0be69e401...0252dc2dface9'
L247 stored["published"] == revisions[published] → '490b0106ecac...cd468479bff51' == '490b0106ecac...cd468479bff51'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'490b0106eca...d468479bff51'} == {'490b0106eca...d468479bff51'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '68e0be69e401...0252dc2dface9' == '68e0be69e401...0252dc2dface9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'490b0106eca...252dc2dface9'} == {'490b0106eca...252dc2dface9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → 'e0887f790951...2bc230c2895b1' == 'e0887f790951...2bc230c2895b1'
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → 'e0887f790951...2bc230c2895b1' == 'e0887f790951...2bc230c2895b1'
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → '6620d719a370...562490d364922' == '6620d719a370...562490d364922'
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → '6620d719a370...562490d364922' == '6620d719a370...562490d364922'
L247 stored["published"] == revisions[published] → '2bb21a52f39c...5343a3313c941' == '2bb21a52f39c...5343a3313c941'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...343a3313c941'} == {'2bb21a52f39...343a3313c941'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '6620d719a370...562490d364922' == '6620d719a370...562490d364922'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2bb21a52f39...62490d364922'} == {'2bb21a52f39...62490d364922'}
L246 stored["draft"] == revisions[draft] → '74e04a3cd848...4510db3c79de6' == '74e04a3cd848...4510db3c79de6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '74e04a3cd848...4510db3c79de6' == '74e04a3cd848...4510db3c79de6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '597e19a0f010...a27e4e09420f6' == '597e19a0f010...a27e4e09420f6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '597e19a0f010...a27e4e09420f6' == '597e19a0f010...a27e4e09420f6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
