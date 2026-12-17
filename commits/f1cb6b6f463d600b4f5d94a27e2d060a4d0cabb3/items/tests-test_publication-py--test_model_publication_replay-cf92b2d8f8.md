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
L247 stored["published"] == revisions[published] → '0037d9270273...3a75313469308' == '0037d9270273...3a75313469308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0037d927027...a75313469308'} == {'0037d927027...a75313469308'}
L246 stored["draft"] == revisions[draft] → 'c46105f5dacd...daa37ec5781f0' == 'c46105f5dacd...daa37ec5781f0'
L247 stored["published"] == revisions[published] → '0037d9270273...3a75313469308' == '0037d9270273...3a75313469308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0037d927027...a75313469308'} == {'0037d927027...a75313469308'}
L246 stored["draft"] == revisions[draft] → 'c46105f5dacd...daa37ec5781f0' == 'c46105f5dacd...daa37ec5781f0'
L247 stored["published"] == revisions[published] → '0037d9270273...3a75313469308' == '0037d9270273...3a75313469308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0037d927027...a75313469308'} == {'0037d927027...a75313469308'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c46105f5dacd...daa37ec5781f0' == 'c46105f5dacd...daa37ec5781f0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0037d927027...aa37ec5781f0'} == {'0037d927027...aa37ec5781f0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → 'fcffa5af48b3...3cabd9eab799c' == 'fcffa5af48b3...3cabd9eab799c'
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → 'fcffa5af48b3...3cabd9eab799c' == 'fcffa5af48b3...3cabd9eab799c'
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → 'e26aae4d75ad...7a79664b25c39' == 'e26aae4d75ad...7a79664b25c39'
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → 'e26aae4d75ad...7a79664b25c39' == 'e26aae4d75ad...7a79664b25c39'
L247 stored["published"] == revisions[published] → 'c12994b3e17b...f2587ab6055f4' == 'c12994b3e17b...f2587ab6055f4'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...2587ab6055f4'} == {'c12994b3e17...2587ab6055f4'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e26aae4d75ad...7a79664b25c39' == 'e26aae4d75ad...7a79664b25c39'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c12994b3e17...a79664b25c39'} == {'c12994b3e17...a79664b25c39'}
L246 stored["draft"] == revisions[draft] → '92cd18956265...ce373b170b0e9' == '92cd18956265...ce373b170b0e9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '92cd18956265...ce373b170b0e9' == '92cd18956265...ce373b170b0e9'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cd31331bcbd4...f18c7d673f42a' == 'cd31331bcbd4...f18c7d673f42a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'cd31331bcbd4...f18c7d673f42a' == 'cd31331bcbd4...f18c7d673f42a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
