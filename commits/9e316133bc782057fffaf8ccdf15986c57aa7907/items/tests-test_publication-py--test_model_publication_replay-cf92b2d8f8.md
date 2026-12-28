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
L247 stored["published"] == revisions[published] → 'f4051eaea8fc...c47f974367c87' == 'f4051eaea8fc...c47f974367c87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4051eaea8f...47f974367c87'} == {'f4051eaea8f...47f974367c87'}
L246 stored["draft"] == revisions[draft] → 'd62439018fe0...2a2340141d882' == 'd62439018fe0...2a2340141d882'
L247 stored["published"] == revisions[published] → 'f4051eaea8fc...c47f974367c87' == 'f4051eaea8fc...c47f974367c87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4051eaea8f...47f974367c87'} == {'f4051eaea8f...47f974367c87'}
L246 stored["draft"] == revisions[draft] → 'd62439018fe0...2a2340141d882' == 'd62439018fe0...2a2340141d882'
L247 stored["published"] == revisions[published] → 'f4051eaea8fc...c47f974367c87' == 'f4051eaea8fc...c47f974367c87'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4051eaea8f...47f974367c87'} == {'f4051eaea8f...47f974367c87'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd62439018fe0...2a2340141d882' == 'd62439018fe0...2a2340141d882'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d62439018fe...47f974367c87'} == {'d62439018fe...47f974367c87'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → '7199ce2ddb4d...8ac174f369b18' == '7199ce2ddb4d...8ac174f369b18'
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → '7199ce2ddb4d...8ac174f369b18' == '7199ce2ddb4d...8ac174f369b18'
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → 'a203ecd49e22...817746209aacf' == 'a203ecd49e22...817746209aacf'
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → 'a203ecd49e22...817746209aacf' == 'a203ecd49e22...817746209aacf'
L247 stored["published"] == revisions[published] → '0ee5162f87de...f2098765c9d41' == '0ee5162f87de...f2098765c9d41'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...2098765c9d41'} == {'0ee5162f87d...2098765c9d41'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'a203ecd49e22...817746209aacf' == 'a203ecd49e22...817746209aacf'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0ee5162f87d...17746209aacf'} == {'0ee5162f87d...17746209aacf'}
L246 stored["draft"] == revisions[draft] → 'e3dd4056a109...b0dba77f457ae' == 'e3dd4056a109...b0dba77f457ae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e3dd4056a109...b0dba77f457ae' == 'e3dd4056a109...b0dba77f457ae'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'af3459fa49c4...349e87c505ca4' == 'af3459fa49c4...349e87c505ca4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'af3459fa49c4...349e87c505ca4' == 'af3459fa49c4...349e87c505ca4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
