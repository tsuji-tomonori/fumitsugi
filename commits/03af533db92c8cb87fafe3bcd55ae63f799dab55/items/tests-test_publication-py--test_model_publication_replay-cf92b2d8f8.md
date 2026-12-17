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
L247 stored["published"] == revisions[published] → '7c7bf59120c1...72c1fa99f56d5' == '7c7bf59120c1...72c1fa99f56d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7bf59120c...2c1fa99f56d5'} == {'7c7bf59120c...2c1fa99f56d5'}
L246 stored["draft"] == revisions[draft] → '7e05ade528ab...34a5c821c9123' == '7e05ade528ab...34a5c821c9123'
L247 stored["published"] == revisions[published] → '7c7bf59120c1...72c1fa99f56d5' == '7c7bf59120c1...72c1fa99f56d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7bf59120c...2c1fa99f56d5'} == {'7c7bf59120c...2c1fa99f56d5'}
L246 stored["draft"] == revisions[draft] → '7e05ade528ab...34a5c821c9123' == '7e05ade528ab...34a5c821c9123'
L247 stored["published"] == revisions[published] → '7c7bf59120c1...72c1fa99f56d5' == '7c7bf59120c1...72c1fa99f56d5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7bf59120c...2c1fa99f56d5'} == {'7c7bf59120c...2c1fa99f56d5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7e05ade528ab...34a5c821c9123' == '7e05ade528ab...34a5c821c9123'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7c7bf59120c...4a5c821c9123'} == {'7c7bf59120c...4a5c821c9123'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → 'a5838ff4c831...ba3691aa27c25' == 'a5838ff4c831...ba3691aa27c25'
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → 'a5838ff4c831...ba3691aa27c25' == 'a5838ff4c831...ba3691aa27c25'
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → '1f2a4cb55a01...35897f1f5652d' == '1f2a4cb55a01...35897f1f5652d'
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → '1f2a4cb55a01...35897f1f5652d' == '1f2a4cb55a01...35897f1f5652d'
L247 stored["published"] == revisions[published] → '362d503860d7...0420596d1cd64' == '362d503860d7...0420596d1cd64'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'362d503860d...420596d1cd64'} == {'362d503860d...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1f2a4cb55a01...35897f1f5652d' == '1f2a4cb55a01...35897f1f5652d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1f2a4cb55a0...420596d1cd64'} == {'1f2a4cb55a0...420596d1cd64'}
L246 stored["draft"] == revisions[draft] → '54136b75cc8b...83e6d872972eb' == '54136b75cc8b...83e6d872972eb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '54136b75cc8b...83e6d872972eb' == '54136b75cc8b...83e6d872972eb'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '0da562cb3769...738ada67ebda7' == '0da562cb3769...738ada67ebda7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '0da562cb3769...738ada67ebda7' == '0da562cb3769...738ada67ebda7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
