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
L240 stored["published"] == revisions[published] → 'b188498924dc...1140fafc998bc' == 'b188498924dc...1140fafc998bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b188498924d...140fafc998bc'} == {'b188498924d...140fafc998bc'}
L239 stored["draft"] == revisions[draft] → '049b2461920f...3082947f8d09b' == '049b2461920f...3082947f8d09b'
L240 stored["published"] == revisions[published] → 'b188498924dc...1140fafc998bc' == 'b188498924dc...1140fafc998bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b188498924d...140fafc998bc'} == {'b188498924d...140fafc998bc'}
L239 stored["draft"] == revisions[draft] → '049b2461920f...3082947f8d09b' == '049b2461920f...3082947f8d09b'
L240 stored["published"] == revisions[published] → 'b188498924dc...1140fafc998bc' == 'b188498924dc...1140fafc998bc'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b188498924d...140fafc998bc'} == {'b188498924d...140fafc998bc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '049b2461920f...3082947f8d09b' == '049b2461920f...3082947f8d09b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'049b2461920...140fafc998bc'} == {'049b2461920...140fafc998bc'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → '6ddfb50cca41...af0f0aae2fcee' == '6ddfb50cca41...af0f0aae2fcee'
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → '6ddfb50cca41...af0f0aae2fcee' == '6ddfb50cca41...af0f0aae2fcee'
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → 'c35ab9010d31...43b885b891d49' == 'c35ab9010d31...43b885b891d49'
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → 'c35ab9010d31...43b885b891d49' == 'c35ab9010d31...43b885b891d49'
L240 stored["published"] == revisions[published] → 'de5f40ceb6bb...b4b9d5758dc5c' == 'de5f40ceb6bb...b4b9d5758dc5c'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'de5f40ceb6b...4b9d5758dc5c'} == {'de5f40ceb6b...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'c35ab9010d31...43b885b891d49' == 'c35ab9010d31...43b885b891d49'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c35ab9010d3...4b9d5758dc5c'} == {'c35ab9010d3...4b9d5758dc5c'}
L239 stored["draft"] == revisions[draft] → '188876556e01...1c717fb89b528' == '188876556e01...1c717fb89b528'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '188876556e01...1c717fb89b528' == '188876556e01...1c717fb89b528'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8124cc9ef693...3d87862009e73' == '8124cc9ef693...3d87862009e73'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8124cc9ef693...3d87862009e73' == '8124cc9ef693...3d87862009e73'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
