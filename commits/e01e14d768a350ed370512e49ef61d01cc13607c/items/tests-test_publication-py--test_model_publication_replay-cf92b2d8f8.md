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
L247 stored["published"] == revisions[published] → '889c33300ac9...d129571bef481' == '889c33300ac9...d129571bef481'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'889c33300ac...129571bef481'} == {'889c33300ac...129571bef481'}
L246 stored["draft"] == revisions[draft] → '3c21b50e387b...21b5b9afa352f' == '3c21b50e387b...21b5b9afa352f'
L247 stored["published"] == revisions[published] → '889c33300ac9...d129571bef481' == '889c33300ac9...d129571bef481'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'889c33300ac...129571bef481'} == {'889c33300ac...129571bef481'}
L246 stored["draft"] == revisions[draft] → '3c21b50e387b...21b5b9afa352f' == '3c21b50e387b...21b5b9afa352f'
L247 stored["published"] == revisions[published] → '889c33300ac9...d129571bef481' == '889c33300ac9...d129571bef481'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'889c33300ac...129571bef481'} == {'889c33300ac...129571bef481'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3c21b50e387b...21b5b9afa352f' == '3c21b50e387b...21b5b9afa352f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3c21b50e387...129571bef481'} == {'3c21b50e387...129571bef481'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → '9f10453779a7...b37e5b17514e2' == '9f10453779a7...b37e5b17514e2'
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → '9f10453779a7...b37e5b17514e2' == '9f10453779a7...b37e5b17514e2'
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → 'dfe37931e02a...7d37e40074ad0' == 'dfe37931e02a...7d37e40074ad0'
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → 'dfe37931e02a...7d37e40074ad0' == 'dfe37931e02a...7d37e40074ad0'
L247 stored["published"] == revisions[published] → '7f60790210cd...190c632c67ca7' == '7f60790210cd...190c632c67ca7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...90c632c67ca7'} == {'7f60790210c...90c632c67ca7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'dfe37931e02a...7d37e40074ad0' == 'dfe37931e02a...7d37e40074ad0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7f60790210c...d37e40074ad0'} == {'7f60790210c...d37e40074ad0'}
L246 stored["draft"] == revisions[draft] → '1a1ffe9ea841...ed407475c69ef' == '1a1ffe9ea841...ed407475c69ef'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1a1ffe9ea841...ed407475c69ef' == '1a1ffe9ea841...ed407475c69ef'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'edc17f80b719...f6b84da0dfb94' == 'edc17f80b719...f6b84da0dfb94'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'edc17f80b719...f6b84da0dfb94' == 'edc17f80b719...f6b84da0dfb94'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
