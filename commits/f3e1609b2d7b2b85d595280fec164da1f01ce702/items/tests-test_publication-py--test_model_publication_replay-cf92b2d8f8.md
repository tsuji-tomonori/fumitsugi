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
L240 stored["published"] == revisions[published] → '1969d8bc24f6...0312aba115afc' == '1969d8bc24f6...0312aba115afc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1969d8bc24f...312aba115afc'} == {'1969d8bc24f...312aba115afc'}
L239 stored["draft"] == revisions[draft] → '38781d070bb7...913ffaf61bc24' == '38781d070bb7...913ffaf61bc24'
L240 stored["published"] == revisions[published] → '1969d8bc24f6...0312aba115afc' == '1969d8bc24f6...0312aba115afc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1969d8bc24f...312aba115afc'} == {'1969d8bc24f...312aba115afc'}
L239 stored["draft"] == revisions[draft] → '38781d070bb7...913ffaf61bc24' == '38781d070bb7...913ffaf61bc24'
L240 stored["published"] == revisions[published] → '1969d8bc24f6...0312aba115afc' == '1969d8bc24f6...0312aba115afc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1969d8bc24f...312aba115afc'} == {'1969d8bc24f...312aba115afc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '38781d070bb7...913ffaf61bc24' == '38781d070bb7...913ffaf61bc24'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1969d8bc24f...13ffaf61bc24'} == {'1969d8bc24f...13ffaf61bc24'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → '930c3a6a3b40...455ac9a06386e' == '930c3a6a3b40...455ac9a06386e'
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → '930c3a6a3b40...455ac9a06386e' == '930c3a6a3b40...455ac9a06386e'
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → '4b8716137977...cd710b14f307a' == '4b8716137977...cd710b14f307a'
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → '4b8716137977...cd710b14f307a' == '4b8716137977...cd710b14f307a'
L240 stored["published"] == revisions[published] → 'e978fab080cb...2c16de40ec967' == 'e978fab080cb...2c16de40ec967'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e978fab080c...c16de40ec967'} == {'e978fab080c...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '4b8716137977...cd710b14f307a' == '4b8716137977...cd710b14f307a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4b871613797...c16de40ec967'} == {'4b871613797...c16de40ec967'}
L239 stored["draft"] == revisions[draft] → 'bad5d36d28c0...b1091214904f1' == 'bad5d36d28c0...b1091214904f1'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'bad5d36d28c0...b1091214904f1' == 'bad5d36d28c0...b1091214904f1'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7a9698ccd363...6527ac7a2c9a9' == '7a9698ccd363...6527ac7a2c9a9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '7a9698ccd363...6527ac7a2c9a9' == '7a9698ccd363...6527ac7a2c9a9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
