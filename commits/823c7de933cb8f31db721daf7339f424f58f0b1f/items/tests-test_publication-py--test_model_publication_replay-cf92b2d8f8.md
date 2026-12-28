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
L247 stored["published"] == revisions[published] → '4a294e815a08...11d4660ebc829' == '4a294e815a08...11d4660ebc829'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a294e815a0...1d4660ebc829'} == {'4a294e815a0...1d4660ebc829'}
L246 stored["draft"] == revisions[draft] → '95fd968b051f...7873357d37707' == '95fd968b051f...7873357d37707'
L247 stored["published"] == revisions[published] → '4a294e815a08...11d4660ebc829' == '4a294e815a08...11d4660ebc829'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a294e815a0...1d4660ebc829'} == {'4a294e815a0...1d4660ebc829'}
L246 stored["draft"] == revisions[draft] → '95fd968b051f...7873357d37707' == '95fd968b051f...7873357d37707'
L247 stored["published"] == revisions[published] → '4a294e815a08...11d4660ebc829' == '4a294e815a08...11d4660ebc829'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a294e815a0...1d4660ebc829'} == {'4a294e815a0...1d4660ebc829'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '95fd968b051f...7873357d37707' == '95fd968b051f...7873357d37707'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4a294e815a0...873357d37707'} == {'4a294e815a0...873357d37707'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → '0ee0852d362f...37755640bc31e' == '0ee0852d362f...37755640bc31e'
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → '0ee0852d362f...37755640bc31e' == '0ee0852d362f...37755640bc31e'
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → '723633a7b924...60d92fc4eb5d3' == '723633a7b924...60d92fc4eb5d3'
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → '723633a7b924...60d92fc4eb5d3' == '723633a7b924...60d92fc4eb5d3'
L247 stored["published"] == revisions[published] → 'b6a940a143e4...f4ff6ecc3b19d' == 'b6a940a143e4...f4ff6ecc3b19d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b6a940a143e...4ff6ecc3b19d'} == {'b6a940a143e...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '723633a7b924...60d92fc4eb5d3' == '723633a7b924...60d92fc4eb5d3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'723633a7b92...4ff6ecc3b19d'} == {'723633a7b92...4ff6ecc3b19d'}
L246 stored["draft"] == revisions[draft] → '37837040a5ad...72646d0ede89e' == '37837040a5ad...72646d0ede89e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '37837040a5ad...72646d0ede89e' == '37837040a5ad...72646d0ede89e'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1da138c515dc...75fc77d9ddbb2' == '1da138c515dc...75fc77d9ddbb2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1da138c515dc...75fc77d9ddbb2' == '1da138c515dc...75fc77d9ddbb2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
