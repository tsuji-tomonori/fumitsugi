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
L247 stored["published"] == revisions[published] → 'e399b3365bb6...c341638e89a74' == 'e399b3365bb6...c341638e89a74'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e399b3365bb...341638e89a74'} == {'e399b3365bb...341638e89a74'}
L246 stored["draft"] == revisions[draft] → '8d85ca986ded...554b0badfd5c8' == '8d85ca986ded...554b0badfd5c8'
L247 stored["published"] == revisions[published] → 'e399b3365bb6...c341638e89a74' == 'e399b3365bb6...c341638e89a74'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e399b3365bb...341638e89a74'} == {'e399b3365bb...341638e89a74'}
L246 stored["draft"] == revisions[draft] → '8d85ca986ded...554b0badfd5c8' == '8d85ca986ded...554b0badfd5c8'
L247 stored["published"] == revisions[published] → 'e399b3365bb6...c341638e89a74' == 'e399b3365bb6...c341638e89a74'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e399b3365bb...341638e89a74'} == {'e399b3365bb...341638e89a74'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8d85ca986ded...554b0badfd5c8' == '8d85ca986ded...554b0badfd5c8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8d85ca986de...341638e89a74'} == {'8d85ca986de...341638e89a74'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → '86a45b76a6eb...2ee18948b0836' == '86a45b76a6eb...2ee18948b0836'
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → '86a45b76a6eb...2ee18948b0836' == '86a45b76a6eb...2ee18948b0836'
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → '210b8340bb80...d1467a2acdbe8' == '210b8340bb80...d1467a2acdbe8'
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → '210b8340bb80...d1467a2acdbe8' == '210b8340bb80...d1467a2acdbe8'
L247 stored["published"] == revisions[published] → '0d4ebd9fd2b0...86831cf3775a1' == '0d4ebd9fd2b0...86831cf3775a1'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...6831cf3775a1'} == {'0d4ebd9fd2b...6831cf3775a1'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '210b8340bb80...d1467a2acdbe8' == '210b8340bb80...d1467a2acdbe8'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0d4ebd9fd2b...1467a2acdbe8'} == {'0d4ebd9fd2b...1467a2acdbe8'}
L246 stored["draft"] == revisions[draft] → 'a9e324876230...f833ac9d7ba53' == 'a9e324876230...f833ac9d7ba53'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'a9e324876230...f833ac9d7ba53' == 'a9e324876230...f833ac9d7ba53'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '844b9341da13...c0b49dae30882' == '844b9341da13...c0b49dae30882'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '844b9341da13...c0b49dae30882' == '844b9341da13...c0b49dae30882'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
