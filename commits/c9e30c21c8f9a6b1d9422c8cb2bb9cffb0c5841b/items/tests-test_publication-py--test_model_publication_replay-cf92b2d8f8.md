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
L240 stored["published"] == revisions[published] → '2918d34bd9d9...f95d2626ecb0f' == '2918d34bd9d9...f95d2626ecb0f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2918d34bd9d...95d2626ecb0f'} == {'2918d34bd9d...95d2626ecb0f'}
L239 stored["draft"] == revisions[draft] → '841f3e47d119...857b22dadac9e' == '841f3e47d119...857b22dadac9e'
L240 stored["published"] == revisions[published] → '2918d34bd9d9...f95d2626ecb0f' == '2918d34bd9d9...f95d2626ecb0f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2918d34bd9d...95d2626ecb0f'} == {'2918d34bd9d...95d2626ecb0f'}
L239 stored["draft"] == revisions[draft] → '841f3e47d119...857b22dadac9e' == '841f3e47d119...857b22dadac9e'
L240 stored["published"] == revisions[published] → '2918d34bd9d9...f95d2626ecb0f' == '2918d34bd9d9...f95d2626ecb0f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2918d34bd9d...95d2626ecb0f'} == {'2918d34bd9d...95d2626ecb0f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '841f3e47d119...857b22dadac9e' == '841f3e47d119...857b22dadac9e'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2918d34bd9d...57b22dadac9e'} == {'2918d34bd9d...57b22dadac9e'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → '170d497967cc...5a90510e7a0c8' == '170d497967cc...5a90510e7a0c8'
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → '170d497967cc...5a90510e7a0c8' == '170d497967cc...5a90510e7a0c8'
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → '38e3d89a2381...d79251c56efbc' == '38e3d89a2381...d79251c56efbc'
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → '38e3d89a2381...d79251c56efbc' == '38e3d89a2381...d79251c56efbc'
L240 stored["published"] == revisions[published] → '044169276b82...2f2d6e51edfef' == '044169276b82...2f2d6e51edfef'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...f2d6e51edfef'} == {'044169276b8...f2d6e51edfef'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '38e3d89a2381...d79251c56efbc' == '38e3d89a2381...d79251c56efbc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'044169276b8...79251c56efbc'} == {'044169276b8...79251c56efbc'}
L239 stored["draft"] == revisions[draft] → '1034d9ccc27b...10b557078f459' == '1034d9ccc27b...10b557078f459'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1034d9ccc27b...10b557078f459' == '1034d9ccc27b...10b557078f459'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '00a74f99a5f6...dbe08d3b1c381' == '00a74f99a5f6...dbe08d3b1c381'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '00a74f99a5f6...dbe08d3b1c381' == '00a74f99a5f6...dbe08d3b1c381'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
