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
L247 stored["published"] == revisions[published] → '838c883b6b96...2c252b1fd9c19' == '838c883b6b96...2c252b1fd9c19'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'838c883b6b9...c252b1fd9c19'} == {'838c883b6b9...c252b1fd9c19'}
L246 stored["draft"] == revisions[draft] → '17bef8512f56...712f4d74aff40' == '17bef8512f56...712f4d74aff40'
L247 stored["published"] == revisions[published] → '838c883b6b96...2c252b1fd9c19' == '838c883b6b96...2c252b1fd9c19'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'838c883b6b9...c252b1fd9c19'} == {'838c883b6b9...c252b1fd9c19'}
L246 stored["draft"] == revisions[draft] → '17bef8512f56...712f4d74aff40' == '17bef8512f56...712f4d74aff40'
L247 stored["published"] == revisions[published] → '838c883b6b96...2c252b1fd9c19' == '838c883b6b96...2c252b1fd9c19'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'838c883b6b9...c252b1fd9c19'} == {'838c883b6b9...c252b1fd9c19'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '17bef8512f56...712f4d74aff40' == '17bef8512f56...712f4d74aff40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'17bef8512f5...c252b1fd9c19'} == {'17bef8512f5...c252b1fd9c19'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → '9d5246399119...c584be769e35a' == '9d5246399119...c584be769e35a'
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → '9d5246399119...c584be769e35a' == '9d5246399119...c584be769e35a'
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → '96c32bcaf5be...32f6ba6a7b776' == '96c32bcaf5be...32f6ba6a7b776'
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → '96c32bcaf5be...32f6ba6a7b776' == '96c32bcaf5be...32f6ba6a7b776'
L247 stored["published"] == revisions[published] → 'de9ac9dbebab...b8af60ae23cae' == 'de9ac9dbebab...b8af60ae23cae'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de9ac9dbeba...8af60ae23cae'} == {'de9ac9dbeba...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '96c32bcaf5be...32f6ba6a7b776' == '96c32bcaf5be...32f6ba6a7b776'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'96c32bcaf5b...8af60ae23cae'} == {'96c32bcaf5b...8af60ae23cae'}
L246 stored["draft"] == revisions[draft] → '350b627db885...a16136aec4e0c' == '350b627db885...a16136aec4e0c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '350b627db885...a16136aec4e0c' == '350b627db885...a16136aec4e0c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8a3cdd5a389c...8283cab33f069' == '8a3cdd5a389c...8283cab33f069'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8a3cdd5a389c...8283cab33f069' == '8a3cdd5a389c...8283cab33f069'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
