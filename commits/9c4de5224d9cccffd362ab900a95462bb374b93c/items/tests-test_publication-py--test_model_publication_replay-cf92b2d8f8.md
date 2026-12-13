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
L240 stored["published"] == revisions[published] → '5f38007b8560...3329ea15069e4' == '5f38007b8560...3329ea15069e4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f38007b856...329ea15069e4'} == {'5f38007b856...329ea15069e4'}
L239 stored["draft"] == revisions[draft] → '2fe4f6762b4f...445156201bc85' == '2fe4f6762b4f...445156201bc85'
L240 stored["published"] == revisions[published] → '5f38007b8560...3329ea15069e4' == '5f38007b8560...3329ea15069e4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f38007b856...329ea15069e4'} == {'5f38007b856...329ea15069e4'}
L239 stored["draft"] == revisions[draft] → '2fe4f6762b4f...445156201bc85' == '2fe4f6762b4f...445156201bc85'
L240 stored["published"] == revisions[published] → '5f38007b8560...3329ea15069e4' == '5f38007b8560...3329ea15069e4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f38007b856...329ea15069e4'} == {'5f38007b856...329ea15069e4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '2fe4f6762b4f...445156201bc85' == '2fe4f6762b4f...445156201bc85'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2fe4f6762b4...329ea15069e4'} == {'2fe4f6762b4...329ea15069e4'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → '8573719bbfc7...ea55ca232eab3' == '8573719bbfc7...ea55ca232eab3'
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → '8573719bbfc7...ea55ca232eab3' == '8573719bbfc7...ea55ca232eab3'
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → '0b62bc8820d6...01854b8e948e3' == '0b62bc8820d6...01854b8e948e3'
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → '0b62bc8820d6...01854b8e948e3' == '0b62bc8820d6...01854b8e948e3'
L240 stored["published"] == revisions[published] → 'd3a005408233...eaa584f8dde75' == 'd3a005408233...eaa584f8dde75'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d3a00540823...aa584f8dde75'} == {'d3a00540823...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '0b62bc8820d6...01854b8e948e3' == '0b62bc8820d6...01854b8e948e3'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0b62bc8820d...aa584f8dde75'} == {'0b62bc8820d...aa584f8dde75'}
L239 stored["draft"] == revisions[draft] → '420f074b81a6...218b1bcd55e9b' == '420f074b81a6...218b1bcd55e9b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '420f074b81a6...218b1bcd55e9b' == '420f074b81a6...218b1bcd55e9b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7231e7700916...50854bfe10cae' == '7231e7700916...50854bfe10cae'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7231e7700916...50854bfe10cae' == '7231e7700916...50854bfe10cae'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
