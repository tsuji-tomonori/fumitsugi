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
L247 stored["published"] == revisions[published] → 'd4b75ef8890f...cc47a9556d2d9' == 'd4b75ef8890f...cc47a9556d2d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4b75ef8890...c47a9556d2d9'} == {'d4b75ef8890...c47a9556d2d9'}
L246 stored["draft"] == revisions[draft] → '9707f72892cc...e2d9a34399f0f' == '9707f72892cc...e2d9a34399f0f'
L247 stored["published"] == revisions[published] → 'd4b75ef8890f...cc47a9556d2d9' == 'd4b75ef8890f...cc47a9556d2d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4b75ef8890...c47a9556d2d9'} == {'d4b75ef8890...c47a9556d2d9'}
L246 stored["draft"] == revisions[draft] → '9707f72892cc...e2d9a34399f0f' == '9707f72892cc...e2d9a34399f0f'
L247 stored["published"] == revisions[published] → 'd4b75ef8890f...cc47a9556d2d9' == 'd4b75ef8890f...cc47a9556d2d9'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d4b75ef8890...c47a9556d2d9'} == {'d4b75ef8890...c47a9556d2d9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9707f72892cc...e2d9a34399f0f' == '9707f72892cc...e2d9a34399f0f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9707f72892c...c47a9556d2d9'} == {'9707f72892c...c47a9556d2d9'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → 'de37cf830ac8...35549d41a1272' == 'de37cf830ac8...35549d41a1272'
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → 'de37cf830ac8...35549d41a1272' == 'de37cf830ac8...35549d41a1272'
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → 'f7309ddf1153...82c5753bfe301' == 'f7309ddf1153...82c5753bfe301'
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → 'f7309ddf1153...82c5753bfe301' == 'f7309ddf1153...82c5753bfe301'
L247 stored["published"] == revisions[published] → 'cacfb13beea4...ccc3c40bb9e40' == 'cacfb13beea4...ccc3c40bb9e40'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...cc3c40bb9e40'} == {'cacfb13beea...cc3c40bb9e40'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f7309ddf1153...82c5753bfe301' == 'f7309ddf1153...82c5753bfe301'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cacfb13beea...2c5753bfe301'} == {'cacfb13beea...2c5753bfe301'}
L246 stored["draft"] == revisions[draft] → '86e33c922f17...2d00a514b4a81' == '86e33c922f17...2d00a514b4a81'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '86e33c922f17...2d00a514b4a81' == '86e33c922f17...2d00a514b4a81'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '57521241d187...b88a24ef0c33b' == '57521241d187...b88a24ef0c33b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '57521241d187...b88a24ef0c33b' == '57521241d187...b88a24ef0c33b'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
